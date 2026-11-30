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
