(function (root) {
'use strict';

var LIMIT = 2e7, MAXDEPTH = 2500, MAXOUT = 200000, MAXCELLS = 2e7, RAWCELLS = 4000;

function CErr(msg, line, col) { this.msg = msg; this.line = line || 0; this.col = col || 0; }
function RErr(msg, line, kind) { this.msg = msg; this.line = line || 0; this.kind = kind || 'rt'; }
var R = null;
function fail(msg, kind) { throw new RErr(msg, R ? R.line : 0, kind); }
function q(s) { return '`' + s + '`'; }

function toBytes(s) {
  var out = [];
  for (var i = 0; i < s.length; i++) {
    var c = s.charCodeAt(i);
    if (c >= 0xd800 && c < 0xdc00 && i + 1 < s.length) c = 0x10000 + ((c - 0xd800) << 10) + (s.charCodeAt(++i) - 0xdc00);
    if (c < 0x80) out.push(c);
    else if (c < 0x800) out.push(0xc0 | c >> 6, 0x80 | c & 63);
    else if (c < 0x10000) out.push(0xe0 | c >> 12, 0x80 | c >> 6 & 63, 0x80 | c & 63);
    else out.push(0xf0 | c >> 18, 0x80 | c >> 12 & 63, 0x80 | c >> 6 & 63, 0x80 | c & 63);
  }
  for (var j = 0; j < out.length; j++) if (out[j] > 127) out[j] -= 256;
  return out;
}
function utf8dec(s) { try { return decodeURIComponent(escape(s)); } catch (e) { return s; } }
function bstr(b) { var s = ''; for (var i = 0; i < b.length; i++) s += String.fromCharCode(b[i] & 255); return s; }
function fromBytes(b) { return utf8dec(bstr(b)); }

var OP3 = {'>>=': 1, '<<=': 1};
var OP2 = {'->': 1, '++': 1, '--': 1, '<<': 1, '>>': 1, '<=': 1, '>=': 1, '==': 1, '!=': 1, '&&': 1, '||': 1,
  '+=': 1, '-=': 1, '*=': 1, '/=': 1, '%=': 1, '&=': 1, '|=': 1, '^=': 1, '::': 1};
var OP1 = '+-*/%<>=!~&|^?:;,.()[]{}';
var ESC = {n: 10, t: 9, r: 13, '\\': 92, "'": 39, '"': 34, a: 7, b: 8, f: 12, v: 11, '?': 63};
var RID = /[A-Za-z_][A-Za-z0-9_]*/y, RHEX = /0[xX][0-9a-fA-F]+/y, RBIN = /0[bB][01]+/y,
  RDEC = /(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?/y, RSUF = /[uUlLfF]*/y;

function lex(src, macros) {
  macros = macros || Object.create(null);
  var toks = [], i = 0, n = src.length, line = 1, col = 1, bol = true;
  function err(m, l, c) { throw new CErr(m, l || line, c || col); }
  function adv(k) { while (k-- > 0) { if (src.charCodeAt(i) === 10) { line++; col = 1; } else col++; i++; } }
  function expand(t, body, depth) {
    if (depth > 30) err('this #define uses itself', t.line, t.col);
    for (var j = 0; j < body.length; j++) {
      var b = body[j], c = {k: b.k, v: b.v, ty: b.ty, val: b.val, bytes: b.bytes, line: t.line, col: t.col};
      if (c.k === 'id' && macros[c.v]) expand(c, macros[c.v], depth + 1); else toks.push(c);
    }
  }
  function push(t) { if (t.k === 'id' && macros[t.v]) expand(t, macros[t.v], 0); else toks.push(t); }
  function escChar() {
    var d = src[i + 1], m;
    if (d === 'x') { RHEX.lastIndex = 0; m = /^[0-9a-fA-F]+/.exec(src.slice(i + 2, i + 6)); if (!m) err('bad \\x in a character'); adv(2 + m[0].length); return parseInt(m[0], 16) & 255; }
    if (d >= '0' && d <= '7') { m = /^[0-7]{1,3}/.exec(src.slice(i + 1, i + 4)); adv(1 + m[0].length); return parseInt(m[0], 8) & 255; }
    if (ESC[d] === undefined) err('unknown escape \\' + d + ' (use \\n, \\t, \\\\, \\\' or \\")');
    adv(2); return ESC[d];
  }
  while (i < n) {
    var c = src[i];
    if (c === '\n') { adv(1); bol = true; continue; }
    if (c === ' ' || c === '\t' || c === '\r' || c === '\f' || c === '\v' || c === ' ' || c === '﻿') { adv(1); continue; }
    if (c === '/' && src[i + 1] === '/') { while (i < n && src[i] !== '\n') adv(1); continue; }
    if (c === '/' && src[i + 1] === '*') {
      var e = src.indexOf('*/', i + 2);
      if (e < 0) err('this /* comment is never closed with */');
      adv(e + 2 - i); continue;
    }
    var tl = line, tc = col;
    if (c === '#' && bol) {
      var st = i;
      while (i < n && src[i] !== '\n') { if (src[i] === '\\' && src[i + 1] === '\n') adv(1); adv(1); }
      var d = src.slice(st, i).replace(/\\\n/g, ' ').replace(/\/\/.*$/, ''), m = /^#\s*define\s+([A-Za-z_]\w*)(\()?(.*)$/.exec(d);
      if (m) {
        if (m[2]) err('#define with brackets ( ) is not supported here', tl, tc);
        var body = lex(m[3], macros); body.pop(); macros[m[1]] = body;
      } else if (!/^#\s*(include|pragma|ifndef|ifdef|endif|if|else|elif|undef|define|error)\b/.test(d) && !/^#\s*$/.test(d)) err('unknown line starting with #', tl, tc);
      continue;
    }
    bol = false;
    if (/[A-Za-z_]/.test(c)) {
      RID.lastIndex = i; var w = RID.exec(src)[0]; adv(w.length);
      if ((w === 'R' || w === 'u8' || w === 'L') && src[i] === '"') err('special "text" forms like R"(...)" are not supported here', tl, tc);
      push({k: 'id', v: w, line: tl, col: tc}); continue;
    }
    if (/[0-9]/.test(c) || (c === '.' && /[0-9]/.test(src[i + 1] || ''))) {
      var body2, base = 10, isF = false, mm;
      RHEX.lastIndex = i; mm = RHEX.exec(src);
      if (mm) { body2 = mm[0]; base = 16; }
      else { RBIN.lastIndex = i; mm = RBIN.exec(src); if (mm) { body2 = mm[0]; base = 2; } else { RDEC.lastIndex = i; body2 = RDEC.exec(src)[0]; isF = /[.eE]/.test(body2); } }
      RSUF.lastIndex = i + body2.length; var suf = RSUF.exec(src)[0];
      if (/[fF]/.test(suf)) isF = true;
      adv(body2.length + suf.length);
      if (/[A-Za-z_0-9.']/.test(src[i] || '')) err('this number is glued to other characters: ' + body2 + suf + src[i], tl, tc);
      var sl = suf.toLowerCase().replace(/f/g, '');
      if (isF) { push({k: 'num', ty: 'double', val: parseFloat(body2), v: body2 + suf, line: tl, col: tc}); continue; }
      if (base === 10 && /^0\d/.test(body2)) {
        if (/[89]/.test(body2)) err(body2 + ' starts with 0, so C++ reads it in base 8, where 8 and 9 do not exist. Drop the 0 in front.', tl, tc);
        body2 = '0o' + body2.slice(1);
      }
      var big = BigInt(body2), u = sl.indexOf('u') >= 0, L = (sl.match(/l/g) || []).length, ty;
      if (L > 0) ty = (u || (base !== 10 && big > 9223372036854775807n)) ? 'ull' : 'll';
      else if (u) ty = big <= 4294967295n ? 'uint' : 'ull';
      else if (big <= 2147483647n) ty = 'int';
      else if (base !== 10 && big <= 4294967295n) ty = 'uint';
      else ty = big <= 9223372036854775807n ? 'll' : 'ull';
      if (big > 18446744073709551615n) err('this number is too big even for unsigned long long', tl, tc);
      var val = (ty === 'int' || ty === 'uint') ? Number(big) : (ty === 'll' ? BigInt.asIntN(64, big) : big);
      push({k: 'num', ty: ty, val: val, v: body2 + suf, line: tl, col: tc}); continue;
    }
    if (c === "'") {
      adv(1); var v;
      if (src[i] === '\\') v = escChar();
      else {
        if (src[i] === "'" || src[i] === '\n' || i >= n) err('empty character: put one character between the quotes', tl, tc);
        var cc = src.charCodeAt(i);
        if (cc > 127) err('a char holds one Latin letter, digit or sign; ' + src[i] + ' needs a string in "double quotes"', tl, tc);
        v = cc; adv(1);
      }
      if (src[i] !== "'") err("a char holds one character; for text use \"double quotes\"", tl, tc);
      adv(1);
      push({k: 'chr', val: v > 127 ? v - 256 : v, v: "'", line: tl, col: tc}); continue;
    }
    if (c === '"') {
      adv(1); var bytes = [], chunk = '';
      for (;;) {
        if (i >= n || src[i] === '\n') err('this "text" is not closed with "', tl, tc);
        if (src[i] === '"') { adv(1); break; }
        if (src[i] === '\\') {
          if (chunk) { bytes = bytes.concat(toBytes(chunk)); chunk = ''; }
          var b = escChar(); bytes.push(b > 127 ? b - 256 : b); continue;
        }
        chunk += src[i]; adv(1);
      }
      if (chunk) bytes = bytes.concat(toBytes(chunk));
      push({k: 'str', bytes: bytes, v: '"', line: tl, col: tc}); continue;
    }
    var three = src.substr(i, 3), two = src.substr(i, 2);
    if (OP3[three]) { adv(3); push({k: 'op', v: three, line: tl, col: tc}); continue; }
    if (OP2[two]) { adv(2); push({k: 'op', v: two, line: tl, col: tc}); continue; }
    if (OP1.indexOf(c) >= 0) { adv(1); push({k: 'op', v: c, line: tl, col: tc}); continue; }
    err('C++ has no use for the character ' + c + ' here');
  }
  toks.push({k: 'eof', v: '', line: line, col: col});
  return toks;
}

var PRIMW = {unsigned: 1, signed: 1, long: 1, short: 1, int: 1, char: 1, bool: 1, double: 1, float: 1, void: 1};
var QUAL = {'const': 1, constexpr: 1, 'static': 1, inline: 1, register: 1, volatile: 1, mutable: 1};
var TMPLS = {vector: 1, pair: 1, set: 1, multiset: 1, map: 1, unordered_map: 1, unordered_set: 1,
  unordered_multiset: 1, multimap: 1, stack: 1, queue: 1, deque: 1, priority_queue: 1, greater: 1, less: 1,
  array: 1, bitset: 1, numeric_limits: 1, tuple: 1, list: 1};
var SIMPLET = {string: 1, size_t: 1, auto: 1, int64_t: 1, uint64_t: 1, int32_t: 1, uint32_t: 1};
var KW = {'if': 1, 'else': 1, 'for': 1, 'while': 1, 'do': 1, 'return': 1, 'break': 1, 'continue': 1, 'switch': 1,
  'case': 1, 'default': 1, 'struct': 1, 'class': 1, 'true': 1, 'false': 1, 'using': 1, 'namespace': 1, 'typedef': 1,
  'sizeof': 1, 'template': 1, 'new': 1, 'delete': 1, 'goto': 1, 'int': 1, 'long': 1, 'short': 1, 'char': 1,
  'bool': 1, 'double': 1, 'float': 1, 'void': 1, 'unsigned': 1, 'signed': 1, 'const': 1, 'static': 1, 'auto': 1};
var BINP = {'||': 3, '&&': 4, '|': 5, '^': 6, '&': 7, '==': 8, '!=': 8, '<': 9, '<=': 9, '>': 9, '>=': 9,
  '<<': 10, '>>': 10, '+': 11, '-': 11, '*': 12, '/': 12, '%': 12};
var ASG = {'=': 1, '+=': 1, '-=': 1, '*=': 1, '/=': 1, '%=': 1, '&=': 1, '|=': 1, '^=': 1, '<<=': 1, '>>=': 1};

function Parser(toks, env) {
  this.t = toks; this.p = 0;
  this.tn = env ? env.tn : Object.create(null);
  this.al = env ? env.al : Object.create(null);
}
var PP = Parser.prototype;
PP.pk = function (o) { return this.t[Math.min(this.p + (o || 0), this.t.length - 1)]; };
PP.nx = function () { var t = this.t[this.p]; if (this.p < this.t.length - 1) this.p++; return t; };
PP.is = function (v, o) { var t = this.pk(o); return (t.k === 'op' || t.k === 'id') && t.v === v; };
PP.acc = function (v) { return this.is(v) ? this.nx() : null; };
PP.desc = function (t) { return t.k === 'eof' ? 'the end of the code' : t.k === 'str' ? 'a "text"' : t.k === 'chr' ? 'a character' : q(t.v); };
PP.err = function (msg, t) { t = t || this.pk(); throw new CErr(msg, t.line, t.col); };
PP.exp = function (v) {
  if (this.is(v)) return this.nx();
  var prev = this.t[this.p - 1], t = this.pk();
  if (v === ';' && prev && prev.line < t.line) throw new CErr('missing ' + q(';') + ' at the end of this line?', prev.line, prev.col + 1);
  this.err('expected ' + q(v) + ' here, not ' + this.desc(t));
};
PP.idTok = function (what) {
  var t = this.pk();
  if (t.k !== 'id' || KW[t.v]) this.err('expected ' + (what || 'a name') + ' here, not ' + this.desc(t));
  return this.nx();
};
PP.isType = function (o) {
  o = o || 0;
  var t = this.pk(o);
  if (t.k !== 'id') return false;
  if (PRIMW[t.v] || QUAL[t.v] || TMPLS[t.v] || SIMPLET[t.v] || this.tn[t.v]) return true;
  if (t.v === 'std' && this.is('::', o + 1)) return this.isType(o + 2);
  if ((t.v === 'struct' || t.v === 'class') && this.pk(o + 1).k === 'id' && this.tn[this.pk(o + 1).v]) return true;
  return false;
};
PP.parseType = function () {
  var self = this, t0 = this.pk(), cn = false, st = false, words = [], tn;
  function quals() {
    for (;;) {
      var t = self.pk();
      if (t.k !== 'id') break;
      if (QUAL[t.v]) { if (t.v === 'const' || t.v === 'constexpr') cn = true; if (t.v === 'static') st = true; self.nx(); }
      else if (t.v === 'std' && self.is('::', 1)) { self.nx(); self.nx(); }
      else if ((t.v === 'struct' || t.v === 'class') && self.pk(1).k === 'id' && self.tn[self.pk(1).v]) self.nx();
      else break;
    }
  }
  quals();
  while (this.pk().k === 'id' && PRIMW[this.pk().v]) words.push(this.nx().v);
  if (words.length) tn = this.primT(words, t0);
  else {
    var t = this.pk();
    if (t.k !== 'id') this.err('expected a type here, not ' + this.desc(t));
    this.nx();
    if (t.v === 'string') tn = {k: 'string'};
    else if (t.v === 'size_t' || t.v === 'uint64_t') tn = {k: 'prim', p: 'ull'};
    else if (t.v === 'int64_t') tn = {k: 'prim', p: 'll'};
    else if (t.v === 'int32_t') tn = {k: 'prim', p: 'int'};
    else if (t.v === 'uint32_t') tn = {k: 'prim', p: 'uint'};
    else if (t.v === 'auto') tn = {k: 'auto'};
    else if (TMPLS[t.v]) {
      this.exp('<');
      var args = [];
      if (!this.closing()) {
        do {
          if (this.pk().k === 'num') args.push({k: 'const', v: Number(this.nx().val)});
          else args.push(this.parseType());
        } while (this.acc(','));
      }
      this.closeAngle();
      tn = {k: 'tmpl', n: t.v, a: args};
    } else if (this.al[t.v]) tn = Object.assign({}, this.al[t.v]);
    else if (this.tn[t.v]) tn = {k: 'named', n: t.v};
    else this.err(q(t.v) + ' is not a type', t);
  }
  quals();
  tn.cn = cn || !!tn.cn; tn.st = st; tn.line = t0.line; tn.col = t0.col;
  return tn;
};
PP.primT = function (w, t0) {
  var c = {};
  w.forEach(function (x) { c[x] = (c[x] || 0) + 1; });
  if (c.long > 2 || (c.long && c.short) || (c.unsigned && c.signed)) this.err('this type does not exist', t0);
  var p;
  if (c['void']) p = 'void';
  else if (c.bool) p = 'bool';
  else if (c['char']) p = 'char';
  else if (c['double'] || c['float']) p = 'double';
  else if (c['short']) p = 'short';
  else if (c['long']) p = c.unsigned ? 'ull' : 'll';
  else p = c.unsigned ? 'uint' : 'int';
  return {k: 'prim', p: p};
};
PP.closing = function () { return this.is('>') || this.is('>>'); };
PP.closeAngle = function () {
  if (this.acc('>')) return;
  var t = this.pk();
  if (t.k === 'op' && t.v === '>>') { t.v = '>'; return; }
  if (t.k === 'op' && t.v === '>=') { t.v = '='; return; }
  if (t.k === 'op' && t.v === '>>=') { t.v = '>='; return; }
  this.err('expected > to close the < >');
};
PP.parseDeclarator = function () {
  var d = {ref: false, dims: [], init: null};
  if (this.acc('&')) d.ref = true;
  if (this.is('&&')) this.err('&& in a declaration is not used in this course');
  if (this.is('*')) this.err('pointers (*) are not used in this course: use a vector or an index instead');
  if (this.is('[')) this.err('[a, b] after auto (structured bindings) is not used in this course: use p.first and p.second');
  var nt = this.idTok('a variable name');
  d.name = nt.v; d.line = nt.line; d.col = nt.col;
  while (this.acc('[')) { d.dims.push(this.is(']') ? null : this.parseExpr()); this.exp(']'); }
  if (this.acc('=')) d.init = {k: '=', e: this.is('{') ? this.parseList() : this.parseAssign()};
  else if (this.is('(')) d.init = {k: '()', args: this.parseArgs()};
  else if (this.is('{')) d.init = {k: '{}', e: this.parseList()};
  return d;
};
PP.parseBlock = function () {
  var t = this.exp('{'), body = [];
  while (!this.is('}')) {
    if (this.pk().k === 'eof') this.err('this { is never closed with }', t);
    body.push(this.parseStmt());
  }
  var e = this.nx();
  return {k: 'block', body: body, line: t.line, end: e.line};
};
PP.parseStmt = function () {
  var t = this.pk(), L = t.line, c, e;
  if (t.k === 'op') {
    if (t.v === '{') return this.parseBlock();
    if (t.v === ';') { this.nx(); return {k: 'empty', line: L}; }
  }
  if (t.k === 'id') {
    switch (t.v) {
      case 'if':
        this.nx(); this.exp('('); c = this.parseExpr(); this.exp(')');
        var a = this.parseStmt(), b = null;
        if (this.acc('else')) b = this.parseStmt();
        return {k: 'if', c: c, a: a, b: b, line: L};
      case 'while':
        this.nx(); this.exp('('); c = this.parseExpr(); this.exp(')');
        return {k: 'while', c: c, body: this.parseStmt(), line: L};
      case 'do':
        this.nx();
        var body = this.parseStmt(), wt = this.exp('while');
        this.exp('('); c = this.parseExpr(); this.exp(')'); this.exp(';');
        return {k: 'do', body: body, c: c, line: L, cl: wt.line};
      case 'for': return this.parseFor();
      case 'switch': return this.parseSwitch();
      case 'break': case 'continue': this.nx(); this.exp(';'); return {k: t.v, line: L};
      case 'return':
        this.nx(); e = null;
        if (!this.is(';')) e = this.is('{') ? this.parseList() : this.parseExpr();
        this.exp(';');
        return {k: 'return', e: e, line: L, col: t.col};
      case 'using': case 'typedef': this.parseAlias(); return {k: 'empty', line: L};
      case 'struct': case 'class':
        if (this.pk(1).k === 'id' && this.is('{', 2)) this.err('write the struct outside the function, above it');
        break;
      case 'else': this.err('this else has no if before it (check the { } and the ;)');
      case 'case': case 'default': this.err(q(t.v) + ' can only be used inside a switch');
      case 'goto': this.err('goto is not used in this course');
    }
  }
  if (this.isType()) {
    var tn = this.parseType();
    if (this.pk().k === 'op' && (this.is('(') || this.is('{'))) {
      e = this.parsePostfix(this.ctorAfterType(tn));
      e = this.parseExprRest(e);
      this.exp(';');
      return {k: 'expr', e: e, line: L};
    }
    var vars = [this.parseDeclarator()];
    while (this.acc(',')) vars.push(this.parseDeclarator());
    this.exp(';');
    return {k: 'decl', tn: tn, vars: vars, line: L};
  }
  e = this.parseExpr(); this.exp(';');
  return {k: 'expr', e: e, line: L};
};
PP.parseExprRest = function (e) {
  var t = this.pk();
  if (t.k === 'op' && BINP[t.v]) {
    this.nx();
    e = {k: 'bin', op: t.v, a: e, b: this.parseBin(BINP[t.v] + 1), line: t.line, col: t.col};
  }
  return e;
};
PP.parseFor = function () {
  var L = this.nx().line, init = null;
  this.exp('(');
  if (!this.is(';')) {
    if (this.isType()) {
      var tn = this.parseType(), d = this.parseDeclarator();
      if (!d.init && !d.dims.length && this.acc(':')) {
        var e = this.is('{') ? this.parseList() : this.parseExpr();
        this.exp(')');
        return {k: 'rfor', tn: tn, d: d, e: e, body: this.parseStmt(), line: L};
      }
      var vars = [d];
      while (this.acc(',')) vars.push(this.parseDeclarator());
      init = {k: 'decl', tn: tn, vars: vars, line: L};
    } else init = {k: 'expr', e: this.parseExpr(), line: L};
  }
  this.exp(';');
  var c = this.is(';') ? null : this.parseExpr();
  this.exp(';');
  var inc = this.is(')') ? null : this.parseExpr();
  this.exp(')');
  return {k: 'for', init: init, c: c, inc: inc, body: this.parseStmt(), line: L};
};
PP.parseSwitch = function () {
  var L = this.nx().line;
  this.exp('('); var e = this.parseExpr(); this.exp(')');
  var ob = this.exp('{'), items = [], labels = [], def = -1;
  while (!this.is('}')) {
    if (this.pk().k === 'eof') this.err('this { is never closed with }', ob);
    var t = this.pk();
    if (this.acc('case')) { var v = this.parseCond(); this.exp(':'); labels.push({e: v, pos: items.length, line: t.line}); continue; }
    if (this.acc('default')) { this.exp(':'); def = items.length; continue; }
    if (!labels.length && def < 0) this.err('code inside a switch must come after a case');
    items.push(this.parseStmt());
  }
  this.nx();
  return {k: 'switch', e: e, labels: labels, def: def, items: items, line: L};
};
PP.parseAlias = function () {
  var t = this.nx();
  if (t.v === 'using') {
    if (this.acc('namespace')) { this.idTok(); this.exp(';'); return; }
    if (this.is('std') && this.is('::', 1)) { this.nx(); this.nx(); this.idTok(); this.exp(';'); return; }
    var name = this.idTok('a new type name').v;
    this.exp('=');
    var tn = this.parseType(); this.exp(';');
    this.al[name] = tn; this.tn[name] = 1;
    return;
  }
  var tn2 = this.parseType(), nm = this.idTok('a new type name').v;
  this.exp(';');
  this.al[nm] = tn2; this.tn[nm] = 1;
};
PP.parseExpr = function () {
  var e = this.parseAssign();
  while (this.is(',')) {
    var t = this.nx();
    e = {k: 'comma', a: e, b: this.parseAssign(), line: t.line, col: t.col};
  }
  return e;
};
PP.parseAssign = function () {
  if (this.is('{')) return this.parseList();
  var a = this.parseCond(), t = this.pk();
  if (t.k === 'op' && ASG[t.v]) {
    this.nx();
    var b = this.is('{') ? this.parseList() : this.parseAssign();
    return {k: 'assign', op: t.v, a: a, b: b, line: t.line, col: t.col};
  }
  return a;
};
PP.parseCond = function () {
  var c = this.parseBin(3);
  if (this.is('?')) {
    var t = this.nx(), a = this.parseExpr();
    this.exp(':');
    return {k: 'cond', c: c, a: a, b: this.parseAssign(), line: t.line, col: t.col};
  }
  return c;
};
PP.parseBin = function (min) {
  var a = this.parseUnary();
  for (;;) {
    var t = this.pk();
    if (t.k !== 'op') break;
    var pr = BINP[t.v];
    if (!pr || pr < min) break;
    this.nx();
    a = {k: 'bin', op: t.v, a: a, b: this.parseBin(pr + 1), line: t.line, col: t.col};
  }
  return a;
};
PP.parseUnary = function () {
  var t = this.pk();
  if (t.k === 'op') {
    if (t.v === '++' || t.v === '--' || t.v === '-' || t.v === '+' || t.v === '!' || t.v === '~') {
      this.nx();
      return {k: 'un', op: t.v, a: this.parseUnary(), line: t.line, col: t.col};
    }
    if (t.v === '*') { this.nx(); return {k: 'deref', a: this.parseUnary(), line: t.line, col: t.col}; }
    if (t.v === '&') this.err('& in front of a value (its address) is not used in this course');
    if (t.v === '(' && this.isType(1)) {
      var save = this.p;
      this.nx();
      var tn = this.parseType();
      if (this.acc(')')) return {k: 'cast', tn: tn, a: this.parseUnary(), line: t.line, col: t.col};
      this.p = save;
    }
  }
  if (t.k === 'id' && t.v === 'sizeof') {
    this.nx();
    if (this.is('(') && this.isType(1)) { this.nx(); var tn2 = this.parseType(); this.exp(')'); return {k: 'sizeof', tn: tn2, line: t.line, col: t.col}; }
    return {k: 'sizeof', a: this.parseUnary(), line: t.line, col: t.col};
  }
  if (t.k === 'id' && (t.v === 'new' || t.v === 'delete')) this.err(q(t.v) + ' is not used in this course: use a vector');
  return this.parsePostfix(this.parsePrimary());
};
PP.ctorAfterType = function (tn) {
  var t = this.pk();
  if (this.is('(')) return {k: 'ctor', tn: tn, args: this.parseArgs(), line: t.line, col: t.col};
  if (this.is('{')) return {k: 'ctor', tn: tn, args: this.parseList().items, brace: true, line: t.line, col: t.col};
  if (this.is('::') && tn.k === 'tmpl' && tn.n === 'numeric_limits') {
    this.nx();
    var w = this.idTok('max or min').v;
    this.exp('('); this.exp(')');
    return {k: 'nlim', tn: tn, w: w, line: t.line, col: t.col};
  }
  this.err('expected ( or { after the type');
};
PP.parsePrimary = function () {
  var t = this.pk();
  if (t.k === 'num') { this.nx(); return {k: 'num', ty: t.ty, val: t.val, line: t.line, col: t.col}; }
  if (t.k === 'chr') { this.nx(); return {k: 'chr', val: t.val, line: t.line, col: t.col}; }
  if (t.k === 'str') {
    this.nx();
    var bytes = t.bytes;
    while (this.pk().k === 'str') bytes = bytes.concat(this.nx().bytes);
    return {k: 'str', bytes: bytes, line: t.line, col: t.col};
  }
  if (t.k === 'op') {
    if (t.v === '(') { this.nx(); var e = this.parseExpr(); this.exp(')'); return e; }
    if (t.v === '{') return this.parseList();
    if (t.v === '[') this.err('lambdas [ ]( ){ } are not used in this course: write a separate function');
    this.err('expected a value here, not ' + this.desc(t));
  }
  if (t.k === 'id') {
    if (t.v === 'true' || t.v === 'false') { this.nx(); return {k: 'bool', val: t.v === 'true' ? 1 : 0, line: t.line, col: t.col}; }
    if (t.v === 'nullptr' || t.v === 'NULL') this.err('pointers are not used in this course');
    if (t.v === 'std' && this.is('::', 1)) { this.nx(); this.nx(); return this.parsePrimary(); }
    if (t.v === 'string' && this.is('::', 1)) {
      this.nx(); this.nx();
      var nm = this.idTok();
      if (nm.v !== 'npos') this.err('string::' + nm.v + ' is not supported here');
      return {k: 'id', name: 'string::npos', line: t.line, col: t.col};
    }
    if (this.isType() && !(this.tn[t.v] && !this.al[t.v] && !this.is('(', 1) && !this.is('{', 1))) {
      var tn = this.parseType();
      return this.ctorAfterType(tn);
    }
    if (KW[t.v]) this.err(q(t.v) + ' cannot be used here');
    this.nx();
    return {k: 'id', name: t.v, line: t.line, col: t.col};
  }
  this.err('expected a value here, not ' + this.desc(t));
};
PP.parsePostfix = function (e) {
  for (;;) {
    var t = this.pk();
    if (t.k !== 'op') break;
    if (t.v === '(') { e = {k: 'call', f: e, args: this.parseArgs(), line: t.line, col: t.col}; continue; }
    if (t.v === '[') { this.nx(); var i = this.parseExpr(); this.exp(']'); e = {k: 'idx', a: e, i: i, line: t.line, col: t.col}; continue; }
    if (t.v === '.' || t.v === '->') {
      this.nx();
      var nm = this.idTok('a member name');
      e = {k: 'mem', a: e, name: nm.v, arrow: t.v === '->', line: nm.line, col: nm.col};
      continue;
    }
    if (t.v === '++' || t.v === '--') { this.nx(); e = {k: 'post', op: t.v, a: e, line: t.line, col: t.col}; continue; }
    break;
  }
  return e;
};
PP.parseArgs = function () {
  this.exp('(');
  var args = [];
  if (this.acc(')')) return args;
  do { args.push(this.is('{') ? this.parseList() : this.parseAssign()); } while (this.acc(','));
  this.exp(')');
  return args;
};
PP.parseList = function () {
  var t = this.exp('{'), items = [];
  while (!this.is('}')) {
    items.push(this.is('{') ? this.parseList() : this.parseAssign());
    if (!this.acc(',')) break;
  }
  this.exp('}');
  return {k: 'list', items: items, line: t.line, col: t.col};
};
PP.parseTop = function () {
  var items = [];
  while (this.pk().k !== 'eof') {
    var t = this.pk();
    if (this.acc(';')) continue;
    if (t.k === 'id' && (t.v === 'using' || t.v === 'typedef')) { this.parseAlias(); continue; }
    if (t.k === 'id' && t.v === 'template') this.err('templates are not used in this course');
    if (t.k === 'id' && (t.v === 'struct' || t.v === 'class') && this.pk(1).k === 'id' && (this.is('{', 2) || this.is(';', 2))) {
      items.push(this.parseStruct()); continue;
    }
    if (!this.isType()) {
      if (t.k === 'id' && this.is('(', 1)) this.err('a function needs its return type in front, like int ' + t.v + '(...)');
      this.err('expected a function or a variable here, not ' + this.desc(t));
    }
    var tn = this.parseType();
    if (this.pk().k === 'id' && this.is('(', 1) && (this.is(')', 2) || this.isType(2))) { items.push(this.parseFunc(tn)); continue; }
    var vars = [this.parseDeclarator()];
    while (this.acc(',')) vars.push(this.parseDeclarator());
    this.exp(';');
    items.push({k: 'decl', tn: tn, vars: vars, line: t.line});
  }
  return items;
};
PP.parseFunc = function (ret) {
  var nt = this.nx(), params = [];
  this.exp('(');
  if (this.is('void') && this.is(')', 1)) this.nx();
  if (!this.acc(')')) {
    do {
      var pt = this.parseType(), pr = {tn: pt, ref: false, dims: [], line: pt.line, col: pt.col};
      if (this.acc('&')) pr.ref = true;
      if (this.is('*')) this.err('pointers (*) are not used in this course: use a vector, or & to change the caller\'s variable');
      if (this.pk().k === 'id' && !KW[this.pk().v]) { var pn = this.nx(); pr.name = pn.v; pr.line = pn.line; pr.col = pn.col; }
      while (this.acc('[')) { pr.dims.push(this.is(']') ? null : this.parseCond()); this.exp(']'); }
      if (this.acc('=')) pr.def = this.parseAssign();
      params.push(pr);
    } while (this.acc(','));
    this.exp(')');
  }
  while (this.is('const') || this.is('noexcept')) this.nx();
  if (this.acc(';')) return {k: 'func', ret: ret, name: nt.v, params: params, body: null, line: nt.line, col: nt.col};
  if (!this.is('{')) this.exp('{');
  var body = this.parseBlock();
  return {k: 'func', ret: ret, name: nt.v, params: params, body: body, line: nt.line, col: nt.col, end: body.end};
};
PP.parseStruct = function () {
  this.nx();
  var nt = this.idTok('the struct name'), name = nt.v;
  this.tn[name] = 1;
  if (this.acc(';')) return {k: 'empty'};
  this.exp('{');
  var fields = [];
  while (!this.is('}')) {
    if (this.pk().k === 'eof') this.err('this struct is never closed with }', nt);
    if (this.is(name) && this.is('(', 1)) this.err('constructors are not supported here: fill the parts with P p = {a, b} instead');
    if (this.is('public') || this.is('private')) { this.nx(); this.exp(':'); continue; }
    var ft = this.parseType();
    if (this.is('operator')) this.err('operator inside a struct is not supported here: give sort a compare function instead');
    if (this.pk().k === 'id' && this.is('(', 1)) this.err('functions inside a struct are not supported here: write them outside the struct');
    var ds = [this.parseDeclarator()];
    while (this.acc(',')) ds.push(this.parseDeclarator());
    this.exp(';');
    fields.push({tn: ft, ds: ds});
  }
  this.nx();
  var vars = null;
  if (!this.is(';')) { vars = [this.parseDeclarator()]; while (this.acc(',')) vars.push(this.parseDeclarator()); }
  this.exp(';');
  return {k: 'struct', name: name, fields: fields, line: nt.line, col: nt.col, vars: vars};
};

var TY = {};
['int', 'll', 'uint', 'ull', 'short', 'char', 'bool', 'double', 'void', 'string', 'cstr', 'ostream', 'manip', 'auto'].forEach(function (k) { TY[k] = {k: k}; });
var INTK = {bool: 1, 'char': 1, 'short': 1, 'int': 1, uint: 1, ll: 1, ull: 1};
function isInt(t) { return INTK[t.k] === 1; }
function isNum(t) { return INTK[t.k] === 1 || t.k === 'double'; }
function isBig(t) { return t.k === 'll' || t.k === 'ull'; }
function isUns(t) { return t.k === 'uint' || t.k === 'ull'; }
function isPrim(t) { return INTK[t.k] === 1 || t.k === 'double' || t.k === 'iter'; }
function isStr(t) { return t.k === 'string' || t.k === 'cstr'; }
function promote(t) { return (t.k === 'bool' || t.k === 'char' || t.k === 'short') ? TY['int'] : t; }
function common(a, b) {
  if (a.k === 'double' || b.k === 'double') return TY['double'];
  a = promote(a); b = promote(b);
  if (a.k === b.k) return a;
  var ra = isBig(a) ? 2 : 1, rb = isBig(b) ? 2 : 1, ua = isUns(a), ub = isUns(b);
  if (ua === ub) return ra >= rb ? a : b;
  var u = ua ? a : b, s = ua ? b : a, ru = ua ? ra : rb, rs = ua ? rb : ra;
  return ru >= rs ? u : s;
}
function tname(t) {
  switch (t.k) {
    case 'int': return 'int';
    case 'll': return 'long long';
    case 'uint': return 'unsigned int';
    case 'ull': return 'unsigned long long';
    case 'cstr': return '"text"';
    case 'vector': case 'deque': case 'stack': case 'queue': return t.k + '<' + tname(t.e) + '>';
    case 'set': return (t.multi ? 'multiset' : 'set') + '<' + tname(t.e) + '>';
    case 'map': return 'map<' + tname(t.kt) + ', ' + tname(t.vt) + '>';
    case 'pair': return 'pair<' + tname(t.a) + ', ' + tname(t.b) + '>';
    case 'pq': return 'priority_queue<' + tname(t.e) + (t.gt ? ', ..., greater<' + tname(t.e) + '>' : '') + '>';
    case 'struct': return t.name;
    case 'array': return tname(t.e) + '[]';
    case 'iter': return 'iterator';
    case 'ostream': return 'cout';
    case 'func': return 'a function';
    case 'cmpobj': return t.gt ? 'greater<>' : 'less<>';
    case 'manip': return 'a cout setting';
    default: return t.k;
  }
}
function sameT(a, b) {
  if (a === b) return true;
  if (a.k !== b.k) return false;
  switch (a.k) {
    case 'vector': case 'deque': case 'stack': case 'queue': case 'array': return sameT(a.e, b.e);
    case 'set': return sameT(a.e, b.e) && !!a.multi === !!b.multi;
    case 'pq': return sameT(a.e, b.e) && a.gt === b.gt;
    case 'map': return sameT(a.kt, b.kt) && sameT(a.vt, b.vt);
    case 'pair': return sameT(a.a, b.a) && sameT(a.b, b.b);
    case 'struct': return a.name === b.name;
    case 'iter': return sameT(a.e, b.e) && a.ck === b.ck && !!a.rev === !!b.rev;
    default: return true;
  }
}
function isCompound(t) { return !isPrim(t) && t.k !== 'cstr' && t.k !== 'void'; }

function dtrunc(v) { return isFinite(v) ? Math.trunc(v) : 0; }
function dtoll(v) { return isFinite(v) ? BigInt.asIntN(64, BigInt(Math.trunc(v))) : -9223372036854775808n; }
function convFn(f, t) {
  if (f.k === t.k) return null;
  var fb = isBig(f), fd = f.k === 'double';
  switch (t.k) {
    case 'bool': return fb ? function (v) { return v !== 0n ? 1 : 0; } : function (v) { return v ? 1 : 0; };
    case 'char': return fb ? function (v) { return Number(BigInt.asIntN(8, v)); } : fd ? function (v) { return (dtrunc(v) << 24) >> 24; } : function (v) { return (v << 24) >> 24; };
    case 'short': return fb ? function (v) { return Number(BigInt.asIntN(16, v)); } : fd ? function (v) { return (dtrunc(v) << 16) >> 16; } : function (v) { return (v << 16) >> 16; };
    case 'int': return fb ? function (v) { return Number(BigInt.asIntN(32, v)); } : fd ? function (v) { return dtrunc(v) | 0; } : function (v) { return v | 0; };
    case 'uint': return fb ? function (v) { return Number(BigInt.asUintN(32, v)); } : fd ? function (v) { return dtrunc(v) >>> 0; } : function (v) { return v >>> 0; };
    case 'll': return fb ? function (v) { return BigInt.asIntN(64, v); } : fd ? dtoll : function (v) { return BigInt(v); };
    case 'ull': return fb ? function (v) { return BigInt.asUintN(64, v); } : fd ? function (v) { return BigInt.asUintN(64, dtoll(v)); } : function (v) { return BigInt.asUintN(64, BigInt(v)); };
    case 'double': return fb ? function (v) { return Number(v); } : null;
  }
  return null;
}
function divz() { fail('division by zero'); }
function arith(op, k) {
  switch (k) {
    case 'int':
      switch (op) {
        case '+': return function (a, b) { return (a + b) | 0; };
        case '-': return function (a, b) { return (a - b) | 0; };
        case '*': return Math.imul;
        case '/': return function (a, b) { if (b === 0) divz(); return (a / b) | 0; };
        case '%': return function (a, b) { if (b === 0) divz(); return (a % b) | 0; };
        case '&': return function (a, b) { return a & b; };
        case '|': return function (a, b) { return a | b; };
        case '^': return function (a, b) { return a ^ b; };
        case '<<': return function (a, b) { return a << b; };
        case '>>': return function (a, b) { return a >> b; };
      }
      break;
    case 'uint':
      switch (op) {
        case '+': return function (a, b) { return (a + b) >>> 0; };
        case '-': return function (a, b) { return (a - b) >>> 0; };
        case '*': return function (a, b) { return Math.imul(a, b) >>> 0; };
        case '/': return function (a, b) { if (b === 0) divz(); return Math.floor(a / b); };
        case '%': return function (a, b) { if (b === 0) divz(); return a % b; };
        case '&': return function (a, b) { return (a & b) >>> 0; };
        case '|': return function (a, b) { return (a | b) >>> 0; };
        case '^': return function (a, b) { return (a ^ b) >>> 0; };
        case '<<': return function (a, b) { return (a << b) >>> 0; };
        case '>>': return function (a, b) { return a >>> b; };
      }
      break;
    case 'll': case 'ull':
      var W = k === 'll' ? function (v) { return BigInt.asIntN(64, v); } : function (v) { return BigInt.asUintN(64, v); };
      switch (op) {
        case '+': return function (a, b) { return W(a + b); };
        case '-': return function (a, b) { return W(a - b); };
        case '*': return function (a, b) { return W(a * b); };
        case '/': return function (a, b) { if (b === 0n) divz(); return W(a / b); };
        case '%': return function (a, b) { if (b === 0n) divz(); return W(a % b); };
        case '&': return function (a, b) { return W(a & b); };
        case '|': return function (a, b) { return W(a | b); };
        case '^': return function (a, b) { return W(a ^ b); };
        case '<<': return function (a, b) { return W(a << BigInt(b & 63)); };
        case '>>': return function (a, b) { return W(a >> BigInt(b & 63)); };
      }
      break;
    case 'double':
      switch (op) {
        case '+': return function (a, b) { return a + b; };
        case '-': return function (a, b) { return a - b; };
        case '*': return function (a, b) { return a * b; };
        case '/': return function (a, b) { return a / b; };
      }
  }
  return null;
}
var CMPOP = {
  '<': function (a, b) { return a < b ? 1 : 0; }, '>': function (a, b) { return a > b ? 1 : 0; },
  '<=': function (a, b) { return a <= b ? 1 : 0; }, '>=': function (a, b) { return a >= b ? 1 : 0; },
  '==': function (a, b) { return a === b ? 1 : 0; }, '!=': function (a, b) { return a !== b ? 1 : 0; }
};
function cmpNum(a, b) { return a < b ? -1 : a > b ? 1 : 0; }
function cmpBytes(a, b) {
  var n = Math.min(a.length, b.length);
  for (var i = 0; i < n; i++) { var x = a[i] & 255, y = b[i] & 255; if (x !== y) return x < y ? -1 : 1; }
  return a.length < b.length ? -1 : a.length > b.length ? 1 : 0;
}
function cmpFn(t, err) {
  if (isNum(t)) return cmpNum;
  switch (t.k) {
    case 'string': case 'cstr': return cmpBytes;
    case 'pair':
      var ca = cmpFn(t.a, err), cb = cmpFn(t.b, err);
      return function (x, y) { return ca(x[0], y[0]) || cb(x[1], y[1]); };
    case 'vector': case 'deque':
      var ce = cmpFn(t.e, err);
      return function (x, y) {
        var n = Math.min(x.length, y.length);
        for (var i = 0; i < n; i++) { var c = ce(x[i], y[i]); if (c) return c; }
        return cmpNum(x.length, y.length);
      };
    case 'iter': return function (x, y) { return cmpNum(x.i, y.i); };
    case 'struct': err('struct ' + t.name + ' has no < to put two of them in order: give sort a compare function, like sort(a, a + n, cmp)');
  }
  err(tname(t) + ' values cannot be put in order with <');
}
function copier(t) {
  switch (t.k) {
    case 'string': return function (a) { return a.slice(); };
    case 'vector': case 'deque': case 'stack': case 'queue': case 'pq': case 'array': case 'set':
      var ce = copier(t.e);
      return ce ? function (a) { return a.map(ce); } : function (a) { return a.slice(); };
    case 'map':
      var cv = copier(t.vt), ck = copier(t.kt);
      return function (a) { return a.map(function (e) { return [ck ? ck(e[0]) : e[0], cv ? cv(e[1]) : e[1]]; }); };
    case 'pair':
      var ca = copier(t.a), cb = copier(t.b);
      if (!ca && !cb) return function (p) { return [p[0], p[1]]; };
      return function (p) { return [ca ? ca(p[0]) : p[0], cb ? cb(p[1]) : p[1]]; };
    case 'struct':
      var fs = t.fields.map(function (f) { return [f.name, copier(f.t)]; });
      return function (o) {
        var r = {};
        for (var i = 0; i < fs.length; i++) { var c = fs[i][1], v = o[fs[i][0]]; r[fs[i][0]] = c && v !== undefined ? c(v) : v; }
        return r;
      };
  }
  return null;
}
function defFn(t, zero) {
  switch (t.k) {
    case 'int': case 'uint': case 'short': case 'char': case 'bool': case 'double':
      return zero ? function () { return 0; } : function () { return undefined; };
    case 'll': case 'ull': return zero ? function () { return 0n; } : function () { return undefined; };
    case 'string': case 'vector': case 'deque': case 'stack': case 'queue': case 'pq': case 'set': case 'map':
      return function () { return []; };
    case 'pair':
      var da = defFn(t.a, true), db = defFn(t.b, true);
      return function () { return [da(), db()]; };
    case 'struct':
      return function () {
        var o = {};
        for (var i = 0; i < t.fields.length; i++) { var f = t.fields[i]; o[f.name] = f.init ? f.init(null) : f.def(zero)(); }
        return o;
      };
    case 'array':
      var de = defFn(t.e, zero), n = t.n;
      return function () { var a = new Array(n); for (var i = 0; i < n; i++) a[i] = de(); return a; };
    case 'iter': return function () { return undefined; };
    case 'cmpobj': return function () { return 0; };
  }
  return function () { return undefined; };
}
function sizeOfT(t) {
  switch (t.k) {
    case 'bool': case 'char': return 1;
    case 'short': return 2;
    case 'int': case 'uint': return 4;
    case 'll': case 'ull': case 'double': return 8;
    case 'string': return 32;
    case 'pair': return sizeOfT(t.a) + sizeOfT(t.b);
    case 'struct': return t.fields.reduce(function (s, f) { return s + sizeOfT(f.t); }, 0);
    case 'array': return t.n > 0 ? t.n * sizeOfT(t.e) : 8;
    default: return 24;
  }
}

function chrLit(v) {
  var c = v & 255;
  if (c === 10) return "'\\n'";
  if (c === 9) return "'\\t'";
  if (c === 0) return "'\\0'";
  if (c === 39) return "'\\''";
  if (c === 92) return "'\\\\'";
  if (c >= 32 && c < 127) return "'" + String.fromCharCode(c) + "'";
  return String(v);
}
function strLit(b) {
  return '"' + fromBytes(b).replace(/\\/g, '\\\\').replace(/"/g, '\\"').replace(/\n/g, '\\n').replace(/\t/g, '\\t').replace(/\0/g, '\\0') + '"';
}
function pqOrder(t) {
  var c = cmpFn(t.e, function () { return null; });
  return t.gt ? function (x, y) { return c(x, y) < 0; } : function (x, y) { return c(x, y) > 0; };
}
function showV(t, v, full) { return sv(t, v, {n: full ? Infinity : 300}); }
function sv(t, v, B) {
  if (B.n <= 0) return '…';
  var s;
  if (v === undefined) s = '?';
  else switch (t.k) {
    case 'bool': s = v ? 'true' : 'false'; break;
    case 'char': s = chrLit(v); break;
    case 'int': case 'uint': case 'short': s = String(v); break;
    case 'll': case 'ull': s = v.toString(); break;
    case 'double': s = Number.isInteger(v) && Math.abs(v) < 1e15 ? v.toFixed(1) : String(v); break;
    case 'string': case 'cstr': s = strLit(v); break;
    case 'pair': s = '{' + sv(t.a, v[0], B) + ', ' + sv(t.b, v[1], B) + '}'; break;
    case 'struct': s = '{' + t.fields.map(function (f) { return f.name + ' = ' + sv(f.t, v[f.name], B); }).join(', ') + '}'; break;
    case 'map': s = seqShow(v, function (e) { return '[' + sv(t.kt, e[0], B) + '] = ' + sv(t.vt, e[1], B); }, B); break;
    case 'pq':
      var before = pqOrder(t);
      var srt = v.slice().sort(function (x, y) { return before(x, y) ? -1 : before(y, x) ? 1 : 0; });
      s = seqShow(srt, function (x) { return sv(t.e, x, B); }, B); break;
    case 'iter':
      if (!v.c || v.i < 0 || v.i >= v.c.length) s = 'end()';
      else s = '→ ' + (t.ck === 'map' ? '{' + sv(t.e.a, v.c[v.i][0], B) + ', ' + sv(t.e.b, v.c[v.i][1], B) + '}' : sv(t.e, v.c[v.i], B));
      break;
    case 'vector': case 'deque': case 'stack': case 'queue': case 'set': case 'array':
      s = seqShow(v, function (x) { return sv(t.e, x, B); }, B); break;
    default: s = '…';
  }
  B.n -= s.length;
  return s;
}
function seqShow(a, f, B) {
  var parts = [];
  for (var i = 0; i < a.length; i++) {
    if (B.n <= 0) { parts.push('…'); break; }
    var x = f(a[i]);
    B.n -= 2;
    parts.push(x);
  }
  return '{' + parts.join(', ') + '}';
}
function fmtD(v, os) {
  if (isNaN(v)) return '-nan';
  if (!isFinite(v)) return v < 0 ? '-inf' : 'inf';
  if (os.fixed) return v.toFixed(Math.min(os.prec, 100));
  var p = os.prec || 1;
  if (v === 0) return Object.is(v, -0) ? '-0' : '0';
  var s = v.toExponential(p - 1), ex = parseInt(s.split('e')[1], 10);
  if (ex < -4 || ex >= p) {
    var m = s.split('e')[0];
    if (m.indexOf('.') >= 0) m = m.replace(/0+$/, '').replace(/\.$/, '');
    return m + 'e' + (ex < 0 ? '-' : '+') + (Math.abs(ex) < 10 ? '0' : '') + Math.abs(ex);
  }
  var f = v.toFixed(Math.max(0, p - 1 - ex));
  if (f.indexOf('.') >= 0) f = f.replace(/0+$/, '').replace(/\.$/, '');
  return f;
}

function tick(F, line) {
  R.line = line;
  if (++R.steps > R.lim) fail('time limit: your code made more than ' + R.lim.toLocaleString('en') + ' steps. Is there a loop that never ends?', 'tle');
  if (R.tr) R.tr.stop(F, line);
}
function idxNum(v) {
  if (typeof v === 'bigint') return v > 9007199254740991n || v < -9007199254740991n ? Infinity : Number(v);
  return v;
}
function oob(i, n, what) {
  fail('index ' + i + ' is outside the ' + what + ': its size is ' + n + (n ? ', so the indexes go from 0 to ' + (n - 1) : ', it is empty') + '.');
}
function uninit(name) { fail(name + ' is used before it gets a value. In C++ it would hold a random number.'); }
function cells(n) {
  if (!(n >= 0)) fail('the size cannot be negative (' + n + ')');
  if (n > MAXCELLS) fail('this is too big for the browser (' + n + ' boxes). Use a smaller size here.');
  return n;
}
function lbound(a, v, cmp, lo, hi) {
  lo = lo || 0; hi = hi === undefined ? a.length : hi;
  while (lo < hi) { var m = (lo + hi) >> 1; if (cmp(a[m], v) < 0) lo = m + 1; else hi = m; }
  return lo;
}
function ubound(a, v, cmp, lo, hi) {
  lo = lo || 0; hi = hi === undefined ? a.length : hi;
  while (lo < hi) { var m = (lo + hi) >> 1; if (cmp(v, a[m]) < 0) hi = m; else lo = m + 1; }
  return lo;
}
function lbKey(a, k, cmp) {
  var lo = 0, hi = a.length;
  while (lo < hi) { var m = (lo + hi) >> 1; if (cmp(a[m][0], k) < 0) lo = m + 1; else hi = m; }
  return lo;
}
function heapPush(h, v, before) {
  h.push(v);
  var i = h.length - 1;
  while (i > 0) { var p = (i - 1) >> 1; if (!before(h[i], h[p])) break; var t = h[i]; h[i] = h[p]; h[p] = t; i = p; }
}
function heapPop(h, before) {
  var last = h.pop();
  if (!h.length) return;
  h[0] = last;
  var i = 0, n = h.length;
  for (;;) {
    var l = 2 * i + 1, r = l + 1, b = i;
    if (l < n && before(h[l], h[b])) b = l;
    if (r < n && before(h[r], h[b])) b = r;
    if (b === i) break;
    var t = h[i]; h[i] = h[b]; h[b] = t; i = b;
  }
}
function gcdN(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a; }
function gcdB(a, b) { if (a < 0n) a = -a; if (b < 0n) b = -b; while (b) { var t = a % b; a = b; b = t; } return a; }
var CT = {digit: 2048, alpha: 1024, upper: 256, lower: 512, space: 8192, alnum: 8, punct: 4, xdigit: 4096};
function ctype(w, c) {
  if (c < 0 || c > 127) return 0;
  var ch = String.fromCharCode(c);
  switch (w) {
    case 'digit': return /[0-9]/.test(ch) ? CT.digit : 0;
    case 'alpha': return /[A-Za-z]/.test(ch) ? CT.alpha : 0;
    case 'upper': return /[A-Z]/.test(ch) ? CT.upper : 0;
    case 'lower': return /[a-z]/.test(ch) ? CT.lower : 0;
    case 'space': return /[ \t\n\r\f\v]/.test(ch) ? CT.space : 0;
    case 'alnum': return /[A-Za-z0-9]/.test(ch) ? CT.alnum : 0;
    case 'punct': return c > 32 && c < 127 && !/[A-Za-z0-9]/.test(ch) ? CT.punct : 0;
    case 'xdigit': return /[0-9a-fA-F]/.test(ch) ? CT.xdigit : 0;
  }
  return 0;
}
function editDist(a, b) {
  if (Math.abs(a.length - b.length) > 2) return 9;
  var d = [];
  for (var i = 0; i <= a.length; i++) { d[i] = [i]; }
  for (var j = 1; j <= b.length; j++) d[0][j] = j;
  for (i = 1; i <= a.length; i++) for (j = 1; j <= b.length; j++)
    d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1].toLowerCase() === b[j - 1].toLowerCase() ? 0 : 1));
  return d[a.length][b.length];
}

function Tracer(prog, max) { this.prog = prog; this.max = max || 4000; this.steps = []; this.fs = []; this.full = false; this.lo = null; this.ld = ''; }
Tracer.prototype.val = function (fr, b) {
  if (b.ref) { var r = fr.s[b.k]; return r ? r[0][r[1]] : undefined; }
  return fr.s[b.k];
};
Tracer.prototype.out = function () {
  if (R.out !== this.lo) { this.lo = R.out; this.ld = utf8dec(R.out); }
  return this.ld;
};
Tracer.prototype.snap = function (line) {
  var fs = this.fs, top = fs[fs.length - 1], f = [], self = this;
  for (var i = 0; i < fs.length; i++) {
    var fr = fs[i], d = {};
    if (fr === top) fr.vars.forEach(function (b) { d[b.n] = showV(b.t, self.val(fr, b)); });
    f.push([fr.fn.name, fr.line, d]);
  }
  var g = {}, gl = [], loc = [];
  this.prog.gvars.forEach(function (b) {
    var v = R.G[b.k];
    g[b.n] = showV(b.t, v);
    gl.push({n: b.n, t: b.t, v: rawCopy(b.t, v)});
  });
  if (top) top.vars.forEach(function (b) { loc.push({n: b.n, t: b.t, v: rawCopy(b.t, self.val(top, b))}); });
  return {l: line, f: f, g: g, o: this.out(), raw: {L: loc, G: gl}};
};
Tracer.prototype.stop = function (F, line, r) {
  F.line = line;
  if (this.steps.length >= this.max) { this.full = true; return; }
  var st = this.snap(line);
  if (r) st.r = 1;
  this.steps.push(st);
};
Tracer.prototype.crash = function (line, msg) {
  var top = this.fs[this.fs.length - 1];
  if (!top) return;
  top.line = line;
  var st = this.snap(line);
  st.x = msg;
  this.steps.push(st);
};
Tracer.prototype.enter = function (F) { this.fs.push(F); };
Tracer.prototype.leave = function (F) {
  this.stop(F, F.fn.end);
  this.fs.pop();
  var c = this.fs[this.fs.length - 1];
  if (c) this.stop(c, c.line, 1);
};
var TOOBIG = {big: 1};
function countCells(v, lim) {
  if (!Array.isArray(v)) return v && typeof v === 'object' ? Object.keys(v).length : 1;
  var n = v.length;
  for (var i = 0; i < v.length && n <= lim; i++) if (typeof v[i] === 'object' && v[i] !== null) n += countCells(v[i], lim - n);
  return n;
}
function rawCopy(t, v) {
  if (v === undefined || !isCompound(t)) return v;
  if (countCells(v, RAWCELLS) > RAWCELLS) return TOOBIG;
  var c = copier(t);
  return c ? c(v) : v;
}

function Scope(up) { this.v = Object.create(null); this.up = up; }
Scope.prototype.look = function (n) { for (var s = this; s; s = s.up) if (s.v[n]) return s.v[n]; return null; };
Scope.prototype.names = function () { var r = []; for (var s = this; s; s = s.up) for (var n in s.v) r.push(n); return r; };

var BUILTIN_NAMES = ('min max swap abs llabs labs fabs sqrt cbrt exp log log2 log10 sin cos tan asin acos atan atan2 ' +
  'floor ceil round trunc pow hypot fmod gcd __gcd lcm __builtin_popcount __builtin_popcountll __builtin_ctz ' +
  '__builtin_ctzll __builtin_clz __builtin_clzll to_string stoi stol stoll stod isdigit isalpha isalnum isupper ' +
  'islower isspace ispunct isxdigit tolower toupper make_pair assert sort stable_sort reverse max_element ' +
  'min_element count count_if find accumulate fill iota unique lower_bound upper_bound binary_search ' +
  'next_permutation prev_permutation rotate is_sorted memset prev next distance setprecision setw setfill exit ' +
  'begin end').split(' ');

function Comp(prog, penv) {
  this.prog = prog; this.penv = penv;
}
var CP = Comp.prototype;
CP.err = function (msg, n) { throw new CErr(msg, n && n.line, n && n.col); };
CP.rt = function (tn) {
  var self = this;
  switch (tn.k) {
    case 'prim': return TY[tn.p];
    case 'string': return TY.string;
    case 'auto': return TY.auto;
    case 'named':
      var s = this.prog.structs[tn.n];
      if (!s) this.err(q(tn.n) + ' is not a type', tn);
      return s;
    case 'tmpl':
      var a = tn.a, n = tn.n;
      var arg = function (i) {
        if (!a[i] || a[i].k === 'const') self.err(n + ' needs a type inside < >', tn);
        return self.rt(a[i]);
      };
      switch (n) {
        case 'vector': return {k: 'vector', e: arg(0)};
        case 'deque': return {k: 'deque', e: arg(0)};
        case 'stack': return {k: 'stack', e: arg(0)};
        case 'queue': return {k: 'queue', e: arg(0)};
        case 'set': case 'unordered_set': return {k: 'set', e: arg(0)};
        case 'multiset': case 'unordered_multiset': return {k: 'set', e: arg(0), multi: true};
        case 'map': case 'unordered_map': return {k: 'map', kt: arg(0), vt: arg(1)};
        case 'pair': return {k: 'pair', a: arg(0), b: arg(1)};
        case 'priority_queue':
          var e = arg(0), gt = false;
          if (a.length >= 3) { var c = self.rt(a[2]); if (c.k !== 'cmpobj') self.err('the third part must be greater<...>', tn); gt = c.gt; }
          return {k: 'pq', e: e, gt: gt};
        case 'greater': case 'less': return {k: 'cmpobj', gt: n === 'greater', e: a.length ? arg(0) : null};
        case 'numeric_limits': return {k: 'nlim', e: arg(0)};
      }
      this.err(n + ' is not supported in the browser runner', tn);
  }
  this.err('unknown type', tn);
};
CP.cmp = function (t, n) { var self = this; return cmpFn(t, function (m) { self.err(m, n); }); };

CP.store = function (E, t, n) {
  var f = E.ev;
  if (sameT(E.t, t)) {
    if (E.lv && isCompound(t)) { var cp = copier(t); return function (F) { return cp(f(F)); }; }
    return f;
  }
  if (isNum(E.t) && isNum(t)) { var c = convFn(E.t, t); return c ? function (F) { return c(f(F)); } : f; }
  if (t.k === 'string' && E.t.k === 'cstr') return function (F) { return f(F).slice(); };
  if (t.k === 'pair' && E.t.k === 'pair') {
    var ca = this.store({t: E.t.a, ev: function (v) { return v[0]; }, lv: true}, t.a, n),
      cb = this.store({t: E.t.b, ev: function (v) { return v[1]; }, lv: true}, t.b, n);
    return function (F) { var p = f(F); return [ca(p), cb(p)]; };
  }
  if (t.k === 'cmpobj' && E.t.k === 'cmpobj') return f;
  var hint = '';
  if (isStr(t) && E.t.k === 'char') hint = ' Use "double quotes" for text, or string(1, c).';
  if (t.k === 'char' && isStr(E.t)) hint = ' A char uses \'single quotes\'.';
  if (isNum(t) && isStr(E.t)) hint = ' To read a number from text use stoi(s).';
  if (isStr(t) && isNum(E.t)) hint = ' To turn a number into text use to_string(x).';
  this.err('cannot use ' + tname(E.t) + ' where ' + tname(t) + ' is needed.' + hint, n);
};
CP.cTo = function (n, t, C) {
  if (n.k === 'list') return this.cList(n, t, C);
  return this.store(this.cx(n, C), t, n);
};
CP.cList = function (n, t, C) {
  var self = this, items = n.items;
  function each(et) { return items.map(function (x) { return self.cTo(x, et, C); }); }
  function evAll(fs, F) { var r = new Array(fs.length); for (var i = 0; i < fs.length; i++) r[i] = fs[i](F); return r; }
  switch (t.k) {
    case 'vector': case 'deque': case 'stack': case 'queue':
      var fs = each(t.e);
      return function (F) { return evAll(fs, F); };
    case 'pq':
      var fp = each(t.e), bf = pqOrder(t);
      return function (F) { var h = []; evAll(fp, F).forEach(function (v) { heapPush(h, v, bf); }); return h; };
    case 'set':
      var fset = each(t.e), cs = this.cmp(t.e, n), multi = t.multi;
      return function (F) {
        var a = evAll(fset, F).sort(cs);
        if (!multi) a = a.filter(function (v, i) { return i === 0 || cs(a[i - 1], v) !== 0; });
        return a;
      };
    case 'map':
      var pt = {k: 'pair', a: t.kt, b: t.vt}, fm = each(pt), ck = this.cmp(t.kt, n);
      return function (F) {
        var out = [];
        evAll(fm, F).forEach(function (e) { var j = lbKey(out, e[0], ck); if (j < out.length && ck(out[j][0], e[0]) === 0) return; out.splice(j, 0, e); });
        return out;
      };
    case 'array':
      var et = t.e, sub = et.k === 'array', de = sub ? null : defFn(et, true);
      var fa = items.map(function (x) { return sub && x.k === 'list' ? self.cList(x, et, C) : self.cTo(x, et, C); });
      return function (F, sz, lvl) {
        lvl = lvl || 0;
        var len = sz && sz[lvl] >= 0 ? sz[lvl] : fa.length;
        if (fa.length > len) fail('too many values for an array of size ' + len);
        var a = new Array(len);
        for (var i = 0; i < len; i++) {
          if (i < fa.length) a[i] = sub ? fa[i](F, sz, lvl + 1) : fa[i](F);
          else a[i] = sub ? zeroArr(et, sz, lvl + 1) : de();
        }
        return a;
      };
    case 'pair':
      if (items.length !== 2 && items.length !== 0) this.err('a pair needs exactly two values: {a, b}', n);
      if (!items.length) { var d0 = defFn(t, true); return d0; }
      var p0 = this.cTo(items[0], t.a, C), p1 = this.cTo(items[1], t.b, C);
      return function (F) { return [p0(F), p1(F)]; };
    case 'struct':
      if (items.length > t.fields.length) this.err(t.name + ' has only ' + t.fields.length + ' parts', n);
      var ff = t.fields.map(function (f, i) { return i < items.length ? self.cTo(items[i], f.t, C) : null; });
      return function (F) {
        var o = {};
        for (var i = 0; i < t.fields.length; i++) { var f = t.fields[i]; o[f.name] = ff[i] ? ff[i](F) : f.init ? f.init(F) : f.def(true)(); }
        return o;
      };
    case 'string':
      var fc = each(TY['char']);
      return function (F) { return evAll(fc, F); };
    case 'cmpobj': return function () { return 0; };
  }
  if (isNum(t)) {
    if (items.length > 1) this.err('one value is enough here', n);
    if (!items.length) return defFn(t, true);
    return this.cTo(items[0], t, C);
  }
  this.err('a { } list cannot make a ' + tname(t), n);
};
CP.ctorArgs = function (t, args, C, n) {
  var self = this, na = args.length;
  function count(a) { var E = self.cx(a, C); if (!isInt(E.t)) self.err('the size must be a whole number', a); var f = E.ev; return function (F) { return cells(idxNum(f(F))); }; }
  if (isNum(t)) {
    if (na === 0) return defFn(t, true);
    if (na !== 1) this.err(tname(t) + '( ) takes one value', n);
    var E = this.cx(args[0], C);
    if (!isNum(E.t)) this.store(E, t, args[0]);
    var c = convFn(E.t, t), f = E.ev;
    return c ? function (F) { return c(f(F)); } : f;
  }
  switch (t.k) {
    case 'string':
      if (na === 0) return function () { return []; };
      if (na === 1) return this.cTo(args[0], t, C);
      if (na === 2) {
        var r = this.rangeOf(args[0], args[1], C, 'string');
        if (r) return function (F) { var x = r.ev(F); return x[0].slice(x[1], x[2]); };
        var cn = count(args[0]), ch = this.cTo(args[1], TY['char'], C);
        return function (F) { var k = cn(F), v = ch(F), a = new Array(k); for (var i = 0; i < k; i++) a[i] = v; return a; };
      }
      break;
    case 'vector': case 'deque':
      if (na === 0) return function () { return []; };
      if (na === 1) {
        var E1 = this.cx(args[0], C);
        if (isInt(E1.t)) {
          var cnt = count(args[0]), d = defFn(t.e, true);
          return function (F) { var k = cnt(F), a = new Array(k); for (var i = 0; i < k; i++) a[i] = d(); return a; };
        }
        return this.store(E1, t, args[0]);
      }
      if (na === 2) {
        var rr = this.rangeOf(args[0], args[1], C, 'vector');
        if (rr) {
          var cv = this.store({t: rr.e, ev: function (v) { return v; }, lv: true}, t.e, n);
          return function (F) { var x = rr.ev(F), out = []; for (var i = x[1]; i < x[2]; i++) out.push(cv(x[0][i])); return out; };
        }
        var cn2 = count(args[0]), vv = this.cTo(args[1], t.e, C), cp = copier(t.e);
        return function (F) { var k = cn2(F), v = vv(F), a = new Array(k); for (var i = 0; i < k; i++) a[i] = cp ? cp(v) : v; return a; };
      }
      break;
    case 'set':
      if (na === 0) return function () { return []; };
      if (na === 2) {
        var rs = this.rangeOf(args[0], args[1], C, 'set'), cs = this.cmp(t.e, n), multi = t.multi;
        if (rs) return function (F) {
          var x = rs.ev(F), a = x[0].slice(x[1], x[2]).sort(cs);
          return multi ? a : a.filter(function (v, i) { return i === 0 || cs(a[i - 1], v) !== 0; });
        };
      }
      if (na === 1) return this.cTo(args[0], t, C);
      break;
    case 'map': case 'stack': case 'queue':
      if (na === 0) return function () { return []; };
      if (na === 1) return this.cTo(args[0], t, C);
      break;
    case 'pq':
      if (na === 0) return function () { return []; };
      if (na === 2) {
        var rq = this.rangeOf(args[0], args[1], C, 'priority_queue'), bf = pqOrder(t);
        if (rq) return function (F) { var x = rq.ev(F), h = []; for (var i = x[1]; i < x[2]; i++) heapPush(h, x[0][i], bf); return h; };
      }
      break;
    case 'pair':
      if (na === 0) return defFn(t, true);
      if (na === 2) { var a0 = this.cTo(args[0], t.a, C), a1 = this.cTo(args[1], t.b, C); return function (F) { return [a0(F), a1(F)]; }; }
      if (na === 1) return this.cTo(args[0], t, C);
      break;
    case 'struct':
      if (na === 0) return defFn(t, true);
      this.err(t.name + ' has no constructor: write ' + t.name + '{a, b} instead', n);
      break;
    case 'cmpobj': return function () { return 0; };
  }
  this.err('cannot make ' + tname(t) + ' from these ' + na + ' values', n);
};

CP.cx = function (n, C) {
  switch (n.k) {
    case 'num': var v = n.val; return {t: TY[n.ty], ev: function () { return v; }, lit: true};
    case 'chr': var cv = n.val; return {t: TY['char'], ev: function () { return cv; }, lit: true};
    case 'str': var b = n.bytes; return {t: TY.cstr, ev: function () { return b; }};
    case 'bool': var bv = n.val; return {t: TY.bool, ev: function () { return bv; }, lit: true};
    case 'id': return this.cId(n, C);
    case 'bin': return this.cBin(n, C);
    case 'assign': return this.cAssign(n, C);
    case 'un': return this.cUn(n, C);
    case 'post': return this.cPost(n, C);
    case 'deref': return this.deref(this.cx(n.a, C), n);
    case 'cond': return this.cCond(n, C);
    case 'comma':
      var A = this.cx(n.a, C), B = this.cx(n.b, C), fa = A.ev, fb = B.ev;
      return {t: B.t, ev: function (F) { fa(F); return fb(F); }};
    case 'call': return this.cCall(n, C);
    case 'idx': return this.cIdx(n, C);
    case 'mem': return this.cMem(n, C);
    case 'cast': return this.cCast(this.rt(n.tn), n.a, C, n);
    case 'ctor':
      var t = this.rt(n.tn);
      if (t.k === 'auto') this.err('auto needs a value to copy its type from', n);
      if (isNum(t) && !n.brace && n.args.length === 1) return this.cCast(t, n.args[0], C, n);
      var f = n.brace ? this.cList({k: 'list', items: n.args, line: n.line, col: n.col}, t, C) : this.ctorArgs(t, n.args, C, n);
      return {t: t, ev: f};
    case 'list': this.err('a { } list can only be used where its type is known, like vector<int> v = {1, 2};', n);
    case 'sizeof':
      if (n.tn) { var sz = BigInt(sizeOfT(this.rt(n.tn))); return {t: TY.ull, ev: function () { return sz; }}; }
      var SE = this.cx(n.a, C), st = SE.t, sf = SE.ev;
      if (st.k === 'array') {
        var leaf = st; while (leaf.k === 'array') leaf = leaf.e;
        var es = sizeOfT(leaf);
        return {t: TY.ull, ev: function (F) { return BigInt(countLeaves(sf(F)) * es); }};
      }
      var s2 = BigInt(sizeOfT(st));
      return {t: TY.ull, ev: function () { return s2; }};
    case 'nlim':
      var lt = this.rt(n.tn.a[0]), mx = n.w === 'max';
      var lim = {'int': [-2147483648, 2147483647], ll: [-9223372036854775808n, 9223372036854775807n], uint: [0, 4294967295],
        ull: [0n, 18446744073709551615n], 'char': [-128, 127], 'short': [-32768, 32767], 'double': [2.2250738585072014e-308, 1.7976931348623157e308], bool: [0, 1]}[lt.k];
      if (!lim || (n.w !== 'max' && n.w !== 'min')) this.err('numeric_limits supports only max() and min() of number types here', n);
      var lv = lim[mx ? 1 : 0];
      return {t: lt, ev: function () { return lv; }};
  }
  this.err('this is not supported here', n);
};
function zeroArr(t, sz, lvl) {
  var n = sz && sz[lvl] >= 0 ? sz[lvl] : 0, a = new Array(n);
  if (t.e.k === 'array') { for (var i = 0; i < n; i++) a[i] = zeroArr(t.e, sz, lvl + 1); }
  else { var d = defFn(t.e, true); for (var j = 0; j < n; j++) a[j] = d(); }
  return a;
}
function countLeaves(a) { if (!Array.isArray(a)) return 1; var s = 0; for (var i = 0; i < a.length; i++) s += countLeaves(a[i]); return s; }
CP.varE = function (b) {
  var k = b.k, name = q(b.n), prim = isPrim(b.t) && b.t.k !== 'iter', E = {t: b.t, lv: true, cn: b.cn, bind: b};
  if (b.g) {
    E.ev = prim ? function () { var v = R.G[k]; if (v === undefined) uninit(name); return v; } : function () { return R.G[k]; };
    E.loc = function () { return [R.G, k]; };
  } else if (b.ref) {
    E.ev = function (F) { var r = F.s[k], v = r[0][r[1]]; if (v === undefined && prim) uninit(name); return v; };
    E.loc = function (F) { return F.s[k]; };
  } else {
    E.ev = prim ? function (F) { var v = F.s[k]; if (v === undefined) uninit(name); return v; } : function (F) { return F.s[k]; };
    E.loc = function (F) { return [F.s, k]; };
  }
  return E;
};
var CONSTS = {
  INT_MAX: ['int', 2147483647], INT_MIN: ['int', -2147483648], UINT_MAX: ['uint', 4294967295],
  LLONG_MAX: ['ll', 9223372036854775807n], LLONG_MIN: ['ll', -9223372036854775808n],
  LONG_MAX: ['ll', 9223372036854775807n], LONG_MIN: ['ll', -9223372036854775808n],
  ULLONG_MAX: ['ull', 18446744073709551615n], SHRT_MAX: ['int', 32767], SHRT_MIN: ['int', -32768],
  CHAR_MAX: ['int', 127], CHAR_MIN: ['int', -128], 'string::npos': ['ull', 18446744073709551615n],
  M_PI: ['double', Math.PI], EOF: ['int', -1], RAND_MAX: ['int', 2147483647]
};
CP.suggest = function (name, C) {
  var best = null, bd = 3;
  var pool = C.sc.names().concat(Object.keys(this.prog.funcs), BUILTIN_NAMES);
  pool.forEach(function (x) { var d = editDist(name, x); if (d < bd && x !== name) { bd = d; best = x; } });
  return best ? ' Did you mean ' + q(best) + '?' : '';
};
CP.cId = function (n, C) {
  var b = C.sc.look(n.name);
  if (b) return this.varE(b);
  var c = CONSTS[n.name];
  if (c) { var t = TY[c[0]], v = c[1]; return {t: t, ev: function () { return v; }, lit: true}; }
  switch (n.name) {
    case 'cout': case 'cerr': case 'clog': return {t: TY.ostream, ev: function () { return 0; }};
    case 'cin': case 'scanf': case 'getline': case 'getchar':
      this.err('there is no input here: the data is already in the brackets of the function. (If you wrote a main, delete it: the page calls your function itself.)', n);
      break;
    case 'printf': case 'puts': this.err('use cout here instead of ' + n.name, n); break;
    case 'endl': return {t: TY.manip, ev: function () { return {m: 'endl'}; }};
    case 'fixed': return {t: TY.manip, ev: function () { return {m: 'fixed'}; }};
    case 'boolalpha': return {t: TY.manip, ev: function () { return {m: 'ba'}; }};
    case 'left': case 'right': case 'flush': return {t: TY.manip, ev: function () { return {m: 'none'}; }};
  }
  if (this.prog.funcs[n.name]) { var fo = this.prog.funcs[n.name]; return {t: {k: 'func', f: fo}, ev: function () { return fo; }}; }
  if (BUILTIN_NAMES.indexOf(n.name) >= 0) this.err(q(n.name) + ' must be called with ( ), like ' + n.name + '(...)', n);
  this.err(q(n.name) + ' was not declared.' + this.suggest(n.name, C), n);
};
CP.boolOf = function (E, n) {
  if (isNum(E.t)) return E.ev;
  if (isStr(E.t)) this.err('text is not true or false: compare it, like s == "yes", or use !s.empty()', n);
  this.err('a condition needs a number or a bool, not ' + tname(E.t), n);
};
CP.strPart = function (E, n) {
  if (isStr(E.t)) return E.ev;
  if (isInt(E.t)) { var c = E.t.k === 'char' ? null : convFn(E.t, TY['char']), f = E.ev; return function (F) { var v = f(F); return [c ? c(v) : v]; }; }
  this.err('cannot join text and ' + tname(E.t), n);
};
CP.iterLike = function (E) {
  if (E.t.k === 'array') { var f = E.ev; return {t: {k: 'iter', e: E.t.e, ck: 'seq'}, ev: function (F) { return {c: f(F), i: 0}; }}; }
  if (E.t.k === 'iter') return E;
  return null;
};
CP.cBin = function (n, C) {
  var op = n.op, self = this;
  if (op === '&&' || op === '||') {
    var la = this.boolOf(this.cx(n.a, C), n.a), lb = this.boolOf(this.cx(n.b, C), n.b);
    return {t: TY.bool, ev: op === '&&' ? function (F) { return la(F) && lb(F) ? 1 : 0; } : function (F) { return la(F) || lb(F) ? 1 : 0; }};
  }
  var A = this.cx(n.a, C);
  if (A.t.k === 'ostream') {
    if (op !== '<<') this.err('use << with cout', n);
    return this.cOut(A, n.b, C);
  }
  var B = this.cx(n.b, C), ta = A.t, tb = B.t, fa = A.ev, fb = B.ev;
  if (ta.k === 'manip' || tb.k === 'manip') this.err(tname(ta.k === 'manip' ? ta : tb) + ' only works after cout <<', n);
  if (isStr(ta) || isStr(tb)) {
    if (op === '+') {
      if (ta.k === 'cstr' && tb.k === 'cstr') this.err('two "texts" cannot be added: make the first one a string, like string("ab") + "cd"', n);
      if (ta.k === 'cstr' && isNum(tb) && tb.k !== 'char') this.err('"text" + number does not join them in C++: write string("text") + to_string(x)', n);
      var pa = this.strPart(A, n.a), pb = this.strPart(B, n.b);
      return {t: TY.string, ev: function (F) { return pa(F).concat(pb(F)); }};
    }
    if (CMPOP[op]) {
      if (!isStr(ta) || !isStr(tb)) this.err('cannot compare ' + tname(ta) + ' with ' + tname(tb) + (ta.k === 'char' || tb.k === 'char' ? ': a char is in \'single quotes\', text in "double quotes"' : ''), n);
      if (ta.k === 'cstr' && tb.k === 'cstr') this.err('compare strings, not two "texts"', n);
      var co = CMPOP[op];
      return {t: TY.bool, ev: function (F) { return co(cmpBytes(fa(F), fb(F)), 0); }};
    }
    this.err(op + ' does not work on text', n);
  }
  var ia = this.iterLike(A), ib = this.iterLike(B);
  if ((ta.k === 'iter' || tb.k === 'iter') || ((ta.k === 'array' || tb.k === 'array') && (op === '+' || op === '-'))) {
    if (ia && ib) {
      if (op === '-') { var fia = ia.ev, fib = ib.ev, rv = ia.t.rev; return {t: TY.ll, ev: function (F) { var x = fia(F), y = fib(F); return BigInt(rv ? y.i - x.i : x.i - y.i); }}; }
      if (CMPOP[op]) { var cop = CMPOP[op], g1 = ia.ev, g2 = ib.ev; return {t: TY.bool, ev: function (F) { return cop(g1(F).i, g2(F).i); }}; }
    }
    if ((op === '+' || op === '-') && (ia && isInt(tb) || (op === '+' && ib && isInt(ta)))) {
      var I = ia && isInt(tb) ? ia : ib, N = I === ia ? B : A, fi = I.ev, fn = N.ev, sg = op === '-' ? -1 : 1;
      if (I.t.ck !== 'seq') this.err('set and map iterators move only with ++ and --, or next(it) and prev(it)', n);
      var dir = I.t.rev ? -sg : sg;
      return {t: I.t, ev: function (F) { var it = fi(F); return {c: it.c, i: it.i + dir * idxNum(fn(F))}; }};
    }
    this.err('cannot use ' + op + ' here', n);
  }
  if (isCompound(ta) || isCompound(tb)) {
    if (CMPOP[op] && sameT(ta, tb)) {
      var cc = this.cmp(ta, n), cop2 = CMPOP[op];
      return {t: TY.bool, ev: function (F) { return cop2(cc(fa(F), fb(F)), 0); }};
    }
    if (ta.k === 'array' || tb.k === 'array') this.err('a whole array cannot be used with ' + op + ': work with its elements', n);
    this.err('cannot use ' + op + ' on ' + tname(ta) + (sameT(ta, tb) ? '' : ' and ' + tname(tb)), n);
  }
  if (!isNum(ta) || !isNum(tb)) this.err('cannot use ' + op + ' on ' + tname(ta) + ' and ' + tname(tb), n);
  if (CMPOP[op]) {
    var ct = common(ta, tb), c1 = convFn(ta, ct), c2 = convFn(tb, ct), cmpf = CMPOP[op];
    if (!c1 && !c2) return {t: TY.bool, ev: function (F) { return cmpf(fa(F), fb(F)); }};
    return {t: TY.bool, ev: function (F) { var x = fa(F), y = fb(F); return cmpf(c1 ? c1(x) : x, c2 ? c2(y) : y); }};
  }
  if (op === '<<' || op === '>>') {
    var lt = promote(ta);
    if (lt.k === 'double' || tb.k === 'double') this.err(op + ' works only on whole numbers', n);
    var cl = convFn(ta, lt), sh = arith(op, lt.k), cr = isBig(tb) ? function (v) { return Number(BigInt.asIntN(32, v)); } : null;
    return {t: lt, ev: function (F) { var x = fa(F), y = fb(F); return sh(cl ? cl(x) : x, cr ? cr(y) : y); }};
  }
  var rt2 = common(ta, tb);
  if (rt2.k === 'double' && (op === '%' || op === '&' || op === '|' || op === '^')) this.err(op + ' works only on whole numbers, not double' + (op === '%' ? ' (use fmod)' : ''), n);
  var fop = arith(op, rt2.k), d1 = convFn(ta, rt2), d2 = convFn(tb, rt2);
  if (!fop) this.err('cannot use ' + op + ' here', n);
  if (!d1 && !d2) return {t: rt2, ev: function (F) { return fop(fa(F), fb(F)); }};
  return {t: rt2, ev: function (F) { var x = fa(F), y = fb(F); return fop(d1 ? d1(x) : x, d2 ? d2(y) : y); }};
};
CP.cOut = function (A, bn, C) {
  var pa = A.ev, B = this.cx(bn, C), t = B.t, f = B.ev, pr;
  function put(s) {
    var os = R.os;
    if (os.w) { if (s.length < os.w) s = new Array(os.w - s.length + 1).join(os.fill) + s; os.w = 0; }
    R.out += s;
    if (R.out.length > MAXOUT) fail('too much output (more than ' + MAXOUT + ' characters)');
  }
  if (t.k === 'manip') pr = function (F) {
    var m = f(F), os = R.os;
    if (m.m === 'endl') put('\n');
    else if (m.m === 'fixed') os.fixed = true;
    else if (m.m === 'prec') os.prec = m.n;
    else if (m.m === 'w') os.w = m.n;
    else if (m.m === 'fill') os.fill = String.fromCharCode(m.c & 255);
    else if (m.m === 'ba') os.ba = true;
  };
  else if (t.k === 'bool') pr = function (F) { var v = f(F); put(R.os.ba ? (v ? 'true' : 'false') : (v ? '1' : '0')); };
  else if (t.k === 'char') pr = function (F) { put(String.fromCharCode(f(F) & 255)); };
  else if (isInt(t)) pr = function (F) { put(String(f(F))); };
  else if (t.k === 'double') pr = function (F) { put(fmtD(f(F), R.os)); };
  else if (isStr(t)) pr = function (F) { put(bstr(f(F))); };
  else if (t.k === 'ostream') this.err('cout << cout? Check the << signs', bn);
  else this.err('cout cannot print a whole ' + tname(t) + ': print its parts one by one, in a loop', bn);
  return {t: TY.ostream, ev: function (F) { pa(F); pr(F); return 0; }};
};
CP.needLv = function (E, n, what) {
  if (!E.loc) this.err('the left side of ' + what + ' must be a variable or an element', n);
  if (E.cn) this.err('this is const: it cannot be changed', n);
  if (E.t.k === 'array') this.err('a whole array cannot be changed with ' + what + ': copy it element by element', n);
};
CP.cAssign = function (n, C) {
  var L = this.cx(n.a, C), op = n.op;
  this.needLv(L, n.a, op);
  var lt = L.t, loc = L.loc;
  if (op === '=') {
    var V = this.cTo(n.b, lt, C);
    return {t: lt, ev: function (F) { var v = V(F), l = loc(F); l[0][l[1]] = v; return v; }};
  }
  var B = this.cx(n.b, C), bop = op.slice(0, -1), fb = B.ev, name = n.a.k === 'id' ? q(n.a.name) : 'this element';
  if (lt.k === 'string' && bop === '+') {
    var part = this.strPart(B, n.b);
    return {t: lt, ev: function (F) { var add = part(F), l = loc(F), s = l[0][l[1]]; if (add === s) add = add.slice(); for (var i = 0; i < add.length; i++) s.push(add[i]); return s; }};
  }
  if (lt.k === 'iter' && (bop === '+' || bop === '-') && isInt(B.t)) {
    var sg = (bop === '-' ? -1 : 1) * (lt.rev ? -1 : 1);
    return {t: lt, ev: function (F) { var l = loc(F), it = l[0][l[1]], nv = {c: it.c, i: it.i + sg * idxNum(fb(F))}; l[0][l[1]] = nv; return nv; }};
  }
  if (!isNum(lt) || !isNum(B.t)) this.err('cannot use ' + op + ' on ' + tname(lt) + ' and ' + tname(B.t), n);
  var shift = bop === '<<' || bop === '>>', ct = shift ? promote(lt) : common(lt, B.t);
  if (ct.k === 'double' && (shift || bop === '%' || bop === '&' || bop === '|' || bop === '^')) this.err(op + ' works only on whole numbers', n);
  var fn = arith(bop, ct.k), ca = convFn(lt, ct), cb = shift ? (isBig(B.t) ? function (v) { return Number(v); } : null) : convFn(B.t, ct), back = convFn(ct, lt);
  return {t: lt, ev: function (F) {
    var r = fb(F), l = loc(F), o = l[0][l[1]];
    if (o === undefined) uninit(name);
    var x = fn(ca ? ca(o) : o, cb ? cb(r) : r);
    if (back) x = back(x);
    l[0][l[1]] = x;
    return x;
  }};
};
function stepFn(t, d, err) {
  switch (t.k) {
    case 'int': return function (v) { return (v + d) | 0; };
    case 'uint': return function (v) { return (v + d) >>> 0; };
    case 'char': return function (v) { return ((v + d) << 24) >> 24; };
    case 'short': return function (v) { return ((v + d) << 16) >> 16; };
    case 'll': var bd = BigInt(d); return function (v) { return BigInt.asIntN(64, v + bd); };
    case 'ull': var bu = BigInt(d); return function (v) { return BigInt.asUintN(64, v + bu); };
    case 'double': return function (v) { return v + d; };
    case 'iter': var dd = t.rev ? -d : d; return function (v) { return {c: v.c, i: v.i + dd}; };
  }
  err();
}
CP.cUn = function (n, C) {
  var op = n.op, A = this.cx(n.a, C), t = A.t, f = A.ev, self = this;
  if (op === '++' || op === '--') {
    this.needLv(A, n.a, op);
    var st = stepFn(t, op === '++' ? 1 : -1, function () { self.err(op + ' does not work on ' + tname(t), n); }), loc = A.loc, name = n.a.k === 'id' ? q(n.a.name) : 'this element';
    return {t: t, ev: function (F) { var l = loc(F), o = l[0][l[1]]; if (o === undefined) uninit(name); var v = st(o); l[0][l[1]] = v; return v; }};
  }
  if (op === '!') { var bf = this.boolOf(A, n.a); return {t: TY.bool, ev: function (F) { return bf(F) ? 0 : 1; }}; }
  if (!isNum(t)) this.err(op + ' does not work on ' + tname(t), n);
  var pt = promote(t), c = convFn(t, pt);
  if (op === '+') return {t: pt, ev: c ? function (F) { return c(f(F)); } : f};
  if (op === '-') {
    var neg = {'int': function (v) { return (-v) | 0; }, uint: function (v) { return (-v) >>> 0; }, ll: function (v) { return BigInt.asIntN(64, -v); },
      ull: function (v) { return BigInt.asUintN(64, -v); }, 'double': function (v) { return -v; }}[pt.k];
    return {t: pt, ev: function (F) { var v = f(F); return neg(c ? c(v) : v); }};
  }
  if (op === '~') {
    if (pt.k === 'double') this.err('~ works only on whole numbers', n);
    var inv = {'int': function (v) { return ~v; }, uint: function (v) { return (~v) >>> 0; }, ll: function (v) { return BigInt.asIntN(64, ~v); },
      ull: function (v) { return BigInt.asUintN(64, ~v); }}[pt.k];
    return {t: pt, ev: function (F) { var v = f(F); return inv(c ? c(v) : v); }};
  }
  this.err('unknown operator ' + op, n);
};
CP.cPost = function (n, C) {
  var A = this.cx(n.a, C), self = this, op = n.op;
  this.needLv(A, n.a, op);
  var st = stepFn(A.t, op === '++' ? 1 : -1, function () { self.err(op + ' does not work on ' + tname(A.t), n); }), loc = A.loc, name = n.a.k === 'id' ? q(n.a.name) : 'this element';
  return {t: A.t, ev: function (F) { var l = loc(F), o = l[0][l[1]]; if (o === undefined) uninit(name); l[0][l[1]] = st(o); return o; }};
};
CP.cCond = function (n, C) {
  var c = this.boolOf(this.cx(n.c, C), n.c), A = this.cx(n.a, C), B = this.cx(n.b, C), t;
  if (sameT(A.t, B.t)) t = A.t;
  else if (isNum(A.t) && isNum(B.t)) t = common(A.t, B.t);
  else if (isStr(A.t) && isStr(B.t)) t = TY.string;
  else this.err('the two sides of ? : must have the same type, not ' + tname(A.t) + ' and ' + tname(B.t), n);
  if (t.k === 'cstr') t = TY.cstr;
  var fa = sameT(A.t, t) ? A.ev : this.store(A, t, n.a), fb = sameT(B.t, t) ? B.ev : this.store(B, t, n.b);
  return {t: t, ev: function (F) { return c(F) ? fa(F) : fb(F); }};
};
CP.cCast = function (t, an, C, n) {
  var E = this.cx(an, C);
  if (isNum(t) && isNum(E.t)) { var c = convFn(E.t, t), f = E.ev; return {t: t, ev: c ? function (F) { return c(f(F)); } : f}; }
  if (t.k === 'string' && isStr(E.t)) return {t: t, ev: this.store(E, t, an)};
  if (sameT(t, E.t)) return {t: t, ev: E.ev};
  this.err('cannot turn ' + tname(E.t) + ' into ' + tname(t) + (isNum(t) && isStr(E.t) ? ': use stoi(s) for text' : ''), n);
};
CP.deref = function (E, n) {
  var t = E.t;
  if (t.k === 'array') { var fa = E.ev, ea = t.e; return {t: ea, lv: true, ev: function (F) { var a = fa(F); if (!a.length) oob(0, 0, 'array'); return a[0]; }, loc: function (F) { return [fa(F), 0]; }}; }
  if (t.k !== 'iter') this.err('* in front works only on iterators, like *max_element(...) or *s.begin()', n);
  var f = E.ev, et = t.e, prim = isPrim(et);
  function at(F) { var it = f(F); if (!it || !it.c || it.i < 0 || it.i >= it.c.length) fail('this iterator points outside the container (perhaps at end()), so * cannot read it'); return it; }
  return {t: et, lv: true, cn: t.ck !== 'seq',
    ev: function (F) { var it = at(F), v = it.c[it.i]; if (v === undefined && prim) uninit('this element'); return v; },
    loc: function (F) { var it = at(F); return [it.c, it.i]; }};
};
CP.cIdx = function (n, C) {
  var A = this.cx(n.a, C), t = A.t;
  if (t.k === 'map') return this.mapIndex(A, n, C);
  var I = this.cx(n.i, C);
  if (!isInt(I.t)) this.err('an index must be a whole number' + (I.t.k === 'double' ? ', not double' : ''), n.i);
  var et, what;
  if (t.k === 'array' || t.k === 'vector' || t.k === 'deque') { et = t.e; what = t.k === 'array' ? 'array' : t.k; }
  else if (t.k === 'string') { et = TY['char']; what = 'string'; }
  else if (t.k === 'cstr') { et = TY['char']; what = 'text'; }
  else if (t.k === 'iter' && t.ck === 'seq') { var fi0 = A.ev, fx0 = I.ev; et = t.e; return {t: et, lv: true, ev: function (F) { var it = fi0(F), j = it.i + idxNum(fx0(F)); if (j < 0 || j >= it.c.length) oob(j, it.c.length, 'container'); return it.c[j]; }, loc: function (F) { var it = fi0(F); return [it.c, it.i + idxNum(fx0(F))]; }}; }
  else if (t.k === 'set') this.err('a set has no [ ]: use s.count(x) to ask if x is there, or walk it with for (int x : s)', n);
  else if (t.k === 'stack' || t.k === 'queue' || t.k === 'pq') this.err('a ' + t.k + ' has no [ ]: only its ' + (t.k === 'queue' ? 'front' : 'top') + ' can be seen', n);
  else this.err('[ ] does not work on ' + tname(t), n);
  var fa = A.ev, fi = I.ev, big = isBig(I.t), prim = isPrim(et), isS = t.k === 'string' || t.k === 'cstr';
  var nm = n.a.k === 'id' ? n.a.name : null;
  return {t: et, lv: true, cn: A.cn || t.k === 'cstr',
    ev: function (F) {
      var a = fa(F), i = fi(F);
      if (big) i = idxNum(i);
      if (i >= 0 && i < a.length) { var v = a[i]; if (v === undefined && prim) uninit(nm ? q(nm + '[' + i + ']') : 'this element'); return v; }
      if (isS && i === a.length) return 0;
      oob(i, a.length, what);
    },
    loc: function (F) {
      var a = fa(F), i = fi(F);
      if (big) i = idxNum(i);
      if (!(i >= 0 && i < a.length)) oob(i, a.length, what);
      return [a, i];
    }};
};
CP.mapIndex = function (A, n, C) {
  var t = A.t, K = this.cTo(n.i, t.kt, C), ck = this.cmp(t.kt, n), dv = defFn(t.vt, true), fm = A.ev;
  if (A.cn) this.err('m[key] can add a key, so it does not work on a const map: use m.at(key)', n);
  var loc = function (F) {
    var m = fm(F), key = K(F), j = lbKey(m, key, ck);
    if (j < m.length && ck(m[j][0], key) === 0) return [m[j], 1];
    var e = [key, dv()];
    m.splice(j, 0, e);
    return [e, 1];
  };
  return {t: t.vt, lv: true, ev: function (F) { var l = loc(F); return l[0][1]; }, loc: loc};
};
CP.member = function (A, key, et, nm) {
  var fa = A.ev, prim = isPrim(et);
  return {t: et, lv: A.lv !== false, cn: A.cn,
    ev: function (F) { var v = fa(F)[key]; if (v === undefined && prim) uninit(q(nm)); return v; },
    loc: function (F) { return [fa(F), key]; }};
};
CP.cMem = function (n, C) {
  var A = this.cx(n.a, C);
  if (n.arrow) {
    if (A.t.k !== 'iter') this.err('-> works only on iterators here: use . instead', n);
    A = this.deref(A, n);
    if (A.t.k === 'pair' && A.cn && n.name === 'second') A.cn = false;
  }
  var t = A.t, nm = (n.a.k === 'id' ? n.a.name : '') + '.' + n.name;
  if (t.k === 'pair') {
    if (n.name !== 'first' && n.name !== 'second') this.err('a pair has only .first and .second', n);
    return this.member(A, n.name === 'first' ? 0 : 1, n.name === 'first' ? t.a : t.b, nm);
  }
  if (t.k === 'struct') {
    var f = t.fm[n.name];
    if (!f) {
      var best = null, bd = 3;
      t.fields.forEach(function (x) { var d = editDist(n.name, x.name); if (d < bd) { bd = d; best = x.name; } });
      this.err(q(n.name) + ' is not a part of ' + t.name + (best ? '. Did you mean ' + q(best) + '?' : ''), n);
    }
    return this.member(A, n.name, f.t, nm);
  }
  if (t.k === 'iter') this.err('use -> on an iterator, like it->first', n);
  this.err(q(n.name) + ' must be called with ( ), like .' + n.name + '()', n);
};

CP.cCall = function (n, C) {
  var f = n.f;
  if (f.k === 'mem') return this.cMethod(f, n.args, C, n);
  if (f.k === 'id') {
    var b = C.sc.look(f.name);
    if (b && !this.prog.funcs[f.name]) this.err(q(f.name) + ' is a variable, not a function', f);
    if (this.prog.funcs[f.name]) return this.cUserCall(this.prog.funcs[f.name], n.args, C, n);
    var r = this.builtin(f.name, n.args, C, n);
    if (r) return r;
    this.err(q(f.name) + ' was not declared.' + this.suggest(f.name, C), f);
  }
  this.err('this cannot be called like a function', n);
};
CP.argFns = function (fo, args, C, n) {
  var self = this;
  if (args.length > fo.params.length || args.length < fo.params.filter(function (p) { return !p.def; }).length)
    this.err(q(fo.name) + ' takes ' + fo.params.length + ' value' + (fo.params.length === 1 ? '' : 's') + ' in its brackets, not ' + args.length, n);
  return fo.params.map(function (p, i) {
    var a = args[i];
    if (!a) return p.def;
    if (p.t.k === 'array') {
      var E = self.cx(a, C);
      if (E.t.k !== 'array' || !sameT(E.t.e, p.t.e)) self.err(q(fo.name) + ' wants an array of ' + tname(p.t.e) + ' here', a);
      return E.ev;
    }
    if (p.ref) {
      if (a.k !== 'list') {
        var E2 = self.cx(a, C);
        if (E2.loc && sameT(E2.t, p.t) && (!E2.cn || p.cn)) return E2.loc;
        if (!p.cn) {
          if (!E2.loc) self.err(q(fo.name) + ' takes ' + q(p.n) + ' with &, so it needs a variable here, not a value', a);
          if (E2.cn) self.err('this is const, but ' + q(fo.name) + ' could change it through &', a);
          self.err(q(fo.name) + ' takes ' + q(p.n) + ' as ' + tname(p.t) + '&, so it needs a ' + tname(p.t) + ' variable here, not ' + tname(E2.t), a);
        }
        var sf = self.store(E2, p.t, a);
        return function (F) { return [[sf(F)], 0]; };
      }
      if (!p.cn) self.err(q(fo.name) + ' takes ' + q(p.n) + ' with &, so it needs a variable here', a);
      var lf = self.cList(a, p.t, C);
      return function (F) { return [[lf(F)], 0]; };
    }
    return self.cTo(a, p.t, C);
  });
};
CP.cUserCall = function (fo, args, C, n) {
  var fs = this.argFns(fo, args, C, n), k = fs.length;
  return {t: fo.ret, ev: function (F) {
    var vals = new Array(k);
    for (var i = 0; i < k; i++) vals[i] = fs[i](F);
    return callUser(fo, vals);
  }};
};
function callUser(fo, vals) {
  if (!fo.body) fail(q(fo.name) + ' is declared but its body { } is never written');
  if (++R.depth > MAXDEPTH) fail('too many calls inside each other (stack overflow). Does the recursion ever stop?');
  var NF = {s: new Array(fo.ns), vars: null, fn: fo, line: fo.line, rv: undefined};
  for (var i = 0; i < vals.length; i++) NF.s[fo.params[i].k] = vals[i];
  var tr = R.tr, save = R.line;
  if (tr) { NF.vars = fo.params.slice(); tr.enter(NF); }
  var st = fo.body(NF);
  if (st !== 3 && fo.ret.k !== 'void') { R.line = fo.end; fail(q(fo.name) + ' reached its closing } without a return: every way through it must end with return'); }
  if (tr) tr.leave(NF);
  R.depth--;
  R.line = save;
  return NF.rv;
}
function callVals(fo, vals) {
  var a = new Array(vals.length);
  for (var i = 0; i < vals.length; i++) a[i] = fo.params[i].ref ? [[vals[i]], 0] : vals[i];
  return callUser(fo, a);
}
CP.lessFn = function (an, et, C) {
  var self = this;
  if (an.k === 'id' && this.prog.funcs[an.name]) {
    var fo = this.prog.funcs[an.name];
    if (fo.params.length !== 2) this.err(q(fo.name) + ' must take two values to compare', an);
    fo.params.forEach(function (p) { if (!sameT(p.t, et)) self.err(q(fo.name) + ' must take two ' + tname(et) + ' values, not ' + tname(p.t), an); });
    if (!isNum(fo.ret)) this.err(q(fo.name) + ' must return bool', an);
    return function (x, y) { return !!callVals(fo, [x, y]); };
  }
  if (an.k === 'ctor') {
    var t = this.rt(an.tn);
    if (t.k === 'cmpobj') {
      var c = this.cmp(et, an);
      return t.gt ? function (x, y) { return c(x, y) > 0; } : function (x, y) { return c(x, y) < 0; };
    }
  }
  this.err('the compare part must be the name of your function (without brackets), or greater<' + tname(et) + '>()', an);
};
CP.rangeOf = function (n0, n1, C, what) {
  if (n0.k === 'list' || n1.k === 'list') return null;
  var A = this.iterLike(this.cx(n0, C)), B = this.iterLike(this.cx(n1, C));
  if (!A || !B) return null;
  if (A.t.rev || B.t.rev) this.err(what + ': use begin() and end() here, not rbegin()', n0);
  var fa = A.ev, fb = B.ev;
  return {e: A.t.e, ck: A.t.ck, t: A.t, ev: function (F) {
    var x = fa(F), y = fb(F);
    if (x.c !== y.c) fail(what + ': the two ends of the range belong to different containers');
    if (x.i > y.i || x.i < 0 || y.i > x.c.length) fail(what + ': the range ' + x.i + '..' + y.i + ' is outside the container (size ' + x.c.length + ')');
    return [x.c, x.i, y.i];
  }};
};
CP.needRange = function (args, C, n, what) {
  if (args.length < 2) this.err(what + ' needs a range, like ' + what + '(a, a + n) or ' + what + '(v.begin(), v.end())', n);
  var r = this.rangeOf(args[0], args[1], C, what);
  if (!r) this.err(what + ' needs a range, like ' + what + '(a, a + n) or ' + what + '(v.begin(), v.end())', n);
  return r;
};
function addSteps(k) { R.steps += k; if (R.steps > R.lim) fail('time limit: your code made too many steps', 'tle'); }
CP.builtin = function (name, args, C, n) {
  var self = this, na = args.length;
  function want(lo, hi) { if (na < lo || na > (hi === undefined ? lo : hi)) self.err(name + ' takes ' + (hi === undefined || hi === lo ? lo : lo + ' to ' + hi) + ' value' + (lo === 1 && hi === undefined ? '' : 's') + ' in its brackets', n); }
  function ex(i) { return self.cx(args[i], C); }
  function dbl(i) { return self.cTo(args[i], TY['double'], C); }
  function seqOnly(r) { if (r.ck !== 'seq') self.err(name + ' cannot change a set or a map', n); }
  var M1 = {sqrt: Math.sqrt, cbrt: Math.cbrt, exp: Math.exp, log: Math.log, log2: Math.log2, log10: Math.log10, sin: Math.sin,
    cos: Math.cos, tan: Math.tan, asin: Math.asin, acos: Math.acos, atan: Math.atan, floor: Math.floor, ceil: Math.ceil,
    trunc: Math.trunc, round: function (v) { return v < 0 ? -Math.round(-v) : Math.round(v); }};
  if (M1[name]) { want(1); var mf = M1[name], d0 = dbl(0); return {t: TY['double'], ev: function (F) { return mf(d0(F)); }}; }
  var M2 = {pow: Math.pow, atan2: Math.atan2, hypot: Math.hypot, fmod: function (a, b) { return a % b; }};
  if (M2[name]) { want(2); var m2 = M2[name], x0 = dbl(0), x1 = dbl(1); return {t: TY['double'], ev: function (F) { return m2(x0(F), x1(F)); }}; }
  var E0, E1, f0, f1, r, t, cmp, less;
  switch (name) {
    case 'min': case 'max':
      if (na === 1 && args[0].k === 'list') {
        var items = args[0].items.map(function (x) { return self.cx(x, C); });
        if (!items.length) this.err(name + '({}) needs values', n);
        var t0 = items[0].t;
        items.forEach(function (e) { if (!sameT(e.t, t0)) self.err(name + '({...}) needs values of one type, but here there are ' + tname(t0) + ' and ' + tname(e.t), n); });
        var c0 = this.cmp(t0, n), fs = items.map(function (e) { return e.ev; }), isMax = name === 'max';
        return {t: t0, ev: function (F) { var best = fs[0](F); for (var i = 1; i < fs.length; i++) { var v = fs[i](F); if (isMax ? c0(best, v) < 0 : c0(v, best) < 0) best = v; } return best; }};
      }
      want(2, 3);
      E0 = ex(0); E1 = ex(1);
      if (!sameT(E0.t, E1.t)) {
        var hint = '';
        if (isNum(E0.t) && isNum(E1.t)) hint = (E0.lit || E1.lit) && (isBig(E0.t) || isBig(E1.t)) ? ' Write the number with LL, like 0LL.' : ' Turn one of them, like (long long) x.';
        this.err(name + '(a, b) needs two values of the same type, but here they are ' + tname(E0.t) + ' and ' + tname(E1.t) + '.' + hint, n);
      }
      t = E0.t; f0 = E0.ev; f1 = E1.ev;
      if (na === 3) { less = this.lessFn(args[2], t, C); cmp = function (x, y) { return less(x, y) ? -1 : 0; }; }
      else cmp = this.cmp(t, n);
      return {t: t, ev: name === 'max' ? function (F) { var x = f0(F), y = f1(F); return cmp(x, y) < 0 ? y : x; } : function (F) { var x = f0(F), y = f1(F); return cmp(y, x) < 0 ? y : x; }};
    case 'swap':
      want(2); E0 = ex(0); E1 = ex(1);
      this.needLv(E0, args[0], 'swap'); this.needLv(E1, args[1], 'swap');
      if (!sameT(E0.t, E1.t)) this.err('swap needs two variables of the same type, not ' + tname(E0.t) + ' and ' + tname(E1.t), n);
      var l0 = E0.loc, l1 = E1.loc;
      return {t: TY['void'], ev: function (F) { var a = l0(F), b = l1(F), x = a[0][a[1]]; a[0][a[1]] = b[0][b[1]]; b[0][b[1]] = x; return 0; }};
    case 'abs': case 'llabs': case 'labs': case 'fabs':
      want(1); E0 = ex(0);
      if (!isNum(E0.t)) this.err(name + ' needs a number', n);
      t = name === 'fabs' ? TY['double'] : promote(E0.t);
      if (isUns(t)) this.err('abs of an unsigned number makes no sense: it is never negative. Is a .size() mixed in? Turn it into int first', n);
      var ca = convFn(E0.t, t); f0 = E0.ev;
      var ab = t.k === 'double' ? Math.abs : t.k === 'll' ? function (v) { return v < 0n ? BigInt.asIntN(64, -v) : v; } : function (v) { return v < 0 ? (-v) | 0 : v; };
      return {t: t, ev: function (F) { var v = f0(F); return ab(ca ? ca(v) : v); }};
    case 'gcd': case '__gcd': case 'lcm':
      want(2); E0 = ex(0); E1 = ex(1);
      if (!isInt(E0.t) || !isInt(E1.t)) this.err(name + ' needs two whole numbers', n);
      t = common(E0.t, E1.t);
      var g0 = this.store(E0, t, args[0]), g1 = this.store(E1, t, args[1]), bg = isBig(t), lcm = name === 'lcm', wrap = convFn(TY.ll, t);
      return {t: t, ev: function (F) {
        var a = g0(F), b = g1(F);
        if (bg) { var g = gcdB(a, b); if (!lcm) return g; if (g === 0n) return 0n; var l = (a < 0n ? -a : a) / g * (b < 0n ? -b : b); return t.k === 'll' ? BigInt.asIntN(64, l) : BigInt.asUintN(64, l); }
        var gn = gcdN(a, b); if (!lcm) return gn; if (gn === 0) return 0; return wrap(BigInt(Math.abs(a) / gn) * BigInt(Math.abs(b)));
      }};
    case '__builtin_popcount': case '__builtin_popcountll': case '__builtin_ctz': case '__builtin_ctzll': case '__builtin_clz': case '__builtin_clzll':
      want(1);
      var isll = /ll$/.test(name), pf = this.cTo(args[0], isll ? TY.ull : TY.uint, C), kind = name.replace('__builtin_', '').replace(/ll$/, '');
      return {t: TY['int'], ev: function (F) {
        var v = BigInt(pf(F)), bits = isll ? 64 : 32, s = v.toString(2);
        if (kind === 'popcount') return s.split('1').length - 1;
        if (v === 0n) return bits;
        if (kind === 'ctz') return s.length - 1 - s.lastIndexOf('1');
        return bits - s.length;
      }};
    case 'to_string':
      want(1); E0 = ex(0);
      if (!isNum(E0.t)) this.err('to_string needs a number', n);
      f0 = E0.ev; t = E0.t;
      return {t: TY.string, ev: function (F) { var v = f0(F); return toBytes(t.k === 'double' ? v.toFixed(6) : String(v)); }};
    case 'stoi': case 'stol': case 'stoll': case 'stod':
      want(1, 2);
      var sf = this.cTo(args[0], TY.string, C);
      t = name === 'stoi' ? TY['int'] : name === 'stod' ? TY['double'] : TY.ll;
      return {t: t, ev: function (F) {
        var s = fromBytes(sf(F)), m = (t.k === 'double' ? /^\s*[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?/ : /^\s*[+-]?\d+/).exec(s);
        if (!m) fail(name + ': "' + s + '" does not start with a number');
        if (t.k === 'double') return parseFloat(m[0]);
        var b = BigInt(m[0].trim());
        if (t.k === 'int') { if (b > 2147483647n || b < -2147483648n) fail('stoi: ' + m[0].trim() + ' does not fit in int'); return Number(b); }
        if (b > 9223372036854775807n || b < -9223372036854775808n) fail(name + ': the number does not fit');
        return b;
      }};
    case 'isdigit': case 'isalpha': case 'isalnum': case 'isupper': case 'islower': case 'isspace': case 'ispunct': case 'isxdigit':
      want(1);
      var cf = this.cTo(args[0], TY['int'], C), w = name.slice(2);
      return {t: TY['int'], ev: function (F) { return ctype(w, cf(F)); }};
    case 'tolower': case 'toupper':
      want(1);
      var tf = this.cTo(args[0], TY['int'], C), up = name === 'toupper';
      return {t: TY['int'], ev: function (F) { var c = tf(F); if (up && c >= 97 && c <= 122) return c - 32; if (!up && c >= 65 && c <= 90) return c + 32; return c; }};
    case 'make_pair':
      want(2); E0 = ex(0); E1 = ex(1);
      var pa = E0.t.k === 'cstr' ? TY.string : E0.t, pb = E1.t.k === 'cstr' ? TY.string : E1.t;
      var s0 = this.store(E0, pa, args[0]), s1 = this.store(E1, pb, args[1]);
      return {t: {k: 'pair', a: pa, b: pb}, ev: function (F) { return [s0(F), s1(F)]; }};
    case 'assert':
      want(1);
      var af = this.boolOf(ex(0), args[0]);
      return {t: TY['void'], ev: function (F) { if (!af(F)) fail('assert failed: the condition in assert( ) is false here'); return 0; }};
    case 'exit':
      this.err('exit is not used here: use return', n);
      break;
    case 'setprecision': case 'setw':
      want(1); var pn = this.cTo(args[0], TY['int'], C), key = name === 'setw' ? 'w' : 'prec';
      return {t: TY.manip, ev: function (F) { return {m: key, n: pn(F)}; }};
    case 'setfill':
      want(1); var fc = this.cTo(args[0], TY['char'], C);
      return {t: TY.manip, ev: function (F) { return {m: 'fill', c: fc(F)}; }};
    case 'sort': case 'stable_sort':
      want(2, 3); r = this.needRange(args, C, n, name); seqOnly(r);
      if (na === 3) { less = this.lessFn(args[2], r.e, C); cmp = function (x, y) { return less(x, y) ? -1 : less(y, x) ? 1 : 0; }; }
      else cmp = this.cmp(r.e, n);
      return {t: TY['void'], ev: function (F) {
        var x = r.ev(F), c = x[0], lo = x[1], hi = x[2], sub = c.slice(lo, hi);
        addSteps(sub.length * Math.ceil(Math.log2(sub.length + 1)));
        sub.sort(cmp);
        for (var i = 0; i < sub.length; i++) c[lo + i] = sub[i];
        return 0;
      }};
    case 'reverse':
      want(2); r = this.needRange(args, C, n, name); seqOnly(r);
      return {t: TY['void'], ev: function (F) { var x = r.ev(F), c = x[0]; addSteps(x[2] - x[1]); for (var i = x[1], j = x[2] - 1; i < j; i++, j--) { var tmp = c[i]; c[i] = c[j]; c[j] = tmp; } return 0; }};
    case 'max_element': case 'min_element':
      want(2, 3); r = this.needRange(args, C, n, name);
      if (na === 3) { less = this.lessFn(args[2], r.e, C); cmp = function (x, y) { return less(x, y) ? -1 : 0; }; }
      else cmp = this.cmp(r.e, n);
      var mx = name === 'max_element';
      return {t: r.t, ev: function (F) {
        var x = r.ev(F), c = x[0], b = x[1];
        if (x[1] === x[2]) return {c: c, i: x[2]};
        addSteps(x[2] - x[1]);
        for (var i = x[1] + 1; i < x[2]; i++) if (mx ? cmp(c[b], c[i]) < 0 : cmp(c[i], c[b]) < 0) b = i;
        return {c: c, i: b};
      }};
    case 'count': case 'find':
      want(3); r = this.needRange(args, C, n, name);
      var vf = this.cTo(args[2], r.e, C), eq = this.cmp(r.e, n), isCount = name === 'count';
      return {t: isCount ? TY.ll : r.t, ev: function (F) {
        var x = r.ev(F), c = x[0], v = vf(F), k = 0;
        addSteps(x[2] - x[1]);
        for (var i = x[1]; i < x[2]; i++) if (eq(c[i], v) === 0) { if (!isCount) return {c: c, i: i}; k++; }
        return isCount ? BigInt(k) : {c: c, i: x[2]};
      }};
    case 'count_if':
      want(3); r = this.needRange(args, C, n, name);
      if (args[2].k !== 'id' || !this.prog.funcs[args[2].name]) this.err('count_if needs the name of your function as its third value', n);
      var pfo = this.prog.funcs[args[2].name];
      return {t: TY.ll, ev: function (F) { var x = r.ev(F), k = 0; for (var i = x[1]; i < x[2]; i++) if (callVals(pfo, [x[0][i]])) k++; return BigInt(k); }};
    case 'accumulate':
      want(3); r = this.needRange(args, C, n, name);
      E0 = ex(2); t = E0.t.k === 'cstr' ? TY.string : E0.t;
      var initf = this.store(E0, t, args[2]);
      if (isStr(t)) {
        if (!isStr(r.e)) this.err('accumulate: cannot add ' + tname(r.e) + ' to text', n);
        return {t: t, ev: function (F) { var x = r.ev(F), s = initf(F); for (var i = x[1]; i < x[2]; i++) s = s.concat(x[0][i]); return s; }};
      }
      if (!isNum(t) || !isNum(r.e)) this.err('accumulate adds numbers', n);
      var ct = common(t, r.e), add = arith('+', ct.k), cs = convFn(t, ct), ce = convFn(r.e, ct), cbk = convFn(ct, t);
      return {t: t, ev: function (F) {
        var x = r.ev(F), s = initf(F);
        addSteps(x[2] - x[1]);
        for (var i = x[1]; i < x[2]; i++) { var v = x[0][i], z = add(cs ? cs(s) : s, ce ? ce(v) : v); s = cbk ? cbk(z) : z; }
        return s;
      }};
    case 'fill': case 'iota':
      want(3); r = this.needRange(args, C, n, name); seqOnly(r);
      var ff = this.cTo(args[2], r.e, C), cpf = copier(r.e), st = stepFn(r.e, 1, function () { self.err('iota needs numbers', n); });
      var isIota = name === 'iota';
      return {t: TY['void'], ev: function (F) { var x = r.ev(F), v = ff(F); addSteps(x[2] - x[1]); for (var i = x[1]; i < x[2]; i++) { x[0][i] = cpf ? cpf(v) : v; if (isIota) v = st(v); } return 0; }};
    case 'unique':
      want(2); r = this.needRange(args, C, n, name); seqOnly(r);
      var ue = this.cmp(r.e, n);
      return {t: r.t, ev: function (F) {
        var x = r.ev(F), c = x[0], w = x[1];
        if (x[1] === x[2]) return {c: c, i: x[2]};
        for (var i = x[1] + 1; i < x[2]; i++) if (ue(c[w], c[i]) !== 0) c[++w] = c[i];
        return {c: c, i: w + 1};
      }};
    case 'lower_bound': case 'upper_bound': case 'binary_search':
      want(3, 4); r = this.needRange(args, C, n, name);
      var bv = this.cTo(args[2], r.e, C);
      if (na === 4) { less = this.lessFn(args[3], r.e, C); cmp = function (x, y) { return less(x, y) ? -1 : less(y, x) ? 1 : 0; }; }
      else cmp = this.cmp(r.e, n);
      var kindB = name;
      return {t: kindB === 'binary_search' ? TY.bool : r.t, ev: function (F) {
        var x = r.ev(F), v = bv(F);
        if (kindB === 'upper_bound') return {c: x[0], i: ubound(x[0], v, cmp, x[1], x[2])};
        var j = lbound(x[0], v, cmp, x[1], x[2]);
        if (kindB === 'lower_bound') return {c: x[0], i: j};
        return j < x[2] && cmp(x[0][j], v) === 0 ? 1 : 0;
      }};
    case 'next_permutation': case 'prev_permutation':
      want(2); r = this.needRange(args, C, n, name); seqOnly(r);
      var pc = this.cmp(r.e, n), nextP = name === 'next_permutation';
      return {t: TY.bool, ev: function (F) {
        var x = r.ev(F), a = x[0], lo = x[1], hi = x[2];
        var c = nextP ? pc : function (u, v) { return pc(v, u); };
        addSteps(hi - lo);
        if (hi - lo < 2) return 0;
        var i = hi - 2;
        while (i >= lo && c(a[i], a[i + 1]) >= 0) i--;
        if (i < lo) { for (var p = lo, q2 = hi - 1; p < q2; p++, q2--) { var t1 = a[p]; a[p] = a[q2]; a[q2] = t1; } return 0; }
        var j = hi - 1;
        while (c(a[i], a[j]) >= 0) j--;
        var t2 = a[i]; a[i] = a[j]; a[j] = t2;
        for (var p2 = i + 1, q3 = hi - 1; p2 < q3; p2++, q3--) { var t3 = a[p2]; a[p2] = a[q3]; a[q3] = t3; }
        return 1;
      }};
    case 'rotate':
      want(3);
      var ra = this.rangeOf(args[0], args[1], C, name), rb = this.rangeOf(args[1], args[2], C, name);
      if (!ra || !rb) this.err('rotate(first, middle, last) needs three positions in one container', n);
      return {t: TY['void'], ev: function (F) { var x = ra.ev(F), y = rb.ev(F), c = x[0]; var part = c.slice(x[1], y[2]), k = x[2] - x[1]; for (var i = 0; i < part.length; i++) c[x[1] + i] = part[(i + k) % part.length]; return 0; }};
    case 'is_sorted':
      want(2); r = this.needRange(args, C, n, name);
      var ic = this.cmp(r.e, n);
      return {t: TY.bool, ev: function (F) { var x = r.ev(F); for (var i = x[1] + 1; i < x[2]; i++) if (ic(x[0][i], x[0][i - 1]) < 0) return 0; return 1; }};
    case 'memset':
      want(3); E0 = ex(0);
      if (E0.t.k !== 'array') this.err('memset works on arrays only; for a vector use fill or assign', n);
      var leaf = E0.t; while (leaf.k === 'array') leaf = leaf.e;
      if (!isNum(leaf)) this.err('memset works only on arrays of numbers', n);
      var mv = this.cTo(args[1], TY['int'], C), ms = this.cTo(args[2], TY.ull, C), esz = sizeOfT(leaf), ma = E0.ev, lk = leaf.k;
      return {t: TY['void'], ev: function (F) {
        var b = mv(F) & 255, k = Number(ms(F)) / esz, hex = '';
        for (var i = 0; i < esz; i++) hex += (b < 16 ? '0' : '') + b.toString(16);
        var big = BigInt('0x' + hex), v;
        if (lk === 'll') v = BigInt.asIntN(64, big); else if (lk === 'ull') v = big;
        else if (lk === 'double') v = b === 0 ? 0 : NaN;
        else if (lk === 'int') v = Number(BigInt.asIntN(32, big)); else if (lk === 'uint') v = Number(big);
        else if (lk === 'bool') v = b ? 1 : 0; else v = Number(BigInt.asIntN(esz * 8, big));
        var left = k;
        (function walk(a) { for (var j = 0; j < a.length && left > 0; j++) { if (Array.isArray(a[j])) walk(a[j]); else { a[j] = v; left--; } } })(ma(F));
        return 0;
      }};
    case 'prev': case 'next':
      want(1, 2); E0 = ex(0);
      if (E0.t.k !== 'iter') this.err(name + ' needs an iterator', n);
      var stp = na === 2 ? this.cTo(args[1], TY['int'], C) : null, sgn = (name === 'prev' ? -1 : 1) * (E0.t.rev ? -1 : 1);
      f0 = E0.ev;
      return {t: E0.t, ev: function (F) { var it = f0(F); return {c: it.c, i: it.i + sgn * (stp ? stp(F) : 1)}; }};
    case 'distance':
      want(2); var dr = this.needRange(args, C, n, name);
      return {t: TY.ll, ev: function (F) { var x = dr.ev(F); return BigInt(x[2] - x[1]); }};
    case 'begin': case 'end':
      want(1); E0 = ex(0);
      if (E0.t.k === 'array') { f0 = E0.ev; var isB = name === 'begin'; return {t: {k: 'iter', e: E0.t.e, ck: 'seq'}, ev: function (F) { var a = f0(F); return {c: a, i: isB ? 0 : a.length}; }}; }
      return this.cMethod({a: args[0], name: name, line: n.line, col: n.col}, [], C, n);
  }
  return null;
};

CP.cMethod = function (m, args, C, n) {
  var A = this.cx(m.a, C);
  if (m.arrow) {
    if (A.t.k !== 'iter') this.err('-> works only on iterators here: use . instead', m);
    A = this.deref(A, m);
  }
  var self = this, t = A.t, name = m.name, na = args.length, o = A.ev;
  function want(lo, hi) { if (na < lo || na > (hi === undefined ? lo : hi)) self.err('.' + name + '() takes ' + (hi === undefined ? lo : lo + ' to ' + hi) + ' value' + (lo === 1 && hi === undefined ? '' : 's') + ' in its brackets', n); }
  function mut() { if (A.cn) self.err('this is const, so .' + name + '() cannot change it', n); }
  function it(ck, et, rev) { return {k: 'iter', e: et, ck: ck, rev: !!rev}; }
  var V = TY['void'];
  if (t.k === 'vector' || t.k === 'deque' || t.k === 'string') {
    var et = t.k === 'string' ? TY['char'] : t.e, what = t.k === 'string' ? 'string' : t.k, isS = t.k === 'string', IT = it('seq', et);
    switch (name) {
      case 'size': case 'length': want(0); return {t: TY.ull, ev: function (F) { return BigInt(o(F).length); }};
      case 'empty': want(0); return {t: TY.bool, ev: function (F) { return o(F).length ? 0 : 1; }};
      case 'push_back': case 'emplace_back': case 'push_front': case 'emplace_front':
        if (t.k !== 'deque' && /front/.test(name)) this.err('a ' + what + ' has no ' + name + ': use a deque, or insert at begin()', n);
        mut();
        var xf;
        if (name.indexOf('emplace') === 0 && na !== 1) xf = this.ctorArgs(et, args, C, n);
        else { want(1); xf = this.cTo(args[0], et, C); }
        if (/front/.test(name)) return {t: V, ev: function (F) { o(F).unshift(xf(F)); return 0; }};
        return {t: V, ev: function (F) { var c = o(F), v = xf(F); c.push(v); if (c.length > MAXCELLS) cells(c.length); return 0; }};
      case 'pop_back': case 'pop_front':
        want(0); mut();
        if (t.k !== 'deque' && name === 'pop_front') this.err('a ' + what + ' has no pop_front: use a deque', n);
        var pb = name === 'pop_back';
        return {t: V, ev: function (F) { var c = o(F); if (!c.length) fail(name + '() on an empty ' + what); if (pb) c.pop(); else c.shift(); return 0; }};
      case 'back': case 'front':
        want(0);
        var bk = name === 'back', prim = isPrim(et);
        var bl = function (F) { var c = o(F); if (!c.length) fail(name + '() of an empty ' + what); return [c, bk ? c.length - 1 : 0]; };
        return {t: et, lv: true, cn: A.cn, loc: bl, ev: function (F) { var l = bl(F), v = l[0][l[1]]; if (v === undefined && prim) uninit('this element'); return v; }};
      case 'clear': want(0); mut(); return {t: V, ev: function (F) { o(F).length = 0; return 0; }};
      case 'begin': case 'cbegin': want(0); return {t: IT, ev: function (F) { return {c: o(F), i: 0}; }};
      case 'end': case 'cend': want(0); return {t: IT, ev: function (F) { var c = o(F); return {c: c, i: c.length}; }};
      case 'rbegin': want(0); return {t: it('seq', et, true), ev: function (F) { var c = o(F); return {c: c, i: c.length - 1}; }};
      case 'rend': want(0); return {t: it('seq', et, true), ev: function (F) { return {c: o(F), i: -1}; }};
      case 'at':
        want(1);
        var ai = this.cx(args[0], C);
        if (!isInt(ai.t)) this.err('at() needs a whole number', n);
        var af = ai.ev, ap = isPrim(et);
        var al = function (F) { var c = o(F), i = idxNum(af(F)); if (!(i >= 0 && i < c.length)) fail('at(' + i + ') is outside the ' + what + ' (size ' + c.length + ')'); return [c, i]; };
        return {t: et, lv: true, cn: A.cn, loc: al, ev: function (F) { var l = al(F), v = l[0][l[1]]; if (v === undefined && ap) uninit('this element'); return v; }};
      case 'resize':
        want(1, 2); mut();
        var rn = this.cTo(args[0], TY.ll, C), rv = na === 2 ? this.cTo(args[1], et, C) : defFn(et, true), rc = copier(et);
        return {t: V, ev: function (F) { var c = o(F), k = cells(Number(rn(F))), v = rv(F); if (c.length > k) c.length = k; while (c.length < k) c.push(rc ? rc(v) : v); return 0; }};
      case 'assign':
        want(2); mut();
        var an = this.cTo(args[0], TY.ll, C), avv = this.cTo(args[1], et, C), acp = copier(et);
        return {t: V, ev: function (F) { var c = o(F), k = cells(Number(an(F))), v = avv(F); c.length = 0; for (var i = 0; i < k; i++) c.push(acp ? acp(v) : v); return 0; }};
      case 'swap':
        want(1); mut();
        var other = this.cx(args[0], C);
        this.needLv(other, args[0], 'swap');
        if (!sameT(other.t, t)) this.err('swap needs the same type', n);
        var ol = other.loc, ml = A.loc;
        if (!ml) this.err('swap needs a variable', n);
        return {t: V, ev: function (F) { var a = ml(F), b = ol(F), x = a[0][a[1]]; a[0][a[1]] = b[0][b[1]]; b[0][b[1]] = x; return 0; }};
      case 'insert':
        mut();
        if (isS && na >= 2 && args[0].k !== 'list') {
          var p0 = this.cx(args[0], C);
          if (isInt(p0.t)) {
            var pf = p0.ev, ins = na === 2 ? this.strPart(this.cx(args[1], C), args[1]) : null;
            if (na === 3) { var cntf = this.cTo(args[1], TY.ll, C), chf = this.cTo(args[2], TY['char'], C); ins = function (F) { var k = Number(cntf(F)), ch = chf(F), a = []; for (var i = 0; i < k; i++) a.push(ch); return a; }; }
            return {t: t, ev: function (F) { var c = o(F), p = idxNum(pf(F)); if (p < 0 || p > c.length) fail('insert at ' + p + ' is outside the string (size ' + c.length + ')'); var add = ins(F); Array.prototype.splice.apply(c, [p, 0].concat(add)); return c; }};
          }
        }
        want(2, 3);
        var pos = this.cx(args[0], C);
        if (pos.t.k !== 'iter') this.err('insert needs a position like v.begin() + p', n);
        var posf = pos.ev;
        if (na === 3) {
          var rg = this.rangeOf(args[1], args[2], C, 'insert');
          if (rg) return {t: V, ev: function (F) { var c = o(F), p = posf(F), x = rg.ev(F), add = x[0].slice(x[1], x[2]); Array.prototype.splice.apply(c, [p.i, 0].concat(add)); return 0; }};
          var ic = this.cTo(args[1], TY.ll, C), iv = this.cTo(args[2], et, C), icp = copier(et);
          return {t: V, ev: function (F) { var c = o(F), p = posf(F), k = Number(ic(F)), v = iv(F), add = []; for (var i = 0; i < k; i++) add.push(icp ? icp(v) : v); Array.prototype.splice.apply(c, [p.i, 0].concat(add)); return 0; }};
        }
        var xv = this.cTo(args[1], et, C);
        return {t: IT, ev: function (F) { var c = o(F), p = posf(F); if (p.c !== c || p.i < 0 || p.i > c.length) fail('insert: the position is not inside this ' + what); c.splice(p.i, 0, xv(F)); return {c: c, i: p.i}; }};
      case 'erase':
        mut(); want(1, 2);
        var e0 = this.cx(args[0], C);
        if (isS && isInt(e0.t)) {
          var ep = e0.ev, el = na === 2 ? this.cTo(args[1], TY.ll, C) : null;
          return {t: t, ev: function (F) { var c = o(F), p = idxNum(ep(F)), len = el ? Number(el(F)) : Infinity; if (p < 0 || p > c.length) fail('erase at ' + p + ' is outside the string (size ' + c.length + ')'); c.splice(p, Math.min(len, c.length - p)); return c; }};
        }
        if (e0.t.k !== 'iter') this.err('erase needs a position like v.begin() + p', n);
        var e0f = e0.ev;
        if (na === 2) {
          var e1f = this.cx(args[1], C).ev;
          return {t: IT, ev: function (F) { var c = o(F), a = e0f(F), b = e1f(F); if (a.c !== c || b.c !== c || a.i < 0 || b.i > c.length || a.i > b.i) fail('erase: the range is not inside this ' + what); c.splice(a.i, b.i - a.i); return {c: c, i: a.i}; }};
        }
        return {t: IT, ev: function (F) { var c = o(F), a = e0f(F); if (a.c !== c || a.i < 0 || a.i >= c.length) fail('erase: the position is not inside this ' + what); c.splice(a.i, 1); return {c: c, i: a.i}; }};
    }
    if (isS) {
      switch (name) {
        case 'substr':
          want(1, 2);
          var sp = this.cTo(args[0], TY.ll, C), sl = na === 2 ? this.cTo(args[1], TY.ull, C) : null;
          return {t: TY.string, ev: function (F) { var c = o(F), p = Number(sp(F)); if (p < 0 || p > c.length) fail('substr(' + p + ', ...) starts outside the string (size ' + c.length + ')'); var len = sl ? sl(F) : BigInt(c.length); var e = len > BigInt(c.length - p) ? c.length : p + Number(len); return c.slice(p, e); }};
        case 'find': case 'rfind':
          want(1, 2);
          var fx = this.cx(args[0], C), fpart = this.strPart(fx, args[0]), fpos = na === 2 ? this.cTo(args[1], TY.ll, C) : null, rf = name === 'rfind';
          return {t: TY.ull, ev: function (F) {
            var c = bstr(o(F)), s = bstr(fpart(F)), r2;
            if (rf) r2 = c.lastIndexOf(s, fpos ? Number(fpos(F)) : Infinity);
            else { var st = fpos ? Number(fpos(F)) : 0; r2 = st > c.length ? -1 : c.indexOf(s, st); }
            return r2 < 0 ? 18446744073709551615n : BigInt(r2);
          }};
        case 'append':
          want(1); mut();
          var ap2 = this.strPart(this.cx(args[0], C), args[0]);
          return {t: t, ev: function (F) { var c = o(F), add = ap2(F); if (add === c) add = add.slice(); for (var i = 0; i < add.length; i++) c.push(add[i]); return c; }};
        case 'replace':
          want(3); mut();
          var rp = this.cTo(args[0], TY.ll, C), rl = this.cTo(args[1], TY.ll, C), rs = this.strPart(this.cx(args[2], C), args[2]);
          return {t: t, ev: function (F) { var c = o(F), p = Number(rp(F)), l = Number(rl(F)); if (p < 0 || p > c.length) fail('replace starts outside the string'); Array.prototype.splice.apply(c, [p, Math.min(l, c.length - p)].concat(rs(F))); return c; }};
        case 'compare':
          want(1);
          var cpf = this.strPart(this.cx(args[0], C), args[0]);
          return {t: TY['int'], ev: function (F) { return cmpBytes(o(F), cpf(F)); }};
        case 'c_str': case 'data': want(0); return {t: TY.cstr, ev: function (F) { return o(F); }};
      }
    }
    this.err(tname(t) + ' has no .' + name + '()', n);
  }
  if (t.k === 'set') {
    var se = t.e, sc = this.cmp(se, n), multi = t.multi, SIT = it('set', se);
    function key(i) { return self.cTo(args[i], se, C); }
    switch (name) {
      case 'size': want(0); return {t: TY.ull, ev: function (F) { return BigInt(o(F).length); }};
      case 'empty': want(0); return {t: TY.bool, ev: function (F) { return o(F).length ? 0 : 1; }};
      case 'clear': want(0); mut(); return {t: V, ev: function (F) { o(F).length = 0; return 0; }};
      case 'insert': case 'emplace':
        mut();
        if (na === 2) {
          var srg = this.rangeOf(args[0], args[1], C, 'insert');
          if (srg) return {t: V, ev: function (F) { var s = o(F), x = srg.ev(F); for (var i = x[1]; i < x[2]; i++) { var v = x[0][i], j = multi ? ubound(s, v, sc) : lbound(s, v, sc); if (multi || j === s.length || sc(s[j], v) !== 0) s.splice(j, 0, v); } return 0; }};
        }
        want(1);
        var kf = key(0);
        return {t: {k: 'pair', a: SIT, b: TY.bool}, ev: function (F) {
          var s = o(F), v = kf(F), j;
          addSteps(Math.ceil(Math.log2(s.length + 2)));
          if (multi) { j = ubound(s, v, sc); s.splice(j, 0, v); return [{c: s, i: j}, 1]; }
          j = lbound(s, v, sc);
          if (j < s.length && sc(s[j], v) === 0) return [{c: s, i: j}, 0];
          s.splice(j, 0, v);
          return [{c: s, i: j}, 1];
        }};
      case 'count': case 'find': case 'lower_bound': case 'upper_bound':
        want(1);
        var kf2 = key(0), w = name;
        return {t: w === 'count' ? TY.ull : SIT, ev: function (F) {
          var s = o(F), v = kf2(F);
          if (w === 'upper_bound') return {c: s, i: ubound(s, v, sc)};
          var j = lbound(s, v, sc);
          if (w === 'lower_bound') return {c: s, i: j};
          var found = j < s.length && sc(s[j], v) === 0;
          if (w === 'find') return {c: s, i: found ? j : s.length};
          if (!found) return 0n;
          return BigInt(ubound(s, v, sc) - j);
        }};
      case 'erase':
        mut(); want(1, 2);
        var ea = this.cx(args[0], C);
        if (ea.t.k === 'iter') {
          var eaf = ea.ev;
          if (na === 2) { var ebf = this.cx(args[1], C).ev; return {t: SIT, ev: function (F) { var s = o(F), a = eaf(F), b = ebf(F); s.splice(a.i, b.i - a.i); return {c: s, i: a.i}; }}; }
          return {t: SIT, ev: function (F) { var s = o(F), a = eaf(F); if (a.c !== s || a.i < 0 || a.i >= s.length) fail('erase: this iterator is not inside the set (perhaps end())'); s.splice(a.i, 1); return {c: s, i: a.i}; }};
        }
        var kf3 = this.store(ea, se, args[0]);
        return {t: TY.ull, ev: function (F) { var s = o(F), v = kf3(F), j = lbound(s, v, sc), e = ubound(s, v, sc, j); s.splice(j, e - j); return BigInt(e - j); }};
      case 'begin': want(0); return {t: SIT, ev: function (F) { return {c: o(F), i: 0}; }};
      case 'end': want(0); return {t: SIT, ev: function (F) { var s = o(F); return {c: s, i: s.length}; }};
      case 'rbegin': want(0); return {t: it('set', se, true), ev: function (F) { var s = o(F); return {c: s, i: s.length - 1}; }};
      case 'rend': want(0); return {t: it('set', se, true), ev: function (F) { return {c: o(F), i: -1}; }};
    }
    this.err(tname(t) + ' has no .' + name + '()', n);
  }
  if (t.k === 'map') {
    var kt = t.kt, vt = t.vt, mc = this.cmp(kt, n), PT = {k: 'pair', a: kt, b: vt}, MIT = it('map', PT);
    switch (name) {
      case 'size': want(0); return {t: TY.ull, ev: function (F) { return BigInt(o(F).length); }};
      case 'empty': want(0); return {t: TY.bool, ev: function (F) { return o(F).length ? 0 : 1; }};
      case 'clear': want(0); mut(); return {t: V, ev: function (F) { o(F).length = 0; return 0; }};
      case 'count': case 'find': case 'lower_bound': case 'upper_bound':
        want(1);
        var mk = this.cTo(args[0], kt, C), mw = name;
        return {t: mw === 'count' ? TY.ull : MIT, ev: function (F) {
          var m = o(F), k = mk(F), j = lbKey(m, k, mc), found = j < m.length && mc(m[j][0], k) === 0;
          if (mw === 'count') return found ? 1n : 0n;
          if (mw === 'find') return {c: m, i: found ? j : m.length};
          if (mw === 'lower_bound') return {c: m, i: j};
          return {c: m, i: found ? j + 1 : j};
        }};
      case 'at':
        want(1);
        var atk = this.cTo(args[0], kt, C), atp = isPrim(vt);
        var atl = function (F) { var m = o(F), k = atk(F), j = lbKey(m, k, mc); if (!(j < m.length && mc(m[j][0], k) === 0)) fail('at(): this key is not in the map'); return [m[j], 1]; };
        return {t: vt, lv: true, cn: A.cn, loc: atl, ev: function (F) { var l = atl(F), v = l[0][1]; if (v === undefined && atp) uninit('this value'); return v; }};
      case 'erase':
        mut(); want(1);
        var me = this.cx(args[0], C);
        if (me.t.k === 'iter') { var mef = me.ev; return {t: MIT, ev: function (F) { var m = o(F), a = mef(F); if (a.c !== m || a.i < 0 || a.i >= m.length) fail('erase: this iterator is not inside the map'); m.splice(a.i, 1); return {c: m, i: a.i}; }}; }
        var mek = this.store(me, kt, args[0]);
        return {t: TY.ull, ev: function (F) { var m = o(F), k = mek(F), j = lbKey(m, k, mc); if (j < m.length && mc(m[j][0], k) === 0) { m.splice(j, 1); return 1n; } return 0n; }};
      case 'insert': case 'emplace':
        mut();
        var pf2 = na === 2 ? this.ctorArgs(PT, args, C, n) : (want(1), this.cTo(args[0], PT, C));
        return {t: {k: 'pair', a: MIT, b: TY.bool}, ev: function (F) { var m = o(F), e = pf2(F), j = lbKey(m, e[0], mc); if (j < m.length && mc(m[j][0], e[0]) === 0) return [{c: m, i: j}, 0]; m.splice(j, 0, e); return [{c: m, i: j}, 1]; }};
      case 'begin': want(0); return {t: MIT, ev: function (F) { return {c: o(F), i: 0}; }};
      case 'end': want(0); return {t: MIT, ev: function (F) { var m = o(F); return {c: m, i: m.length}; }};
      case 'rbegin': want(0); return {t: it('map', PT, true), ev: function (F) { var m = o(F); return {c: m, i: m.length - 1}; }};
      case 'rend': want(0); return {t: it('map', PT, true), ev: function (F) { return {c: o(F), i: -1}; }};
    }
    this.err(tname(t) + ' has no .' + name + '()', n);
  }
  if (t.k === 'stack' || t.k === 'queue' || t.k === 'pq') {
    var qe = t.e, isQ = t.k === 'queue', isPQ = t.k === 'pq', bf = isPQ ? pqOrder(t) : null, kind = isPQ ? 'priority_queue' : t.k;
    if (isPQ) this.cmp(qe, n);
    switch (name) {
      case 'size': want(0); return {t: TY.ull, ev: function (F) { return BigInt(o(F).length); }};
      case 'empty': want(0); return {t: TY.bool, ev: function (F) { return o(F).length ? 0 : 1; }};
      case 'push': case 'emplace':
        mut();
        var pv = name === 'emplace' && na !== 1 ? this.ctorArgs(qe, args, C, n) : (want(1), this.cTo(args[0], qe, C));
        if (isPQ) return {t: V, ev: function (F) { var h = o(F); addSteps(Math.ceil(Math.log2(h.length + 2))); heapPush(h, pv(F), bf); return 0; }};
        return {t: V, ev: function (F) { var c = o(F); c.push(pv(F)); if (c.length > MAXCELLS) cells(c.length); return 0; }};
      case 'pop':
        want(0); mut();
        return {t: V, ev: function (F) {
          var c = o(F);
          if (!c.length) fail('pop() on an empty ' + kind + ': check empty() first');
          if (isPQ) { addSteps(Math.ceil(Math.log2(c.length + 1))); heapPop(c, bf); } else if (isQ) c.shift(); else c.pop();
          return 0;
        }};
      case 'top': case 'front': case 'back':
        want(0);
        if (name === 'top' && isQ) this.err('a queue has front() and back(), not top()', n);
        if (name !== 'top' && !isQ) this.err('a ' + kind + ' has top(), not ' + name + '()', n);
        var atEnd = name === 'back' || (name === 'top' && !isPQ), qp = isPrim(qe);
        var tl = function (F) { var c = o(F); if (!c.length) fail(name + '() of an empty ' + kind + ': check empty() first'); return [c, atEnd ? c.length - 1 : 0]; };
        return {t: qe, lv: true, cn: isPQ || A.cn, loc: tl, ev: function (F) { var l = tl(F), v = l[0][l[1]]; if (v === undefined && qp) uninit('this element'); return v; }};
    }
    this.err('a ' + kind + ' has no .' + name + '()', n);
  }
  if (t.k === 'pair' || t.k === 'struct') this.err(q(name) + ' is a part, not a function: write it without ( )', n);
  this.err(tname(t) + ' has no .' + name + '()', n);
};

function W(line, run) { return function (F) { tick(F, line); return run(F); }; }
CP.declType = function (t0, d) {
  var t = t0;
  for (var i = d.dims.length - 1; i >= 0; i--) t = {k: 'array', e: t, n: -1};
  return t;
};
CP.arrInit = function (t, d, C, zero) {
  var self = this, dims = d.dims.map(function (e) {
    if (!e) return null;
    var E = self.cx(e, C);
    if (!isInt(E.t)) self.err('the size of an array must be a whole number', e);
    var f = E.ev;
    return function (F) { return idxNum(f(F)); };
  });
  var leaf = t; for (var i = 0; i < dims.length; i++) leaf = leaf.e;
  var de = defFn(leaf, zero);
  var listF = null;
  if (d.init) {
    if (d.init.k === '()') this.err('an array is filled with { }, not ( )', d);
    var ie = d.init.e;
    if (ie.k === 'str' && leaf.k === 'char' && dims.length === 1) {
      var bytes = ie.bytes;
      listF = function (F, sz) { var a = bytes.concat([0]), size = sz[0]; if (size >= 0) { if (a.length > size) fail('the text does not fit in the array'); while (a.length < size) a.push(0); } return a; };
    } else {
      if (ie.k !== 'list') this.err('an array is filled with a { } list', ie);
      listF = this.cList(ie, t, C);
    }
  }
  for (var j = 1; j < dims.length; j++) if (!dims[j]) this.err('only the first size of an array may be left out', d);
  if (!dims[0] && !listF) this.err('the size of the array ' + q(d.name) + ' is missing', d);
  function alloc(F, sz, lvl) {
    var n = sz[lvl], a = new Array(n);
    if (lvl === sz.length - 1) { for (var i = 0; i < n; i++) a[i] = de(); }
    else for (var k = 0; k < n; k++) a[k] = alloc(F, sz, lvl + 1);
    return a;
  }
  return function (F) {
    var sz = new Array(dims.length), tot = 1;
    for (var i = 0; i < dims.length; i++) { sz[i] = dims[i] ? dims[i](F) : -1; if (sz[i] >= 0) tot *= sz[i]; }
    for (i = 0; i < sz.length; i++) if (dims[i] && !(sz[i] >= 0)) fail('the size of the array ' + q(d.name) + ' cannot be ' + sz[i]);
    cells(tot);
    if (listF) return listF(F, sz, 0);
    return alloc(F, sz, 0);
  };
};
CP.varInit = function (b, d, C, zero) {
  var t = b.t;
  if (d.dims.length) return this.arrInit(t, d, C, zero);
  var init = d.init;
  if (t.k === 'auto') {
    if (!init || init.k === '()') this.err('auto needs = and a value to copy its type from', d);
    if (init.e.k === 'list') this.err('auto cannot take its type from a { } list: write the type', d);
    var E = this.cx(init.e, C), et = E.t;
    if (et.k === 'cstr') et = TY.string;
    if (et.k === 'array' || et.k === 'void' || et.k === 'func' || et.k === 'ostream' || et.k === 'manip') this.err('auto cannot copy the type of this', d);
    b.t = et;
    return this.store(E, et, init.e);
  }
  if (!init) return defFn(t, zero);
  if (init.k === '=') return this.cTo(init.e, t, C);
  if (init.k === '{}') return this.cList(init.e, t, C);
  return this.ctorArgs(t, init.args, C, d);
};
CP.cDecl = function (n, C, global) {
  var self = this, t0 = this.rt(n.tn), parts = [];
  if (t0.k === 'void') this.err('a variable cannot be void', n);
  if (n.tn.st && !global) this.err('static variables inside a function are not supported here: use a global variable, above the function', n);
  n.vars.forEach(function (d) {
    if (C.sc.v[d.name]) self.err(q(d.name) + ' is already declared ' + (global ? 'above' : 'in this block'), d);
    if (C.params && C.params[d.name] && C.sc === C.body) self.err(q(d.name) + ' is already a value in the brackets of the function', d);
    if (self.prog.funcs[d.name] && global) self.err(q(d.name) + ' is already the name of a function', d);
    var t = self.declType(t0, d), b = {n: d.name, t: t, ref: d.ref, cn: !!n.tn.cn, g: !!global, k: global ? self.prog.ng++ : C.fn.ns++}, init;
    if (d.ref) {
      if (global) self.err('a global & is not supported here', d);
      if (!d.init || d.init.k !== '=' || d.init.e.k === 'list') self.err('a reference & needs = and a variable, like int &x = a[i];', d);
      var E = self.cx(d.init.e, C);
      if (t.k === 'auto') b.t = t = E.t;
      if (!E.loc) {
        if (!b.cn) self.err('& must point at a variable or an element', d);
        var sf = self.store(E, t, d.init.e);
        init = function (F) { return [[sf(F)], 0]; };
      } else {
        if (!sameT(E.t, t)) self.err('a ' + tname(t) + '& cannot point at ' + tname(E.t), d);
        if (E.cn && !b.cn) self.err('this is const, so write const in front of the &', d);
        init = E.loc;
      }
    } else init = self.varInit(b, d, C, !!global);
    if (b.cn && !d.init && !global) self.err(q(d.name) + ' is const, so it needs a value now', d);
    C.sc.v[d.name] = b;
    parts.push([b, init]);
  });
  if (global) return parts;
  var k = parts.length;
  return W(n.line, function (F) {
    for (var i = 0; i < k; i++) { var p = parts[i]; F.s[p[0].k] = p[1](F); if (F.vars) F.vars.push(p[0]); }
    return 0;
  });
};
CP.child = function (C) { return {sc: new Scope(C.sc), fn: C.fn, params: C.params, body: C.body, loop: C.loop, sw: C.sw}; };
CP.cBlock = function (stmts, C, keep) {
  var self = this, list = stmts.map(function (s) { return self.cs(s, C); }).filter(function (f) { return f; }), n = list.length;
  if (keep) return function (F) {
    for (var i = 0; i < n; i++) { var st = list[i](F); if (st) return st; }
    return 0;
  };
  return function (F) {
    var m = F.vars ? F.vars.length : 0;
    for (var i = 0; i < n; i++) { var st = list[i](F); if (st) { if (F.vars) F.vars.length = m; return st; } }
    if (F.vars) F.vars.length = m;
    return 0;
  };
};
CP.scoped = function (s, C) {
  var D = this.child(C), f = this.cs(s, D) || function () { return 0; };
  return function (F) { var m = F.vars ? F.vars.length : 0, st = f(F); if (F.vars) F.vars.length = m; return st; };
};
CP.cs = function (n, C) {
  var self = this, c, body, D, L = n.line;
  switch (n.k) {
    case 'empty': return null;
    case 'block': return this.cBlock(n.body, this.child(C));
    case 'decl': return this.cDecl(n, C, false);
    case 'expr': var e = this.cx(n.e, C).ev; return W(L, function (F) { e(F); return 0; });
    case 'if':
      c = this.boolOf(this.cx(n.c, C), n.c);
      var a = this.scoped(n.a, C), b = n.b ? this.scoped(n.b, C) : null;
      return W(L, b ? function (F) { return c(F) ? a(F) : b(F); } : function (F) { return c(F) ? a(F) : 0; });
    case 'while':
      c = this.boolOf(this.cx(n.c, C), n.c);
      D = this.child(C); D.loop = true;
      body = this.scoped(n.body, D);
      return W(L, function (F) {
        for (;;) {
          if (!c(F)) return 0;
          var st = body(F);
          if (st === 1) return 0;
          if (st === 3) return 3;
          tick(F, L);
        }
      });
    case 'do':
      D = this.child(C); D.loop = true;
      body = this.scoped(n.body, D);
      c = this.boolOf(this.cx(n.c, C), n.c);
      var cl = n.cl;
      return function (F) {
        for (;;) {
          var st = body(F);
          if (st === 1) return 0;
          if (st === 3) return 3;
          tick(F, cl);
          if (!c(F)) return 0;
        }
      };
    case 'for':
      D = this.child(C); D.loop = true;
      var init = n.init ? (n.init.k === 'decl' ? this.cDecl(n.init, D, false) : (function () { var ie = self.cx(n.init.e, D).ev; return function (F) { ie(F); return 0; }; })()) : null;
      var initRun = init && n.init.k === 'decl' ? function (F) { var save = R.tr; R.tr = null; var r = init(F); R.tr = save; R.steps--; return r; } : init;
      c = n.c ? this.boolOf(this.cx(n.c, D), n.c) : null;
      var inc = n.inc ? this.cx(n.inc, D).ev : null;
      body = this.scoped(n.body, D);
      return W(L, function (F) {
        var m = F.vars ? F.vars.length : 0;
        if (initRun) initRun(F);
        for (;;) {
          if (c && !c(F)) break;
          var st = body(F);
          if (st === 1) break;
          if (st === 3) { if (F.vars) F.vars.length = m; return 3; }
          if (inc) inc(F);
          tick(F, L);
        }
        if (F.vars) F.vars.length = m;
        return 0;
      });
    case 'rfor':
      return this.cRangeFor(n, C);
    case 'switch':
      var E = this.cx(n.e, C);
      if (!isInt(E.t)) this.err('switch works on whole numbers and chars', n.e);
      D = this.child(C); D.sw = true;
      var ef = E.ev, items = n.items.map(function (s) { return self.cs(s, D) || function () { return 0; }; });
      var labels = n.labels.map(function (lb) {
        var LE = self.cx(lb.e, D);
        if (!isInt(LE.t)) self.err('a case needs a whole number or a char', lb.e);
        return {f: self.store(LE, common(LE.t, E.t), lb.e), pos: lb.pos};
      });
      var def = n.def;
      return W(L, function (F) {
        var v = ef(F), start = -1, m = F.vars ? F.vars.length : 0;
        for (var i = 0; i < labels.length; i++) { var lv = labels[i].f(F); if (lv == v) { start = labels[i].pos; break; } }
        if (start < 0) start = def;
        if (start < 0) return 0;
        for (var j = start; j < items.length; j++) {
          var st = items[j](F);
          if (st === 1) break;
          if (st) { if (F.vars) F.vars.length = m; return st; }
        }
        if (F.vars) F.vars.length = m;
        return 0;
      });
    case 'break':
      if (!C.loop && !C.sw) this.err('break can only be used inside a loop or a switch', n);
      return W(L, function () { return 1; });
    case 'continue':
      if (!C.loop) this.err('continue can only be used inside a loop', n);
      return W(L, function () { return 2; });
    case 'return':
      var rt = C.fn.ret;
      if (!n.e) {
        if (rt.k !== 'void') this.err(q(C.fn.name) + ' must return a ' + tname(rt) + ' here', n);
        return W(L, function () { return 3; });
      }
      if (rt.k === 'void') this.err(q(C.fn.name) + ' is void, so its return has no value', n);
      var rv = this.cTo(n.e, rt, C);
      return W(L, function (F) { F.rv = rv(F); return 3; });
  }
  this.err('this is not supported here', n);
};
CP.cRangeFor = function (n, C) {
  var self = this, E, L = n.line;
  if (n.e.k === 'list') {
    var it0 = n.e.items.map(function (x) { return self.cx(x, C); });
    if (!it0.length) this.err('the { } list is empty', n.e);
    var lt = it0[0].t.k === 'cstr' ? TY.string : it0[0].t, lfs = it0.map(function (x, i) { return self.store(x, lt, n.e.items[i]); });
    E = {t: {k: 'vector', e: lt}, ev: function (F) { return lfs.map(function (f) { return f(F); }); }};
  } else E = this.cx(n.e, C);
  var t = E.t, et, isMap = false;
  switch (t.k) {
    case 'vector': case 'deque': case 'set': case 'array': et = t.e; break;
    case 'string': case 'cstr': et = TY['char']; break;
    case 'map': et = {k: 'pair', a: t.kt, b: t.vt}; isMap = true; break;
    case 'stack': case 'queue': case 'pq': this.err('a ' + t.k + ' cannot be walked with for ( : ): take its elements out one by one', n.e); break;
    default: this.err('for ( : ) needs something to walk through, like a vector, a string, a set or a map — not ' + tname(t), n.e);
  }
  var D = this.child(C); D.loop = true;
  var d = n.d, vt = this.rt(n.tn), ref = d.ref;
  if (vt.k === 'auto') vt = et;
  var b = {n: d.name, t: vt, ref: ref, cn: !!n.tn.cn || (ref && t.k === 'set'), g: false, k: D.fn.ns++};
  if (ref && !sameT(vt, et)) this.err('a ' + tname(vt) + '& cannot point at the ' + tname(et) + ' elements here', d);
  var conv = ref ? null : this.store({t: et, ev: function (v) { return v; }, lv: true}, vt, d);
  D.sc.v[d.name] = b;
  var body = this.scoped(n.body, D), k = b.k, fe = E.ev;
  return W(L, function (F) {
    var c = fe(F), m = F.vars ? F.vars.length : 0;
    for (var i = 0; i < c.length; i++) {
      F.s[k] = ref ? [c, i] : conv(c[i]);
      if (F.vars) { F.vars.length = m; F.vars.push(b); }
      var st = body(F);
      if (st === 1) break;
      if (st === 3) { if (F.vars) F.vars.length = m; return 3; }
      tick(F, L);
    }
    if (F.vars) F.vars.length = m;
    return 0;
  });
};

CP.struct = function (n) {
  var self = this, st = {k: 'struct', name: n.name, fields: [], fm: Object.create(null)};
  this.prog.structs[n.name] = st;
  var gC = this.gC;
  n.fields.forEach(function (fd) {
    var ft = self.rt(fd.tn);
    fd.ds.forEach(function (d) {
      if (st.fm[d.name]) self.err(q(d.name) + ' is already a part of ' + n.name, d);
      if (d.ref) self.err('a part of a struct cannot be a &', d);
      var t = ft;
      for (var i = d.dims.length - 1; i >= 0; i--) {
        var de = d.dims[i];
        if (!de || de.k !== 'num') self.err('an array inside a struct needs a fixed size number, like int a[5];', d);
        t = {k: 'array', e: t, n: Number(de.val)};
      }
      if (t.k === 'auto') self.err('a part of a struct needs a type, not auto', d);
      var f = {name: d.name, t: t, init: null};
      f.def = function (zero) { return defFn(t, zero); };
      if (d.init) { var vf = d.init.k === '=' ? self.cTo(d.init.e, t, gC) : d.init.k === '{}' ? self.cList(d.init.e, t, gC) : self.ctorArgs(t, d.init.args, gC, d); f.init = function (F) { return vf(F); }; }
      st.fields.push(f);
      st.fm[d.name] = f;
    });
  });
  if (n.vars) this.cDeclGlobal({tn: {k: 'named', n: n.name, cn: false, line: n.line, col: n.col}, vars: n.vars, line: n.line});
};
CP.cDeclGlobal = function (n) {
  var parts = this.cDecl(n, this.gC, true), prog = this.prog;
  parts.forEach(function (p) {
    var b = p[0], init = p[1];
    prog.gvars.push(b);
    prog.ginit.push(function (F) { R.G[b.k] = init(F); });
  });
};
CP.func = function (n) {
  var self = this, prog = this.prog, ret = this.rt(n.ret);
  if (ret.k === 'auto') this.err('write the return type instead of auto', n.ret);
  if (prog.gscope.v[n.name]) this.err(q(n.name) + ' is already the name of a variable', n);
  var fo = prog.funcs[n.name];
  var sc = new Scope(prog.gscope), params = Object.create(null), plist = [], ns = 0;
  n.params.forEach(function (p, i) {
    var t = self.rt(p.tn);
    if (t.k === 'auto') self.err('a value in the brackets needs a type, not auto', p);
    if (t.k === 'void') self.err('void cannot be a value in the brackets', p);
    for (var j = p.dims.length - 1; j >= 0; j--) t = {k: 'array', e: t, n: -1};
    var nm = p.name || ('#' + i);
    if (p.name && params[p.name]) self.err(q(p.name) + ' appears twice in the brackets', p);
    var b = {n: nm, t: t, ref: !!p.ref && t.k !== 'array', cn: !!p.tn.cn, g: false, k: ns++, def: null};
    if (p.def) { var dC = {sc: prog.gscope, fn: {ns: 0}}; b.def = self.cTo(p.def, t, dC); }
    if (p.name) { params[p.name] = b; sc.v[p.name] = b; }
    plist.push(b);
  });
  if (fo) {
    if (fo.params.length !== plist.length) this.err(q(n.name) + ' is already a function with ' + fo.params.length + ' values in its brackets; this course does not use two functions with one name', n);
    if (fo.body && n.body) this.err(q(n.name) + ' is written twice', n);
    if (!sameT(fo.ret, ret)) this.err(q(n.name) + ' was declared with a different return type', n);
  } else {
    fo = {name: n.name, ret: ret, params: plist, ns: ns, body: null, line: n.line, end: n.end || n.line, first: n.line};
    prog.funcs[n.name] = fo;
    prog.forder.push(n.name);
  }
  if (!n.body) return;
  fo.params = plist; fo.line = n.line; fo.end = n.end;
  var fctx = {ret: ret, name: n.name, ns: ns};
  var C = {sc: new Scope(sc), fn: fctx, params: params};
  C.body = C.sc;
  var stmts = n.body.body;
  fo.first = stmts.length ? firstLine(stmts[0]) : n.end;
  var body = this.cBlock(stmts, C, true);
  fo.body = function (F) { return body(F); };
  Object.defineProperty(fo, 'ns', {get: function () { return fctx.ns; }, configurable: true});
};
function firstLine(s) { if (s.k === 'block') return s.body.length ? firstLine(s.body[0]) : s.line; if (s.k === 'do') return firstLine(s.body); return s.line; }

function compile(src) {
  try {
    var toks = lex(src), penv = {tn: Object.create(null), al: Object.create(null)};
    var ast = new Parser(toks, penv).parseTop();
    var prog = {structs: Object.create(null), funcs: Object.create(null), forder: [], gvars: [], ginit: [], ng: 0, penv: penv, src: src};
    prog.gscope = new Scope(null);
    var cp = new Comp(prog, penv);
    cp.gC = {sc: prog.gscope, fn: {ns: 0, name: '(global)', ret: TY['void']}, global: true};
    ast.forEach(function (it) {
      if (it.k === 'struct') cp.struct(it);
      else if (it.k === 'func') cp.func(it);
      else if (it.k === 'decl') cp.cDeclGlobal(it);
    });
    prog.comp = cp;
    return {ok: true, prog: prog};
  } catch (e) {
    if (e instanceof CErr) return {ok: false, line: e.line, col: e.col, msg: e.msg};
    throw e;
  }
}

function newRuntime(prog, opts) {
  return {G: new Array(prog.ng), out: '', steps: 0, lim: opts.limit || LIMIT, line: 0, depth: 0,
    tr: opts.trace ? new Tracer(prog, opts.maxSteps) : null, os: {fixed: false, prec: 6, w: 0, fill: ' ', ba: false}};
}

function run(prog, fname, argSrcs, opts) {
  opts = opts || {};
  var fo = prog.funcs[fname];
  if (!fo) return {ok: false, kind: 'setup', err: 'Keep the function ' + q(fname) + ': the tests call it by this name.', line: 0, out: ''};
  if (!fo.body) return {ok: false, kind: 'setup', err: q(fname) + ' has no body { }', line: fo.line, out: ''};
  if (fo.params.length !== argSrcs.length) return {ok: false, kind: 'setup', err: 'Keep ' + argSrcs.length + ' value' + (argSrcs.length === 1 ? '' : 's') + ' in the brackets of ' + q(fname) + ': the tests send ' + argSrcs.length + '.', line: fo.line, out: ''};
  var argF;
  try {
    var cp = prog.comp, C = {sc: prog.gscope, fn: {ns: 0, name: '(test)', ret: TY['void']}};
    argF = argSrcs.map(function (s, i) {
      var p = new Parser(lex(s), prog.penv), e = p.parseAssign();
      if (p.pk().k !== 'eof') throw new CErr('bad test value: ' + s);
      var pt = fo.params[i].t;
      if (pt.k === 'array') {
        if (e.k !== 'list') throw new CErr('bad test value for an array: ' + s);
        return cp.cList(e, pt, C);
      }
      return cp.cTo(e, pt, C);
    });
  } catch (e) {
    if (e instanceof CErr) return {ok: false, kind: 'setup', err: 'The test data does not fit the brackets of ' + q(fname) + ' (' + e.msg + '). Keep the types as they were given.', line: fo.line, out: ''};
    throw e;
  }
  var saveR = R;
  R = newRuntime(prog, opts);
  var res;
  try {
    var GF = {s: [], vars: null};
    prog.ginit.forEach(function (f) { f(GF); });
    var vals = argF.map(function (f, i) { var v = f(GF); return fo.params[i].ref ? [[v], 0] : v; });
    R.line = fo.line;
    var rv = callUser(fo, vals);
    res = {ok: true, ret: fo.ret.k === 'void' ? '' : showV(fo.ret, rv, true), out: utf8dec(R.out), steps: R.steps};
  } catch (e) {
    var msg, kind = 'rt', line = R.line;
    if (e instanceof RErr) { msg = e.msg; kind = e.kind; line = e.line; }
    else if (e instanceof RangeError && /call stack/i.test(e.message)) msg = 'too many calls inside each other: the browser ran out of room after about ' + R.depth + ' calls (stack overflow). Does the recursion stop? A real computer has more room, but keep the tests here small.';
    else if (e instanceof RangeError) msg = 'this is too big for the browser (' + e.message + ')';
    else throw e;
    if (R.tr) R.tr.crash(line, msg);
    res = {ok: false, kind: kind, err: msg, line: line, out: utf8dec(R.out), steps: R.steps};
  }
  if (R.tr) { res.trace = R.tr.steps; res.full = R.tr.full; }
  R = saveR;
  return res;
}

function watch(prog, raw, expr) {
  var vars = (raw.G || []).concat(raw.L || []), sig = expr + '\u0001' + vars.map(function (v) { return v.n + ':' + tname(v.t); }).join(',');
  var watchCache = prog.wc || (prog.wc = {}), c = watchCache[sig];
  if (!c) {
    try {
      var p = new Parser(lex(expr), prog.penv), e = p.parseExpr();
      if (p.pk().k !== 'eof') throw new CErr('this does not read as one expression');
      var sc = new Scope(null), fn = {ns: 0, name: '(watch)', ret: TY['void']};
      vars.forEach(function (v) { sc.v[v.n] = {n: v.n, t: v.t, ref: false, cn: false, g: false, k: fn.ns++}; });
      var cp = new Comp({structs: prog.structs, funcs: {}, gscope: sc, penv: prog.penv}, prog.penv);
      var E = cp.cx(e, {sc: sc, fn: fn});
      c = {E: E, sc: sc};
    } catch (er) {
      if (er instanceof CErr) throw er.msg;
      throw er;
    }
    watchCache[sig] = c;
  }
  var s = [], names = Object.keys(c.sc.v);
  vars.forEach(function (v) {
    var b = c.sc.v[v.n];
    if (v.v === TOOBIG) s[b.k] = undefined;
    else { var cp2 = copier(v.t); s[b.k] = cp2 && v.v !== undefined ? cp2(v.v) : v.v; }
  });
  var bad = vars.filter(function (v) { return v.v === TOOBIG; }).map(function (v) { return v.n; });
  var saveR = R;
  R = {G: [], out: '', steps: 0, lim: 100000, line: 0, depth: 0, tr: null, os: {fixed: false, prec: 6, w: 0, fill: ' ', ba: false}};
  try {
    var v = c.E.ev({s: s, vars: null});
    return {v: c.E.t.k === 'void' ? '' : showV(c.E.t, v), b: isNum(c.E.t) ? !!v : true};
  } catch (er) {
    if (er instanceof RErr) throw (bad.length ? bad.join(', ') + ' is too big to show here' : er.msg);
    throw er;
  } finally { R = saveR; }
}

var api = {compile: compile, run: run, watch: watch, tname: tname, version: 1};
if (typeof module !== 'undefined' && module.exports) module.exports = api;
else root.CPPI = api;
})(typeof window !== 'undefined' ? window : this);
(function () {
var W = window.W || (window.W = {});
var HKW={};('alignas|alignof|auto|bool|break|case|catch|char|class|const|constexpr|continue|'+
 'decltype|default|delete|do|double|else|enum|explicit|export|extern|false|float|for|friend|'+
 'goto|if|inline|int|long|mutable|namespace|new|noexcept|nullptr|operator|private|protected|'+
 'public|register|return|short|signed|sizeof|static|static_cast|struct|switch|template|this|'+
 'throw|true|try|typedef|typename|union|unsigned|using|virtual|void|volatile|while|'+
 'string|vector|size_t|map|set|pair').split('|').forEach(function(k){HKW[k]=1;});
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function hl(src,ids){
  var out='',i=0,m;
  while(i<src.length){
    var rest=src.slice(i);
    if((m=rest.match(/^\/\/[^\n]*/))) out+='<span class="com">'+esc(m[0])+'</span>';
    else if((m=rest.match(/^#[a-z]+/))) out+='<span class="pp">'+esc(m[0])+'</span>';
    else if((m=rest.match(/^"(?:\\.|[^"\\])*"/))||(m=rest.match(/^'(?:\\.|[^'\\])*'/)))
      out+='<span class="str">'+esc(m[0])+'</span>';
    else if((m=rest.match(/^\d[\w.]*/))) out+='<span class="num">'+esc(m[0])+'</span>';
    else if((m=rest.match(/^[A-Za-z_]\w*/)))
      out+=HKW[m[0]]?'<span class="kw">'+m[0]+'</span>':(ids?'<span class="id">'+m[0]+'</span>':m[0]);
    else{out+=esc(src[i]);i++;continue;}
    i+=m[0].length;
  }
  return out;
}
function fmtV(v){
  if(Array.isArray(v)) return '{'+(v.length>12?v.slice(0,12).map(fmtV).join(', ')+', ...':v.map(fmtV).join(', '))+'}';
  return String(v);
}
function evalExpr(e,V){
  e=e.trim();
  if(!e) throw 'empty';
  if(/[^\w\s+\-*%<>=!&|()\[\]]/.test(e)) throw 'this box understands + - * %, comparisons, && || ! and [ ]';
  if(/(^|[^=!<>])=(?!=)/.test(e)) throw 'use == to compare';
  var js=e.replace(/[A-Za-z_]\w*/g,function(id){
    if(id==='true'||id==='false') return id;
    if(!Object.prototype.hasOwnProperty.call(V,id)) throw 'No symbol "'+id+'" in current context.';
    return 'V["'+id+'"]';
  });
  var r;
  try{r=Function('V','"use strict";return ('+js+');')(V);}catch(x){throw 'cannot read this expression';}
  if(r===undefined) throw 'outside the array';
  return r;
}

W.dbg=function(el,o){
  var L=o.code.split('\n'), S=o.steps, lite=!!o.lite;
  var bps={}; (o.bps||[]).forEach(function(l){bps[l]={on:true,cond:''};});
  var pos=-1, run=false, ended=0, prev=-1, cursor=0, watch=(o.watch||[]).slice(), why='';
  function tb(a,ic,cls,name,key){
    return '<button type="button" data-a="'+a+'" title="'+name+' ('+key+')"><span class="ic '+cls+'">'+ic+'</span>'+
      name+' <kbd>'+key+'</kbd></button>';}
  function panel(t,c){return '<div class="dp"><h4>'+t+'</h4><div class="db '+c+'"></div></div>';}
  var h='<div class="dbg" tabindex="0">';
  if(lite) h+='<div class="dtool"><button type="button" data-a="reset">&#10226; Start again</button>'+
    '<button type="button" data-a="back">&#9664; Back</button><button type="button" data-a="next">Next line &#9654;</button></div>';
  else h+='<div class="dtool">'+tb('cont','&#9654;','go','Continue','F5')+tb('over','&#8631;','','Step Over','F10')+
    tb('into','&#8595;','','Step Into','F11')+tb('out','&#8593;','','Step Out','Shift+F11')+
    tb('restart','&#10226;','go','Restart','Ctrl+Shift+F5')+tb('stop','&#9632;','red','Stop','Shift+F5')+'</div>';
  h+='<div class="dstat" aria-live="polite"></div>';
  var code='<div class="dcode">'+L.map(function(s,i){
    return '<div class="dl" data-ln="'+(i+1)+'">'+(lite?'':'<span class="gut" title="Click: add or remove a breakpoint"></span>')+
      '<span class="lno">'+(i+1)+'</span><code class="src">'+(hl(s,!lite)||' ')+'</code></div>';}).join('')+'</div>';
  if(lite) h+=code+'<div class="dtrace"></div>';
  else h+='<div class="dmain">'+code+'<div class="dside">'+panel('Variables','dvars')+panel('Watch','dwatch')+
    panel('Call stack','dstack')+panel('Breakpoints','dbps')+'</div></div>';
  h+='<div class="dterm"><h4>Terminal</h4><pre class="dout"></pre></div></div>';
  el.innerHTML=h;
  var R=el.querySelector('.dbg'), st=R.querySelector('.dstat'), out=R.querySelector('.dout');
  var rows=[].slice.call(R.querySelectorAll('.dl'));
  function top(k){var f=S[k].f;return f[f.length-1];}
  function depth(k){return S[k].f.length;}
  function scope(k){var V={},g=S[k].g,l=top(k)[2],n;for(n in g)V[n]=g[n];for(n in l)V[n]=l[n];return V;}
  function status(t,c){st.innerHTML=t;st.className='dstat'+(c?' '+c:'');}

  if(lite){
    var k=-1, cols=o.cols||[], notes=S.some(function(s){return s.n;});
    var tr=R.querySelector('.dtrace');
    function pl(){
      rows.forEach(function(r){r.classList.toggle('cur',k>=0&&+r.dataset.ln===S[k].l);});
      var t='<table><thead><tr><th>Step</th><th>Line run</th>'+cols.map(function(c){return '<th>'+esc(c)+'</th>';}).join('')+
        (notes?'<th>What happened</th>':'')+'</tr></thead><tbody>';
      for(var j=0;j<=k;j++){
        var V=scope(j), P=j?scope(j-1):{};
        t+='<tr'+(j===k?' class="now"':'')+'><td>'+(j+1)+'</td><td>'+S[j].l+'</td>'+cols.map(function(c){
          var v=V.hasOwnProperty(c)?fmtV(V[c]):'', ch=V.hasOwnProperty(c)&&(!P.hasOwnProperty(c)||fmtV(P[c])!==v);
          return '<td'+(ch?' class="chg"':'')+'>'+esc(v)+'</td>';}).join('')+(notes?'<td class="nt">'+esc(S[j].n||'')+'</td>':'')+'</tr>';
      }
      tr.innerHTML=t+'</tbody></table>';
      tr.scrollTop=tr.scrollHeight;
      out.textContent=k>=0?S[k].o:'';
      if(k<0) status('Press <b>Next line</b> to run the first line.');
      else if(k===S.length-1) status('Line '+S[k].l+' has just run. That was the last step: the program has finished.','end');
      else status('Line <b>'+S[k].l+'</b> has just run. Changed values are in colour.');
      R.querySelector('[data-a=back]').disabled=k<0;
      R.querySelector('[data-a=next]').disabled=k===S.length-1;
    }
    R.querySelector('[data-a=reset]').onclick=function(){k=-1;pl();};
    R.querySelector('[data-a=back]').onclick=function(){if(k>=0)k--;pl();};
    R.querySelector('[data-a=next]').onclick=function(){if(k<S.length-1)k++;pl();};
    pl();
    return;
  }

  var vbox=R.querySelector('.dvars'), wbox=R.querySelector('.dwatch'), sbox=R.querySelector('.dstack'), bbox=R.querySelector('.dbps');
  function hit(k){
    var s=S[k], b=bps[s.l];
    if(s.r||!b||!b.on) return false;
    if(!b.cond) return true;
    try{b.err='';return !!(o.ev?o.ev(b.cond,k).b:evalExpr(b.cond,scope(k)));}catch(e){b.err=String(e);return true;}
  }
  function seek(from,pred){
    for(var q=from+1;q<S.length;q++) if(S[q].x||hit(q)||(pred&&pred(q))) return q;
    return -1;
  }
  function go(q,w){
    prev=run?pos:-1;
    if(q<0){run=false;pos=-1;ended=1;why='';paint();return;}
    pos=q;run=true;ended=0;why=S[q].x?'crash':hit(q)?'bp':w;paint();
  }
  function crashed(){run=false;pos=-1;ended=2;paint();}
  var A={
    cont:function(){if(!run){go(seek(-1),'bp');return;} if(S[pos].x){crashed();return;} go(seek(pos),'bp');},
    over:function(){if(!run)return; if(S[pos].x){crashed();return;}
      var d=depth(pos), l=S[pos].l;
      go(seek(pos,function(q){return depth(q)<d||(depth(q)===d&&!(S[q].r&&S[q].l===l));}),'step');},
    into:function(){if(!run)return; if(S[pos].x){crashed();return;} go(pos+1<S.length?pos+1:-1,'step');},
    out:function(){if(!run)return; if(S[pos].x){crashed();return;}
      var d=depth(pos); go(seek(pos,function(q){return depth(q)<d;}),'step');},
    restart:function(){if(!run)return; run=false; go(seek(-1),'bp');},
    stop:function(){if(!run)return; run=false;pos=-1;ended=3;paint();}
  };
  function toggle(ln){if(bps[ln]) delete bps[ln]; else bps[ln]={on:true,cond:''}; paint();}
  function wrow(e,V){
    var v;
    if(!run) v='<span class="er">not available</span>';
    else{try{v='<span class="v">'+esc(o.ev?o.ev(e,pos).v:fmtV(evalExpr(e,V)))+'</span>';}catch(x){v='<span class="er">'+esc(x)+'</span>';}}
    return v;
  }
  function paint(){
    var V=run?scope(pos):{}, cl=run?S[pos].l:0;
    rows.forEach(function(r){
      var ln=+r.dataset.ln, b=bps[ln];
      r.classList.toggle('cur',run&&ln===cl);
      r.classList.toggle('crash',run&&ln===cl&&!!S[pos].x);
      r.classList.toggle('bp',!!b);
      r.classList.toggle('off',!!b&&!b.on);
      r.classList.toggle('cnd',!!b&&!!b.cond);
      r.classList.toggle('cursor',ln===cursor);
    });
    if(!run) vbox.innerHTML='<span class="dsm">Nothing to show: the program is not paused.</span>';
    else{
      var f=top(pos), pf=prev>=0?top(prev):null, same=pf&&depth(prev)===depth(pos)&&pf[0]===f[0], t='<div class="dsm">Locals</div>';
      var names=Object.keys(f[2]);
      names.forEach(function(n){
        var v=fmtV(f[2][n]), ch=same&&(!pf[2].hasOwnProperty(n)||fmtV(pf[2][n])!==v);
        t+='<div class="dv'+(ch?' chg':'')+'"><span class="k">'+esc(n)+'</span>=<span class="v">'+esc(v)+'</span></div>';
      });
      if(!names.length) t+='<div class="dsm">(none yet)</div>';
      if(Object.keys(S[pos].g).length) t+='<div class="dsm" style="margin-top:4px">Global variables are not listed here: add them to Watch.</div>';
      vbox.innerHTML=t;
    }
    var wt=watch.map(function(e,i){return '<div class="dw"><span class="k">'+esc(e)+'</span>'+
      (run?':':'')+' '+wrow(e,V)+'<button type="button" data-w="'+i+'" title="Remove">&#10005;</button></div>';}).join('');
    wbox.innerHTML=wt+'<input class="dadd" type="text" placeholder="+ add an expression, Enter" spellcheck="false" autocomplete="off">';
    if(!run) sbox.innerHTML='<span class="dsm">Not paused.</span>';
    else sbox.innerHTML=S[pos].f.slice().reverse().map(function(fr,i){
      return '<div class="dv"'+(i?'':' style="font-weight:700"')+'><span class="k">'+esc(fr[0])+'()</span><span class="dsm">line '+fr[1]+'</span></div>';}).join('');
    var ks=Object.keys(bps).map(Number).sort(function(x,y){return x-y;});
    bbox.innerHTML=ks.length?ks.map(function(ln){var b=bps[ln];
      return '<div class="dbr"><input type="checkbox" data-b="'+ln+'"'+(b.on?' checked':'')+' title="On / off">'+
        '<span>line '+ln+'</span><input type="text" data-c="'+ln+'" value="'+esc(b.cond).replace(/"/g,'&quot;')+
        '" placeholder="condition, e.g. i == 3" spellcheck="false" autocomplete="off"></div>'+
        (b.err?'<div class="dw"><span class="er">'+esc(b.err)+'</span></div>':'');}).join('')
      :'<span class="dsm">None. Click left of a line number to add one.</span>';
    if(run){
      out.textContent=S[pos].o;
      if(S[pos].x) status('Exception has occurred: <b>'+esc(S[pos].x)+'</b>. The program stopped on line '+cl+
        ', the line that failed. Look at the variables.','err');
      else if(why==='bp') status('Paused on the breakpoint at line <b>'+cl+'</b>. The yellow line has not run yet.');
      else status('Paused on line <b>'+cl+'</b>. It has not run yet.');
    }else if(ended===1){out.textContent=o.final;status((o.endMsg||'The program has finished.')+(prev<0?' No breakpoint was hit, so it ran to the end.':''),'end');}
    else if(ended===2){status('The program was stopped by the error. On the judge this is a <b>Runtime error</b>.','err');}
    else if(ended===3){out.textContent='';status('Stopped. Press <b>Continue</b> (F5) to start again.');}
    else{out.textContent='';status(o.start||'Not running. Click left of a line number to set a breakpoint, then press <b>Continue</b> (F5).');}
    [].forEach.call(R.querySelectorAll('.dtool button'),function(b){
      var a=b.dataset.a; b.disabled=!run&&a!=='cont';
    });
  }
  R.addEventListener('click',function(e){
    var t=e.target, b=t.closest('.dtool button');
    if(b){A[b.dataset.a]();return;}
    if(t.closest('.gut')){toggle(+t.closest('.dl').dataset.ln);return;}
    var w=t.closest('.dw button');
    if(w){watch.splice(+w.dataset.w,1);paint();return;}
    var dl=t.closest('.dl');
    if(dl){cursor=+dl.dataset.ln;rows.forEach(function(r){r.classList.toggle('cursor',+r.dataset.ln===cursor);});}
  });
  R.addEventListener('change',function(e){
    var t=e.target;
    if(t.dataset.b){bps[t.dataset.b].on=t.checked;paint();}
    else if(t.dataset.c){bps[t.dataset.c].cond=t.value.trim();bps[t.dataset.c].err='';paint();}
  });
  R.addEventListener('keydown',function(e){
    var t=e.target, k=e.key, a=null;
    if(t.classList.contains('dadd')){
      if(k==='Enter'&&t.value.trim()){e.preventDefault();watch.push(t.value.trim());paint();R.querySelector('.dadd').focus();}
      return;
    }
    if(t.dataset&&t.dataset.c&&k==='Enter'){e.preventDefault();t.blur();return;}
    if(k==='F5') a=e.shiftKey?(e.ctrlKey?'restart':'stop'):'cont';
    else if(k==='F10') a='over';
    else if(k==='F11') a=e.shiftKey?'out':'into';
    else if(k==='F9'&&cursor){e.preventDefault();toggle(cursor);return;}
    if(a){e.preventDefault();A[a]();}
  });
  R.addEventListener('mouseover',function(e){
    var t=e.target;
    if(!t.classList||!t.classList.contains('id')) return;
    if(!run){t.removeAttribute('title');return;}
    var V=scope(pos), n=t.textContent;
    if(V.hasOwnProperty(n)) t.title=n+' = '+fmtV(V[n]); else t.removeAttribute('title');
  });
  paint();
};
function exStore(key, val) {
  try {
    if (val === undefined) return JSON.parse(localStorage.getItem(key) || 'null');
    if (val === null) localStorage.removeItem(key); else localStorage.setItem(key, JSON.stringify(val));
  } catch (e) { return null; }
  return null;
}

function exEditor(box, code, onChange, onRun) {
  box.innerHTML = '<div class="ex-gut" aria-hidden="true"></div><div class="ex-area"><pre class="ex-hl" aria-hidden="true"></pre>' +
    '<textarea class="ex-ta" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off" ' +
    'aria-label="Your code"></textarea></div>';
  var gut = box.querySelector('.ex-gut'), pre = box.querySelector('.ex-hl'), ta = box.querySelector('.ex-ta'), bad = 0;
  ta.value = code;
  function paint() {
    var lines = ta.value.split('\n'), g = '', h = '';
    for (var i = 0; i < lines.length; i++) {
      var cls = i + 1 === bad ? ' class="bad"' : '';
      g += '<div' + cls + '>' + (i + 1) + '</div>';
      h += '<div' + cls + '>' + (hl(lines[i]) || ' ') + '</div>';
    }
    gut.innerHTML = g;
    pre.innerHTML = h;
  }
  function insert(text) {
    ta.focus();
    var ok = false;
    try { ok = document.execCommand('insertText', false, text); } catch (e) { ok = false; }
    if (!ok) { ta.setRangeText(text, ta.selectionStart, ta.selectionEnd, 'end'); changed(); }
  }
  function lineStart(pos) { return ta.value.lastIndexOf('\n', pos - 1) + 1; }
  function changed() { if (bad) bad = 0; paint(); onChange(ta.value); }
  ta.addEventListener('input', changed);
  ta.addEventListener('scroll', function () { pre.style.transform = 'translateX(' + (-ta.scrollLeft) + 'px)'; });
  ta.addEventListener('keydown', function (e) {
    var v = ta.value, s = ta.selectionStart, en = ta.selectionEnd;
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); onRun(); return; }
    if (e.key === 'Escape') { e.preventDefault(); ta.blur(); return; }
    if (e.key === 'Tab') {
      e.preventDefault();
      var ls = lineStart(s);
      if (e.shiftKey) {
        var m = /^ {1,4}/.exec(v.slice(ls));
        if (m) { ta.setSelectionRange(ls, ls + m[0].length); insert(''); ta.setSelectionRange(Math.max(ls, s - m[0].length), Math.max(ls, en - m[0].length)); }
        return;
      }
      if (s !== en && v.slice(s, en).indexOf('\n') >= 0) {
        var block = v.slice(ls, en), ind = block.replace(/^/gm, '    ');
        ta.setSelectionRange(ls, en); insert(ind); ta.setSelectionRange(ls, ls + ind.length);
        return;
      }
      insert('    ');
      return;
    }
    if (e.key === 'Enter' && !e.shiftKey && !e.altKey) {
      e.preventDefault();
      var lst = lineStart(s), cur = v.slice(lst, s), indent = /^[ \t]*/.exec(cur)[0];
      if (/\{\s*$/.test(cur)) indent += '    ';
      insert('\n' + indent);
      return;
    }
    if (e.key === '}' && s === en) {
      var ls2 = lineStart(s), before = v.slice(ls2, s);
      if (/^ +$/.test(before) && before.length >= 4) { e.preventDefault(); ta.setSelectionRange(s - 4, s); insert('}'); }
    }
  });
  paint();
  return {
    get: function () { return ta.value; },
    set: function (c) { ta.value = c; bad = 0; paint(); },
    mark: function (line) { bad = line; paint(); },
    go: function (line) {
      var lines = ta.value.split('\n'), p = 0;
      for (var i = 0; i < line - 1 && i < lines.length; i++) p += lines[i].length + 1;
      ta.focus(); ta.setSelectionRange(p, p + (lines[line - 1] || '').length);
    },
    focus: function () { ta.focus(); }
  };
}

function exMsg(m) { return esc(m).replace(/`([^`]+)`/g, '<code>$1</code>'); }

function exInit(root) {
  var spec = JSON.parse(root.querySelector('.ex-data').textContent), app = root.querySelector('.ex-app');
  var KEY = 'cpp_ex_' + spec.slug, saved = exStore(KEY) || {}, results = null, timer = 0;
  app.innerHTML =
    '<div class="ex-bar"><button type="button" class="ex-run" title="Ctrl+Enter">&#9654; Run the tests</button>' +
    '<span class="ex-keys">Tab indents &middot; Ctrl+Enter runs &middot; Esc leaves the box</span><span class="ex-sp"></span>' +
    (spec.hint ? '<button type="button" class="ex-hintb">Hint</button>' : '') +
    '<button type="button" class="ex-solb">Show a solution</button><button type="button" class="ex-reset">Start again</button></div>' +
    '<div class="ex-ed"></div>' +
    '<div class="ex-stat" aria-live="polite"></div>' +
    '<div class="tblwrap"><table class="ex-tests"><thead><tr><th>Test</th><th>Input</th><th>Expected</th><th>Your answer</th><th></th></tr></thead><tbody></tbody></table></div>' +
    '<div class="ex-term" hidden><h4>Terminal <span class="ex-tn"></span></h4><pre></pre></div>' +
    '<div class="ex-dbg" hidden><div class="ex-dhead"><span class="ex-dt"></span><button type="button" class="ex-back">&#8592; Back to the editor</button></div><div class="ex-dw"></div></div>' +
    (spec.hint ? '<div class="ex-hint" hidden><b>Hint.</b> ' + spec.hintHtml + '</div>' : '') +
    '<div class="ex-sol" hidden><b>One solution.</b> Try your own first: there is more than one right way.<pre><code></code></pre></div>';
  var $ = function (s) { return app.querySelector(s); };
  var edBox = $('.ex-ed'), stat = $('.ex-stat'), tbody = $('.ex-tests tbody'), term = $('.ex-term'), dbgBox = $('.ex-dbg');
  $('.ex-sol code').innerHTML = hl(spec.solution);
  var ed = exEditor(edBox, saved.code || spec.code, function (c) {
    clearTimeout(timer);
    timer = setTimeout(function () { saved.code = c; exStore(KEY, saved); }, 300);
  }, run);
  var nav = document.querySelector('#nav a[href="#exercise"]');
  function solved(on) {
    root.classList.toggle('ex-ok', !!on);
    if (nav) nav.classList.toggle('exok', !!on);
  }
  solved(saved.ok);
  function args(t) {
    return spec.params.map(function (p, i) { return p + ' = ' + t.args[i]; }).join(', ');
  }
  function status(html, cls) { stat.innerHTML = html; stat.className = 'ex-stat' + (cls ? ' ' + cls : ''); }
  function showOut(i) {
    var r = results && results[i];
    if (!r || !r.out) { term.hidden = true; return; }
    term.hidden = false;
    term.querySelector('.ex-tn').textContent = '(what test ' + (i + 1) + ' printed with cout)';
    term.querySelector('pre').textContent = r.out;
  }
  function table() {
    tbody.innerHTML = spec.tests.map(function (t, i) {
      var r = results && results[i], ans = '', mark = '', cls = '';
      if (r) {
        var ok = r.ok && r.ret === t.want;
        cls = ok ? 'pass' : 'fail';
        mark = ok ? '<span class="ex-y">&#10003;</span>' : '<span class="ex-x">&#10007;</span>';
        if (r.ok) ans = '<code>' + esc(r.ret) + '</code>';
        else ans = '<span class="ex-err">' + (r.kind === 'tle' ? 'Too slow' : 'Runtime error') + (r.line ? ' on line ' + r.line : '') + ':</span> ' + exMsg(r.err);
        mark += ' <button type="button" class="ex-dbgb" data-i="' + i + '" title="Step through your code with this input">Debug</button>';
      }
      return '<tr class="' + cls + '"><td data-h="Test">' + (i + 1) + '</td><td data-h="Input"><code>' + esc(args(t)) + '</code></td><td data-h="Expected"><code>' + esc(t.want) +
        '</code></td><td data-h="Your answer">' + ans + '</td><td class="ex-act">' + mark + '</td></tr>';
    }).join('');
  }
  function compileNow() {
    var c = CPPI.compile(ed.get());
    if (!c.ok) {
      ed.mark(c.line);
      status('<b>Your code does not compile.</b> <button type="button" class="ex-line" data-l="' + c.line + '">Line ' + c.line + '</button> ' + exMsg(c.msg), 'bad');
      results = null; table(); term.hidden = true;
      return null;
    }
    return c.prog;
  }
  function run() {
    closeDbg();
    status('Running&hellip;');
    setTimeout(function () {
      var prog = compileNow();
      if (!prog) return;
      results = spec.tests.map(function (t) { return CPPI.run(prog, spec.fn, t.args); });
      var setup = results.filter(function (r) { return r.kind === 'setup'; })[0];
      if (setup) { results = null; table(); status(exMsg(setup.err), 'bad'); if (setup.line) ed.mark(setup.line); return; }
      table();
      var pass = 0, first = -1, crashLine = 0;
      results.forEach(function (r, i) { if (r.ok && r.ret === spec.tests[i].want) pass++; else if (first < 0) { first = i; crashLine = r.ok ? 0 : r.line; } });
      if (crashLine) ed.mark(crashLine);
      showOut(first < 0 ? 0 : first);
      if (pass === spec.tests.length) {
        status('<b>All ' + pass + ' tests pass. Well done!</b> Compare with the solution, or try it on your own computer.', 'good');
        saved.ok = 1; saved.code = ed.get(); exStore(KEY, saved); solved(true);
      } else status('<b>' + pass + ' of ' + spec.tests.length + ' tests pass.</b> Press <b>Debug</b> next to a red test to go through your code one line at a time.', 'bad');
    }, 30);
  }
  function closeDbg() {
    if (dbgBox.hidden) return;
    dbgBox.hidden = true; edBox.hidden = false; $('.ex-bar').hidden = false;
    $('.ex-dw').innerHTML = '';
  }
  function debug(i) {
    var prog = compileNow();
    if (!prog) return;
    var t = spec.tests[i], r = CPPI.run(prog, spec.fn, t.args, {trace: true, limit: 3e6, maxSteps: 3000});
    if (r.kind === 'setup') { status(exMsg(r.err), 'bad'); return; }
    var S = r.trace || [], fo = prog.funcs[spec.fn];
    if (!S.length) { status('There is nothing to step through.', 'bad'); return; }
    var end = r.ok ? 'The function has finished and returned ' + esc(r.ret) + (r.ret === t.want ? ' — that is the expected answer.' : ', but the expected answer is ' + esc(t.want) + '.') : 'The program has finished.';
    var o = {code: ed.get(), steps: S, final: r.out, bps: [fo.first],
      start: 'Press <b>Continue</b> (F5): the program runs until the red dot on line ' + fo.first + '. Then go one line at a time with <b>Step Over</b> (F10).' +
        (r.full ? ' Only the first ' + S.length + ' steps were recorded.' : ''),
      endMsg: end,
      ev: function (e, k) { return CPPI.watch(prog, S[k].raw, e); }};
    edBox.hidden = true; $('.ex-bar').hidden = true;
    dbgBox.hidden = false;
    $('.ex-dt').innerHTML = '<b>Debugging test ' + (i + 1) + '</b>: <code>' + esc(args(t)) + '</code>';
    W.dbg($('.ex-dw'), o);
    var w = $('.ex-dw .dbg');
    if (w) w.focus();
    dbgBox.scrollIntoView({block: 'nearest'});
  }
  app.addEventListener('click', function (e) {
    var b = e.target.closest('button');
    if (!b) return;
    if (b.classList.contains('ex-run')) run();
    else if (b.classList.contains('ex-dbgb')) debug(+b.dataset.i);
    else if (b.classList.contains('ex-back')) { closeDbg(); ed.focus(); }
    else if (b.classList.contains('ex-line')) ed.go(+b.dataset.l);
    else if (b.classList.contains('ex-hintb')) { var hd = $('.ex-hint'); hd.hidden = !hd.hidden; b.textContent = hd.hidden ? 'Hint' : 'Hide hint'; }
    else if (b.classList.contains('ex-solb')) { var sd = $('.ex-sol'); sd.hidden = !sd.hidden; b.textContent = sd.hidden ? 'Show a solution' : 'Hide the solution'; }
    else if (b.classList.contains('ex-reset')) {
      if (!confirm('Put the starting code back? Your code in this box will be lost.')) return;
      ed.set(spec.code); saved.code = null; exStore(KEY, saved);
      results = null; table(); status(''); term.hidden = true;
    }
  });
  app.addEventListener('mouseover', function (e) {
    var tr = e.target.closest('.ex-tests tbody tr');
    if (tr && results) showOut(tr.rowIndex - 1);
  });
  table();
}

[].forEach.call(document.querySelectorAll('.ex'), function (root) {
  if (typeof CPPI === 'undefined') return;
  try { exInit(root); } catch (e) {
    var a = root.querySelector('.ex-app');
    if (a) a.textContent = 'The code box could not start in this browser: ' + e.message;
  }
});
})();
