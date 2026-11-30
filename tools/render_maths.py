# -*- coding: utf-8 -*-
import json, re, sys, html, pathlib, importlib.util

sys.stdout.reconfigure(encoding="utf-8")

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
PAGES = {"number_theory": "Maths_Basics", "combinatorics": "Maths_Basics",
         "debugging": "Contest_Skills", "vscode_debugger": "Contest_Skills"}
QKINDS = ("q", "factor", "mc", "bug")
CODE_INLINE = [False]


def page_dir(key):
    return ROOT / PAGES[key]


def load(key):
    spec = importlib.util.spec_from_file_location("maths_" + key, page_dir(key) / (key + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def count_questions(mod):
    return sum(1 for _, _, blocks in mod.SECTIONS for b in blocks if b[0] in QKINDS)


TOKEN = re.compile(r'(\*\*.+?\*\*|`[^`]+`)', re.S)
NBSP = re.compile(r'(?<=\d) (?=\d{3}\b)')
SUPS = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def math_html(t):
    return re.sub(r'\^(\d+|\w)', r'<sup>\1</sup>', html.escape(t))


def h(text):
    out = []
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith('**') and part.endswith('**'):
            out.append('<strong>%s</strong>' % h(part[2:-2]))
        elif part.startswith('`') and part.endswith('`'):
            if CODE_INLINE[0]:
                out.append('<code>%s</code>' % html.escape(part[1:-1]))
            else:
                out.append('<span class="m">%s</span>' % math_html(part[1:-1]))
        else:
            out.append(html.escape(part))
    return NBSP.sub(' ', ''.join(out))


def attr(v):
    return html.escape(v, quote=True)


def factor_show(n):
    parts, m, p = [], n, 2
    while p * p <= m:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        if e:
            parts.append(str(p) + (str(e).translate(SUPS) if e > 1 else ""))
        p += 1
    if m > 1:
        parts.append(str(m))
    return " × ".join(parts)


CSS = r"""
:root{
  --bg:#fbfaf8; --panel:#ffffff; --ink:#1c1b1a; --muted:#6b6763; --line:#e4e0da;
  --accent:#8a4b1f; --accent-soft:#f3ece4; --m-bg:#f6f3ee;
  --note-bg:#fdf6e7; --note-line:#d9a441; --ok:#3f6b3f; --ok-soft:#e8f2e5;
  --bad:#b3261e; --bad-soft:#fbeae8;
  --c1:#2f6fb0; --c2:#2e7d4f; --c3:#8a4fb0; --c4:#c0392b; --c5:#8a6a1f;
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    --bg:#17161a; --panel:#1e1d22; --ink:#e9e6e1; --muted:#9a948c; --line:#33313a;
    --accent:#e0a06a; --accent-soft:#2a2530; --m-bg:#232128;
    --note-bg:#2b2618; --note-line:#a8813a; --ok:#9ac48a; --ok-soft:#1f2a1e;
    --bad:#f28b82; --bad-soft:#3a2120;
    --c1:#7fb3e6; --c2:#86cf9b; --c3:#c39be0; --c4:#f08a7e; --c5:#d9bf72;
  }
}
:root[data-theme="dark"]{
  --bg:#17161a; --panel:#1e1d22; --ink:#e9e6e1; --muted:#9a948c; --line:#33313a;
  --accent:#e0a06a; --accent-soft:#2a2530; --m-bg:#232128;
  --note-bg:#2b2618; --note-line:#a8813a; --ok:#9ac48a; --ok-soft:#1f2a1e;
  --bad:#f28b82; --bad-soft:#3a2120;
  --c1:#7fb3e6; --c2:#86cf9b; --c3:#c39be0; --c4:#f08a7e; --c5:#d9bf72;
}
*{box-sizing:border-box}
[hidden]{display:none!important}
body{margin:0;background:var(--bg);color:var(--ink);
  font:16px/1.65 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;}
.wrap{display:flex;gap:0;align-items:flex-start;max-width:1220px;margin:0 auto}
#nav{position:sticky;top:0;flex:0 0 250px;height:100vh;overflow-y:auto;
  padding:26px 14px 40px 20px;border-right:1px solid var(--line);font-size:13.5px;
  font-family:system-ui,-apple-system,"Segoe UI",sans-serif}
#nav .brand{font-weight:700;letter-spacing:.02em;color:var(--accent);
  font-size:12px;text-transform:uppercase;margin-bottom:14px}
#nav a{display:block;padding:4px 8px;margin:1px 0;border-radius:5px;
  color:var(--muted);text-decoration:none;line-height:1.35}
#nav a:hover{background:var(--accent-soft);color:var(--ink)}
#nav a.on{background:var(--accent-soft);color:var(--accent);font-weight:600}
#nav .grp{margin-top:14px;font-size:11px;text-transform:uppercase;letter-spacing:.06em;
  color:var(--muted);opacity:.7;padding:0 8px}
#nav a.home{display:inline-flex;align-items:center;gap:7px;margin:0 0 16px;padding:5px 12px;
  border:1px solid var(--line);border-radius:6px;background:var(--panel);color:var(--ink);
  font-weight:600}
#nav a.home svg{width:15px;height:15px}
#nav a.home:hover{border-color:var(--accent);color:var(--accent);background:var(--panel)}
#nav .sc{float:right;font-size:11px;margin-left:6px;opacity:.8}
#nav .sc.full{color:var(--ok);font-weight:700;opacity:1}
main{flex:1 1 auto;min-width:0;padding:34px 40px 120px;max-width:900px}
header.top{border-bottom:2px solid var(--accent);padding-bottom:18px;margin-bottom:8px}
h1{font-size:30px;line-height:1.2;margin:0 0 6px}
.sub{color:var(--muted);font-size:14.5px;font-family:system-ui,sans-serif}
.lead{font-size:17px;margin:18px 0 6px}
h2{font-size:21px;margin:44px 0 12px;padding-top:10px;border-top:1px solid var(--line);
  scroll-margin-top:56px}
h3{font-size:16.5px;margin:26px 0 8px;color:var(--accent)}
p{margin:11px 0}
.m{font-family:"Cambria Math",Cambria,"STIX Two Text",Georgia,serif;background:var(--m-bg);
  border:1px solid var(--line);border-radius:4px;padding:0 5px;white-space:nowrap}
.m sup,.wout sup,.ladder sup{font-size:.7em;line-height:0}
table{border-collapse:collapse;width:100%;margin:15px 0;font-size:14px;
  font-family:system-ui,-apple-system,"Segoe UI",sans-serif}
th,td{text-align:left;padding:7px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:11.5px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);
  border-bottom:1.5px solid var(--line);font-weight:600}
tbody tr:nth-child(even){background:var(--accent-soft)}
ul{margin:11px 0;padding-left:22px}
li{margin:4px 0}
.note{background:var(--note-bg);border-left:3px solid var(--note-line);border-radius:0 7px 7px 0;
  padding:11px 15px;margin:15px 0;font-size:15px}
.tblwrap{overflow-x:auto}
#bar{position:sticky;top:0;z-index:5;background:var(--bg);padding:10px 48px 8px 0;
  border-bottom:1px solid var(--line);display:flex;gap:12px;align-items:center;
  font-family:system-ui,sans-serif;font-size:13px;flex-wrap:wrap}
#bar .track{flex:1 1 130px;height:7px;background:var(--line);border-radius:4px;overflow:hidden;
  min-width:110px}
#bar .fill{height:100%;background:var(--ok);width:0;transition:width .25s}
button{font:inherit;font-size:13px;padding:4px 11px;border:1px solid var(--line);
  border-radius:6px;background:var(--panel);color:var(--ink);cursor:pointer;
  font-family:system-ui,-apple-system,"Segoe UI",sans-serif}
button:hover{border-color:var(--accent);color:var(--accent)}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#themeBtn{position:fixed;top:14px;right:16px;z-index:10}
.yt{margin:28px 0 4px;font:700 11.5px/1 system-ui,sans-serif;letter-spacing:.09em;
  text-transform:uppercase;color:var(--accent)}
.q{background:var(--panel);border:1px solid var(--line);border-left:3px solid var(--accent);
  border-radius:8px;padding:12px 15px;margin:10px 0}
.q.solved{border-left-color:var(--ok)}
.qhead{display:flex;gap:10px;align-items:baseline}
.qnum{font:700 12.5px system-ui,sans-serif;color:var(--accent);white-space:nowrap;min-width:26px}
.q.solved .qnum{color:var(--ok)}
.q.solved .qnum::after{content:" \2713"}
.qrow,.opts{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:10px}
.qrow input{font:16px system-ui,sans-serif;padding:6px 10px;border:1px solid var(--line);
  border-radius:6px;background:var(--bg);color:var(--ink);width:210px;max-width:100%}
.q.solved .qrow input{border-color:var(--ok)}
button.chk{background:var(--accent);border-color:var(--accent);color:var(--panel);font-weight:600}
button.chk:hover{color:var(--panel);filter:brightness(1.08)}
button.opt{font-size:15px;padding:6px 16px}
button.opt.no{border-color:var(--bad);color:var(--bad);background:var(--bad-soft)}
button.opt.yes{border-color:var(--ok);color:var(--ok);background:var(--ok-soft);font-weight:700}
.fb{font:14px system-ui,sans-serif;margin-top:8px}
.fb:empty{display:none}
.fb.ok{color:var(--ok);font-weight:700}
.fb.bad{color:var(--bad)}
.hint,.sol{margin-top:9px;padding:9px 13px;border-radius:0 6px 6px 0;font-size:15px}
.hint{background:var(--note-bg);border-left:3px solid var(--note-line)}
.sol{background:var(--ok-soft);border-left:3px solid var(--ok)}
@keyframes shake{0%,100%{transform:translateX(0)}25%{transform:translateX(-5px)}75%{transform:translateX(5px)}}
.q.wrong{animation:shake .28s}
@media (prefers-reduced-motion: reduce){.q.wrong{animation:none}#bar .fill{transition:none}}
.widget{background:var(--panel);border:1px solid var(--line);border-radius:10px;
  padding:14px 16px 16px;margin:18px 0;font:14.5px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}
.wcap{margin-bottom:12px;color:var(--muted)}
.wtag{display:inline-block;font:700 10.5px/1 system-ui,sans-serif;letter-spacing:.08em;
  text-transform:uppercase;color:var(--accent);background:var(--accent-soft);padding:4px 7px;
  border-radius:4px;margin-right:6px;vertical-align:1px}
.wctl{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;margin-bottom:10px}
.st{display:inline-flex;align-items:center;gap:5px}
.st > span{color:var(--muted);margin-right:2px}
.st input{width:78px;font:inherit;padding:4px 6px;border:1px solid var(--line);border-radius:6px;
  background:var(--bg);color:var(--ink);text-align:center}
.st button{width:30px;padding:3px 0}
.wout{margin:8px 0 2px}
.wout b{color:var(--accent)}
.muted{color:var(--muted);font-size:13px}
.rects{display:flex;flex-wrap:wrap;gap:16px;align-items:flex-end;margin-top:6px}
.rc{margin:0;text-align:center}
.rc svg{display:block;margin:0 auto 4px}
.rc rect{fill:var(--accent);opacity:.8}
.rc.sq rect{fill:var(--c2)}
.rc figcaption{font-size:12.5px;color:var(--muted)}
.sieve{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:3px;max-width:460px}
.sv{padding:0;height:34px;font-size:13px;border-radius:5px;font-variant-numeric:tabular-nums}
.sv.one{opacity:.4}
.sv.x{color:var(--muted);text-decoration:line-through}
.sv.x.c1{background:color-mix(in srgb,var(--c1) 16%,var(--panel))}
.sv.x.c2{background:color-mix(in srgb,var(--c2) 16%,var(--panel))}
.sv.x.c3{background:color-mix(in srgb,var(--c3) 16%,var(--panel))}
.sv.x.c4{background:color-mix(in srgb,var(--c4) 16%,var(--panel))}
.sv.pr{font-weight:800;border-width:2px;border-radius:50%}
.sv.pr.c1{border-color:var(--c1);color:var(--c1)}
.sv.pr.c2{border-color:var(--c2);color:var(--c2)}
.sv.pr.c3{border-color:var(--c3);color:var(--c3)}
.sv.pr.c4{border-color:var(--c4);color:var(--c4)}
.sv.pr.c5{border-color:var(--c5);color:var(--c5)}
.fwrap{display:flex;flex-wrap:wrap;gap:8px 30px;align-items:flex-start}
.ladder{width:auto;margin:4px 0;font:17px/1.35 "Cambria Math",Cambria,Georgia,serif}
.ladder td{border:none;padding:1px 12px;text-align:right}
.ladder td:first-child{border-right:2px solid var(--ink)}
.ladder td:last-child{text-align:left;color:var(--accent);font-weight:700}
.widget tbody tr:nth-child(even){background:none}
.esteps{font:17px/1.6 "Cambria Math",Cambria,Georgia,serif;margin:4px 0}
.esteps .last{color:var(--accent);font-weight:700}
.ring{fill:none;stroke:var(--line);stroke-width:2}
.hand{stroke:var(--accent);stroke-width:3;stroke-linecap:round}
.hub{fill:var(--accent)}
.cp{fill:var(--panel);stroke:var(--muted);stroke-width:1.3}
.cp.on{fill:var(--accent);stroke:var(--accent)}
.cpt{fill:var(--ink);font-size:13px;text-anchor:middle;dominant-baseline:central}
.cpt.on{fill:var(--panel);font-weight:700}
.lamps{display:flex;gap:6px;flex-wrap:wrap}
.lamp{display:flex;flex-direction:column;align-items:center;gap:2px;min-width:46px;padding:6px 4px}
.lamp b{font-size:20px;font-family:"JetBrains Mono",Consolas,monospace}
.lamp small{color:var(--muted);font-size:11px}
.lamp.on{background:var(--accent);border-color:var(--accent);color:var(--panel)}
.lamp.on small{color:var(--panel)}
.orow{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:6px 0}
.olab{min-width:128px;font-weight:600;font-size:13px}
.ochip{display:inline-flex;gap:3px;align-items:center;border:1px solid var(--line);
  border-radius:999px;padding:3px 9px 3px 6px;font-size:12px;background:var(--bg)}
.ochip span{margin-left:3px}
.sw{display:inline-block;width:11px;height:11px;border-radius:3px;border:1px solid rgba(0,0,0,.3)}
.chips{display:flex;flex-wrap:wrap;gap:5px;max-height:230px;overflow:auto;margin-top:8px}
.chip{font:13px "JetBrains Mono",Consolas,monospace;border:1px solid var(--line);border-radius:5px;
  padding:2px 7px;background:var(--bg)}
.pas{overflow-x:auto;padding-bottom:4px}
.pas-in{display:inline-flex;flex-direction:column;align-items:center;gap:4px;min-width:100%}
.prow{display:flex;gap:4px}
.pc{min-width:38px;padding:4px 3px;font-size:12.5px;font-variant-numeric:tabular-nums}
.pc.on{background:var(--accent);border-color:var(--accent);color:var(--panel);font-weight:700}
.pc.par{background:var(--accent-soft);border-color:var(--accent);color:var(--accent);font-weight:700}
.venn svg,.gridw svg,.clock svg{display:block;max-width:100%;height:auto}
.vbox{fill:none;stroke:var(--line);stroke-width:1.5}
.vc{fill-opacity:.13;stroke-width:2}
.vc.a{fill:var(--c1);stroke:var(--c1)}
.vc.b{fill:var(--c4);stroke:var(--c4)}
.vt{fill:var(--ink);font-size:20px;font-weight:700;text-anchor:middle;dominant-baseline:central}
.vl{font-size:13px;font-weight:600;text-anchor:middle}
.vl.a{fill:var(--c1)}
.vl.b{fill:var(--c4)}
.vn{fill:var(--muted);font-size:12.5px;text-anchor:end}
.gl{stroke:var(--line);stroke-width:2}
.route{fill:none;stroke:var(--c2);stroke-width:6;stroke-linecap:round;stroke-linejoin:round;opacity:.75}
.gp{fill:var(--panel);stroke:var(--muted);stroke-width:1.2;cursor:pointer}
.gp.end{stroke:var(--accent);stroke-width:2.5}
.gp.par{fill:var(--accent-soft);stroke:var(--accent);stroke-width:2}
.gp.on{fill:var(--accent);stroke:var(--accent)}
.gt{font-size:11.5px;fill:var(--ink);text-anchor:middle;dominant-baseline:central;pointer-events:none}
.gt.on{fill:var(--panel);font-weight:700}
.sweets{display:flex;align-items:center;flex-wrap:wrap;margin:6px 0 8px}
.sweet{width:26px;height:26px;border-radius:50%;display:inline-block;box-shadow:inset -3px -3px 0 rgba(0,0,0,.18)}
.sweet.c1{background:var(--c1)}.sweet.c2{background:var(--c2)}.sweet.c3{background:var(--c3)}
.sweet.c4{background:var(--c4)}.sweet.c5{background:var(--c5)}
.gap{width:24px;height:42px;padding:0;border:none;background:none;position:relative}
.gap::after{content:"";position:absolute;left:50%;top:9px;bottom:9px;width:2px;margin-left:-1px;
  background:var(--line);border-radius:2px}
.gap:hover::after{background:var(--accent)}
.gap.on::after{top:0;bottom:0;width:4px;margin-left:-2px;background:var(--accent)}
.next{margin-top:44px;padding:14px 18px;border:1px solid var(--line);border-radius:10px;background:var(--panel)}
.next b{color:var(--accent)}
.next ul{margin:6px 0 0}
.next a{color:var(--accent)}
footer{margin-top:50px;padding-top:16px;border-top:1px solid var(--line);
  color:var(--muted);font-size:12.5px;font-family:system-ui,sans-serif}
@media(max-width:900px){
  #nav{display:none}
  main{padding:26px 18px 90px}
  h1{font-size:24px}
  #themeBtn{top:8px;right:10px}
}
"""

JS = r"""
var THEME_KEY="cpp_lessons_theme";
var KEY="cpp_maths_"+PAGE_KEY;
var tb=document.getElementById('themeBtn');
function setTheme(t){
  if(t) document.documentElement.setAttribute('data-theme',t);
  else document.documentElement.removeAttribute('data-theme');
  try{t?localStorage.setItem(THEME_KEY,t):localStorage.removeItem(THEME_KEY)}catch(e){}
}
try{var st0=localStorage.getItem(THEME_KEY); if(st0) setTheme(st0);}catch(e){}
tb.onclick=function(){
  var cur=document.documentElement.getAttribute('data-theme');
  if(!cur){cur=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}
  setTheme(cur==='dark'?'light':'dark');
};

var X='×', DIV='÷', MINUS='−';
function fmt(n){return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,' ');}
function isPrime(n){if(n<2)return false;for(var d=2;d*d<=n;d++)if(n%d===0)return false;return true;}
function gcd(a,b){while(b){var t=a%b;a=b;b=t;}return a;}
function fact(n){var r=1;for(var i=2;i<=n;i++)r*=i;return r;}
function choose(n,k){if(k<0||k>n)return 0;var r=1;for(var i=1;i<=k;i++)r=r*(n-k+i)/i;return Math.round(r);}
function sup(n){return '<sup>'+n+'</sup>';}
function plural(n,w,ws){return n+' '+(n===1?w:(ws||w+'s'));}

var state={};
try{state=JSON.parse(localStorage.getItem(KEY)||'{}')||{};}catch(e){state={};}
function save(){try{localStorage.setItem(KEY,JSON.stringify(state));}catch(e){}}
var qs=[].slice.call(document.querySelectorAll('.q'));
var fill=document.querySelector('#bar .fill'), cnt=document.getElementById('cnt');
function paint(){
  var n=0, per={};
  qs.forEach(function(q){
    var s=q.dataset.sec; per[s]=per[s]||[0,0]; per[s][1]++;
    if(state[q.dataset.qid]){n++;per[s][0]++;}
  });
  cnt.textContent=n===qs.length&&n?'All '+n+' solved — well done!':n+' / '+qs.length+' solved';
  fill.style.width=(qs.length?n/qs.length*100:0)+'%';
  [].forEach.call(document.querySelectorAll('[data-sc]'),function(el){
    var p=per[el.dataset.sc]; if(!p) return;
    el.textContent=p[0]+'/'+p[1]; el.classList.toggle('full',p[0]===p[1]);
  });
}

var PRAISE=['Correct!','Yes, well done!','Exactly right!','Spot on!','Great, that is it!'];
function feedback(q,cls,msg){var fb=q.querySelector('.fb');fb.className='fb '+cls;fb.textContent=msg;}
function markSolved(q,quiet){
  q.classList.add('solved');
  feedback(q,'ok',quiet?'✓ Solved':'✓ '+PRAISE[Math.floor(Math.random()*PRAISE.length)]);
  var sol=q.querySelector('.sol'), sb=q.querySelector('.solb');
  if(sol){sol.hidden=false; if(sb) sb.textContent='Hide solution';}
  var inp=q.querySelector('input'); if(inp&&!inp.value) inp.value=q.dataset.show||'';
  var o=q.querySelector('.opt[data-i="'+q.dataset.ok+'"]'); if(o) o.classList.add('yes');
}
function miss(q,msg){feedback(q,'bad',msg);q.classList.remove('wrong');void q.offsetWidth;q.classList.add('wrong');}
function good(q){state[q.dataset.qid]=1;save();markSolved(q,false);paint();}

function parseFactor(s){
  var SU='⁰¹²³⁴⁵⁶⁷⁸⁹';
  s=s.replace(/[⁰¹²³⁴-⁹]+/g,function(m){
    var r='';for(var i=0;i<m.length;i++) r+=SU.indexOf(m[i]);return '^'+r;});
  s=s.replace(/\s+/g,'');
  if(!s) return null;
  var parts=s.split(/[×xX*·.∙⋅]/), prod=1, bad=[];
  for(var i=0;i<parts.length;i++){
    var m=/^(\d+)(?:\^(\d+))?$/.exec(parts[i]); if(!m) return null;
    var b=+m[1], e=m[2]?+m[2]:1; if(e>60) return null;
    if(!isPrime(b)) bad.push(b);
    prod*=Math.pow(b,e);
  }
  return {prod:prod,bad:bad};
}
function check(q){
  if(!q.querySelector('input')) return;
  var kind=q.dataset.kind, v=q.querySelector('input').value, ans=q.dataset.ans;
  if(!v.trim()) return miss(q,'Type your answer first.');
  if(kind==='num'){
    var t=v.replace(/[\s   ]/g,'').replace(MINUS,'-');
    if(!/^-?\d+$/.test(t)) return miss(q,'Type a whole number, like 12.');
    return +t===+ans ? good(q) : miss(q,'Not quite. Try again, or open the hint.');
  }
  if(kind==='set'){
    var want=JSON.parse(ans), got=[];
    (v.match(/\d+/g)||[]).forEach(function(x){x=+x; if(got.indexOf(x)<0) got.push(x);});
    for(var i=0;i<got.length;i++) if(want.indexOf(got[i])<0) return miss(q,got[i]+' does not belong in the list.');
    if(got.length<want.length) return miss(q,'Not all of them yet: you have '+got.length+' of '+want.length+'.');
    return good(q);
  }
  if(kind==='text'){
    var alts=JSON.parse(ans), w=v.trim().toLowerCase().replace(/\s+/g,' ');
    return alts.indexOf(w)>=0 ? good(q) : miss(q,'Not quite. Try again, or open the hint.');
  }
  if(kind==='factor'){
    var p=parseFactor(v), n=+ans;
    if(!p) return miss(q,'Write it like 2 '+X+' 2 '+X+' 3, or 2^2 '+X+' 3.');
    if(p.prod!==n) return miss(q,'That multiplies to '+fmt(p.prod)+', not '+fmt(n)+'.');
    if(p.bad.length) return miss(q,'That does make '+fmt(n)+', but '+p.bad[0]+' is not prime. Break it further.');
    return good(q);
  }
}
qs.forEach(function(q){
  var inp=q.querySelector('input'), chk=q.querySelector('.chk');
  if(chk) chk.onclick=function(){check(q);};
  if(inp) inp.onkeydown=function(e){if(e.key==='Enter'){e.preventDefault();check(q);}};
  [].forEach.call(q.querySelectorAll('.opt'),function(b){b.onclick=function(){
    if(q.classList.contains('solved')) return;
    if(b.dataset.i===q.dataset.ok) good(q); else {b.classList.add('no');miss(q,'Not that one. Try again.');}
  };});
  var hb=q.querySelector('.hintb'), hd=q.querySelector('.hint');
  if(hb) hb.onclick=function(){hd.hidden=!hd.hidden;hb.textContent=hd.hidden?'Hint':'Hide hint';};
  var sb=q.querySelector('.solb'), sd=q.querySelector('.sol');
  if(sb) sb.onclick=function(){sd.hidden=!sd.hidden;sb.textContent=sd.hidden?'Show solution':'Hide solution';};
  if(state[q.dataset.qid]) markSolved(q,true);
});
document.getElementById('reset').onclick=function(){
  if(confirm('Clear your answers on this page?')){state={};save();location.reload();}
};
paint();

var links=[].slice.call(document.querySelectorAll('#nav a[href^="#"]'));
var map={}; links.forEach(function(a){
  var el=document.getElementById(a.getAttribute('href').slice(1)); if(el)map[el.id]=a;});
var obs=new IntersectionObserver(function(es){
  es.forEach(function(e){
    if(e.isIntersecting){
      links.forEach(function(a){a.classList.remove('on')});
      if(map[e.target.id])map[e.target.id].classList.add('on');
    }});
},{rootMargin:'0px 0px -75% 0px'});
Object.keys(map).forEach(function(id){obs.observe(document.getElementById(id))});

function stepper(label,name,min,max,v){
  return '<label class="st"><span>'+label+'</span>'+
    '<button type="button" data-step="-1" aria-label="Less">'+MINUS+'</button>'+
    '<input type="number" name="'+name+'" min="'+min+'" max="'+max+'" value="'+v+'">'+
    '<button type="button" data-step="1" aria-label="More">+</button></label>';
}
function clampV(inp,v){var a=+inp.min,b=+inp.max;v=Math.round(+v);if(isNaN(v))v=a;return Math.max(a,Math.min(b,v));}
function val(el,name){var inp=el.querySelector('input[name="'+name+'"]');return clampV(inp,inp.value);}
function wire(el,cb){
  [].forEach.call(el.querySelectorAll('.st'),function(st){
    var inp=st.querySelector('input[type=number]'); if(!inp) return;
    [].forEach.call(st.querySelectorAll('button'),function(b){b.onclick=function(){
      inp.value=clampV(inp,(+inp.value||0)+(+b.dataset.step));cb();};});
    inp.addEventListener('input',function(){if(inp.value!=='')cb();});
    inp.addEventListener('change',function(){inp.value=clampV(inp,inp.value);cb();});
  });
}

var W={};

W.rect=function(el,o){
  el.innerHTML='<div class="wctl">'+stepper('Number','n',1,100,o.n||36)+'</div><div class="wout"></div><div class="rects"></div>';
  var out=el.querySelector('.wout'), box=el.querySelector('.rects');
  function draw(){
    var n=val(el,'n'), pairs=[], small=[], big=[], s='';
    for(var a=1;a*a<=n;a++) if(n%a===0){pairs.push([a,n/a]);small.push(a);if(a!==n/a)big.unshift(n/a);}
    var divs=small.concat(big);
    pairs.forEach(function(p){
      var r=p[0], c=p[1], z=Math.max(3,Math.min(14,Math.floor(260/c))), cells='';
      for(var i=0;i<r;i++) for(var j=0;j<c;j++)
        cells+='<rect x="'+(j*z)+'" y="'+(i*z)+'" width="'+(z-1)+'" height="'+(z-1)+'" rx="1"/>';
      s+='<figure class="rc'+(r===c?' sq':'')+'"><svg width="'+(c*z)+'" height="'+(r*z)+'" aria-hidden="true">'+
        cells+'</svg><figcaption>'+r+' '+X+' '+c+'</figcaption></figure>';
    });
    box.innerHTML=s;
    var last=pairs[pairs.length-1];
    var t='<b>'+n+'</b> has <b>'+plural(divs.length,'divisor')+'</b>: '+divs.join(', ')+'.';
    if(n===1) t+=' 1 is special: it has only one divisor, so it is not prime.';
    else if(divs.length===2) t+=' Only one rectangle, 1 '+X+' '+n+', so '+n+' is <b>prime</b>.';
    else if(last[0]===last[1]) t+=' '+last[0]+' '+X+' '+last[0]+' is a square, so the number of divisors is odd.';
    out.innerHTML=t;
  }
  wire(el,draw); draw();
};

W.sieve=function(el,o){
  var N=100, by=[], pr=[], g='';
  for(var k=1;k<=N;k++) g+='<button type="button" class="sv" data-k="'+k+'">'+k+'</button>';
  el.innerHTML='<div class="sieve">'+g+'</div><div class="wout" aria-live="polite"></div>'+
    '<div class="wctl" style="margin-top:10px"><button type="button" class="again">Start again</button>'+
    '<button type="button" class="all">Finish for me</button></div>';
  var cells=el.querySelectorAll('.sv'), out=el.querySelector('.wout');
  function col(p){var i=[2,3,5,7].indexOf(p);return i<0?'c5':'c'+(i+1);}
  function nextFree(){for(var k=2;k<=N;k++) if(!by[k]&&!pr[k]) return k; return 0;}
  function count(){var c=0;for(var k=2;k<=N;k++) if(pr[k]) c++; return c;}
  function circle(p){pr[p]=1;var c=0;for(var m=2*p;m<=N;m+=p) if(!by[m]){by[m]=p;c++;} return c;}
  function paintS(){
    for(var k=1;k<=N;k++){
      var c='sv'; if(k===1) c+=' one'; if(pr[k]) c+=' pr '+col(k); if(by[k]) c+=' x '+col(by[k]);
      cells[k-1].className=c;
    }
  }
  function reset(){by=[];pr=[];paintS();out.innerHTML='Click <b>2</b> to begin. It is prime, so circle it, and every other multiple of 2 gets crossed out.';}
  function click(k){
    if(k===1){out.innerHTML='1 is not prime: it has only one divisor.';return;}
    if(by[k]){out.innerHTML='<b>'+k+'</b> is crossed out: '+k+' = '+by[k]+' '+X+' '+(k/by[k])+'.';return;}
    if(pr[k]){out.innerHTML='<b>'+k+'</b> is already circled: it is prime.';return;}
    var nx=nextFree();
    if(k!==nx){out.innerHTML='Always take the <b>smallest</b> number that is not crossed out yet. That is <b>'+nx+'</b>.';return;}
    var c=circle(k); paintS();
    var t='<b>'+k+'</b> is prime. ';
    t+=c?'Crossing out its multiples removed '+plural(c,'more number')+'.':'All its multiples were already crossed out.';
    var n2=nextFree();
    if(!n2) t+=' Done: there are <b>'+count()+'</b> primes up to 100.';
    else if(n2*n2>N) t+=' The next free number is '+n2+', and '+n2+' '+X+' '+n2+' = '+(n2*n2)+' is more than 100, so <b>every number left is prime</b>. Press “Finish for me”.';
    else t+=' Next: <b>'+n2+'</b>.';
    out.innerHTML=t;
  }
  [].forEach.call(cells,function(b){b.onclick=function(){click(+b.dataset.k);};});
  el.querySelector('.again').onclick=reset;
  el.querySelector('.all').onclick=function(){
    for(var k=2;k<=N;k++) if(!by[k]&&!pr[k]) circle(k);
    paintS(); out.innerHTML='Done: the <b>'+count()+'</b> circled numbers are the primes up to 100.';
  };
  reset();
};

W.factor=function(el,o){
  el.innerHTML='<div class="wctl">'+stepper('Number','n',2,99999,o.n||360)+'</div>'+
    '<div class="fwrap"><table class="ladder"></table><div class="wout"></div></div>';
  function draw(){
    var n=val(el,'n'), m=n, rows='', ps=[], pw={};
    function add(p){rows+='<tr><td>'+fmt(m)+'</td><td>'+p+'</td></tr>';if(!pw[p]){pw[p]=0;ps.push(p);}pw[p]++;}
    for(var p=2;p*p<=m;p++) while(m%p===0){add(p);m/=p;}
    if(m>1){add(m);m=1;}
    rows+='<tr><td>1</td><td></td></tr>';
    el.querySelector('.ladder').innerHTML=rows;
    var prod=ps.map(function(p){return pw[p]>1?p+sup(pw[p]):String(p);}).join(' '+X+' ');
    var c=1, parts=ps.map(function(p){c*=pw[p]+1;return '('+pw[p]+' + 1)';});
    var t='<b>'+fmt(n)+' = '+prod+'</b>';
    if(ps.length===1&&pw[ps[0]]===1) t+='<br>'+fmt(n)+' is prime: it cannot be broken any further.';
    t+='<br>Number of divisors: '+parts.join(' '+X+' ')+' = <b>'+c+'</b>';
    el.querySelector('.wout').innerHTML=t;
  }
  wire(el,draw); draw();
};

W.euclid=function(el,o){
  el.innerHTML='<div class="wctl">'+stepper('First','a',1,999999,o.a||48)+stepper('Second','b',1,999999,o.b||36)+
    '<button type="button" class="nx">Next step</button><button type="button" class="al">All steps</button></div>'+
    '<div class="esteps"></div><div class="wout"></div>';
  var steps=[], shown=0, A=0, B=0;
  function build(){
    var a=val(el,'a'), b=val(el,'b'); if(a<b){var t=a;a=b;b=t;} A=a;B=b;steps=[];
    while(b>0){steps.push([a,Math.floor(a/b),b,a%b]);var r=a%b;a=b;b=r;}
    shown=0; show();
  }
  function show(){
    var h='';
    for(var i=0;i<shown;i++){var s=steps[i];
      h+='<div'+(i===steps.length-1?' class="last"':'')+'>'+fmt(s[0])+' = '+s[1]+' '+X+' '+fmt(s[2])+' + '+fmt(s[3])+'</div>';}
    el.querySelector('.esteps').innerHTML=h;
    var out=el.querySelector('.wout');
    if(shown<steps.length)
      out.innerHTML=shown?'Now divide '+fmt(steps[shown][0])+' by '+fmt(steps[shown][2])+'…'
        :'Divide the larger number by the smaller one and keep the remainder. Press “Next step”.';
    else{var g=steps[steps.length-1][2];
      out.innerHTML='The remainder is 0, so <b>gcd('+fmt(A)+', '+fmt(B)+') = '+fmt(g)+'</b>.<br>'+
        'And lcm = '+fmt(A)+' '+X+' '+fmt(B)+' '+DIV+' '+fmt(g)+' = <b>'+fmt(A/g*B)+'</b>.';}
  }
  el.querySelector('.nx').onclick=function(){if(shown<steps.length){shown++;show();}};
  el.querySelector('.al').onclick=function(){shown=steps.length;show();};
  wire(el,build); build();
};

W.clock=function(el,o){
  el.innerHTML='<div class="wctl">'+stepper('Divide by','m',2,12,o.m||12)+stepper('Number','n',0,999,o.n||15)+
    '</div><div class="clock"></div><div class="wout"></div>';
  function draw(){
    var m=val(el,'m'), n=val(el,'n'), r=n%m, q=(n-r)/m, cx=120, cy=120, R=88, s='';
    function ang(i){return (-90+360*i/m)*Math.PI/180;}
    s+='<circle class="ring" cx="'+cx+'" cy="'+cy+'" r="'+R+'"/>';
    s+='<line class="hand" x1="'+cx+'" y1="'+cy+'" x2="'+(cx+(R-24)*Math.cos(ang(r))).toFixed(1)+
      '" y2="'+(cy+(R-24)*Math.sin(ang(r))).toFixed(1)+'"/><circle class="hub" cx="'+cx+'" cy="'+cy+'" r="5"/>';
    for(var i=0;i<m;i++){
      var x=(cx+R*Math.cos(ang(i))).toFixed(1), y=(cy+R*Math.sin(ang(i))).toFixed(1), on=i===r?' on':'';
      s+='<circle class="cp'+on+'" cx="'+x+'" cy="'+y+'" r="15"/><text class="cpt'+on+'" x="'+x+'" y="'+y+'">'+i+'</text>';
    }
    el.querySelector('.clock').innerHTML='<svg viewBox="0 0 240 240" width="240" height="240" role="img" aria-label="A circle with '+m+' positions; the hand points at '+r+'">'+s+'</svg>';
    var t='<b>'+n+' = '+m+' '+X+' '+q+' + '+r+'</b><br>';
    t+=q===0?'Start at 0 and take '+plural(n,'step')+'.'
      :'Start at 0. '+plural(n,'step')+' go round '+plural(q,'full time')+' ('+(q*m)+' steps), then '+r+' more.';
    t+=' The remainder is <b>'+r+'</b>.';
    el.querySelector('.wout').innerHTML=t;
  }
  wire(el,draw); draw();
};

W.base=function(el,o){
  var V=[128,64,32,16,8,4,2,1], bits=[];
  el.innerHTML='<div class="lamps">'+V.map(function(v,i){
    return '<button type="button" class="lamp" data-i="'+i+'" aria-label="Place worth '+v+'"><b>0</b><small>'+v+'</small></button>';}).join('')+
    '</div><div class="wctl" style="margin-top:12px">'+stepper('Number','n',0,255,o.n||13)+'</div><div class="wout"></div>';
  var lamps=el.querySelectorAll('.lamp'), inp=el.querySelector('input[name=n]');
  function fromN(n){for(var i=0;i<8;i++) bits[i]=(n&V[i])?1:0;}
  function draw(){
    var n=0, used=[];
    for(var i=0;i<8;i++){lamps[i].classList.toggle('on',!!bits[i]);lamps[i].querySelector('b').textContent=bits[i];
      if(bits[i]){n+=V[i];used.push(V[i]);}}
    var bin=bits.join('').replace(/^0+(?=.)/,'');
    el.querySelector('.wout').innerHTML='In binary <b>'+bin+'</b>'+(used.length>1?' = '+used.join(' + '):'')+' = <b>'+n+'</b> in base 10.';
    return n;
  }
  [].forEach.call(lamps,function(l){l.onclick=function(){var i=+l.dataset.i;bits[i]=1-bits[i];inp.value=draw();};});
  wire(el,function(){fromN(val(el,'n'));draw();});
  fromN(val(el,'n')); draw();
};

W.outfits=function(el,o){
  var SH=[['red','#d64541'],['blue','#3a7bd5'],['green','#3fa34d'],['yellow','#f2c230']];
  var JE=[['navy','#1f2f5c'],['black','#222'],['grey','#9a9a9a']];
  var CA=[['white','#f4f4f4'],['orange','#f08a24'],['pink','#e86aa6']];
  el.innerHTML='<div class="wctl">'+stepper('T-shirts','s',1,4,o.s||3)+stepper('Jeans','j',1,3,o.j||2)+
    stepper('Caps','c',1,3,o.c||1)+'</div><div class="outs"></div><div class="wout"></div>';
  function sw(x){return '<i class="sw" style="background:'+x[1]+'" title="'+x[0]+'"></i>';}
  function draw(){
    var s=val(el,'s'), j=val(el,'j'), c=val(el,'c'), h='', n=0;
    for(var a=0;a<s;a++){
      h+='<div class="orow"><span class="olab">'+sw(SH[a])+' '+SH[a][0]+' T-shirt</span>';
      for(var b=0;b<j;b++) for(var d=0;d<c;d++){n++;
        h+='<span class="ochip">'+sw(SH[a])+sw(JE[b])+sw(CA[d])+'<span>'+JE[b][0]+' jeans, '+CA[d][0]+' cap</span></span>';}
      h+='</div>';
    }
    el.querySelector('.outs').innerHTML=h;
    el.querySelector('.wout').innerHTML='Each T-shirt row holds '+plural(j*c,'outfit')+'. '+
      'In total <b>'+s+' '+X+' '+j+' '+X+' '+c+' = '+n+'</b> outfits.';
  }
  wire(el,draw); draw();
};

W.perm=function(el,o){
  el.innerHTML='<div class="wctl"><label class="st"><span>Letters</span><input type="text" name="w" maxlength="6" '+
    'value="'+(o.start||'ABC')+'" style="width:120px;text-transform:uppercase" autocomplete="off" spellcheck="false"></label>'+
    '<span class="muted">up to 6 letters</span></div><div class="wout"></div><div class="chips"></div>';
  var inp=el.querySelector('input[name=w]'), out=el.querySelector('.wout'), box=el.querySelector('.chips');
  function perms(cnt,keys,len,pre,acc){
    if(pre.length===len){acc.push(pre);return;}
    for(var i=0;i<keys.length;i++){var k=keys[i];if(cnt[k]){cnt[k]--;perms(cnt,keys,len,pre+k,acc);cnt[k]++;}}
  }
  function draw(){
    var w=inp.value.toUpperCase().replace(/[^\p{L}]/gu,'').slice(0,6);
    if(!w){out.innerHTML='Type some letters.';box.innerHTML='';return;}
    var cnt={}, keys=[];
    for(var i=0;i<w.length;i++){var ch=w[i];if(!cnt[ch]){cnt[ch]=0;keys.push(ch);}cnt[ch]++;}
    keys.sort();
    var acc=[]; perms(cnt,keys,w.length,'',acc);
    var reps=keys.filter(function(k){return cnt[k]>1;}), L=w.length, f;
    if(reps.length){
      var d=reps.reduce(function(p,k){return p*fact(cnt[k]);},1);
      f=L+'! '+DIV+' ('+reps.map(function(k){return cnt[k]+'!';}).join(' '+X+' ')+') = '+fmt(fact(L))+' '+DIV+' '+d+' = '+fmt(acc.length);
      f+='. Repeated letters: '+reps.map(function(k){return k+' '+X+' '+cnt[k];}).join(', ');
    }else{
      var seq=[];for(var j=1;j<=L;j++)seq.push(j);
      f=L+'! = '+(L>1?seq.join(' '+X+' ')+' = ':'')+fmt(acc.length);
    }
    out.innerHTML='<b>'+fmt(acc.length)+'</b> different '+(acc.length===1?'order':'orders')+': '+f+'.';
    box.innerHTML=acc.map(function(x){return '<span class="chip">'+x+'</span>';}).join('');
  }
  inp.addEventListener('input',draw); draw();
};

W.pascal=function(el,o){
  el.innerHTML='<div class="wctl">'+stepper('Last row','r',2,12,o.r||6)+'</div><div class="pas"><div class="pas-in"></div></div><div class="wout"></div>';
  var pas=el.querySelector('.pas-in'), out=el.querySelector('.wout'), sel=null;
  function cell(n,k){return pas.querySelector('.pc[data-n="'+n+'"][data-k="'+k+'"]');}
  function pick(n,k){
    sel=[n,k];
    [].forEach.call(pas.querySelectorAll('.pc'),function(b){b.classList.remove('on','par');});
    cell(n,k).classList.add('on');
    var t='<b>C('+n+', '+k+') = '+choose(n,k)+'</b>: the number of ways to choose '+plural(k,'thing')+' from '+n+'.';
    if(k>0&&k<n){cell(n-1,k-1).classList.add('par');cell(n-1,k).classList.add('par');
      t+=' It is '+choose(n-1,k-1)+' + '+choose(n-1,k)+', the two numbers above it.';}
    else t+=k===0?' There is exactly one way to choose nothing.':' There is exactly one way to choose all of them.';
    out.innerHTML=t;
  }
  function draw(){
    var R=val(el,'r'), h='';
    for(var n=0;n<=R;n++){h+='<div class="prow">';
      for(var k=0;k<=n;k++) h+='<button type="button" class="pc" data-n="'+n+'" data-k="'+k+'">'+choose(n,k)+'</button>';
      h+='</div>';}
    pas.innerHTML=h;
    [].forEach.call(pas.querySelectorAll('.pc'),function(b){b.onclick=function(){pick(+b.dataset.n,+b.dataset.k);};});
    if(sel&&sel[0]<=R) pick(sel[0],sel[1]);
    else{sel=null;out.innerHTML='Row 0 is the single 1 at the top. Click any number to see where it comes from.';}
  }
  wire(el,draw); draw();
};

W.venn=function(el,o){
  el.innerHTML='<div class="wctl">'+stepper('From 1 to','N',10,1000,o.N||30)+stepper('Divide by','a',2,20,o.a||2)+
    stepper('or by','b',2,20,o.b||3)+'</div><div class="venn"></div><div class="wout"></div>';
  function draw(){
    var N=val(el,'N'), a=val(el,'a'), b=val(el,'b'), L=a/gcd(a,b)*b;
    var A=Math.floor(N/a), B=Math.floor(N/b), AB=Math.floor(N/L), U=A+B-AB;
    var s='<rect class="vbox" x="4" y="4" width="352" height="196" rx="10"/>'+
      '<circle class="vc a" cx="140" cy="108" r="74"/><circle class="vc b" cx="220" cy="108" r="74"/>'+
      '<text class="vl a" x="110" y="24">divide by '+a+'</text><text class="vl b" x="250" y="24">divide by '+b+'</text>'+
      '<text class="vt" x="104" y="110">'+(A-AB)+'</text><text class="vt" x="180" y="110">'+AB+'</text>'+
      '<text class="vt" x="256" y="110">'+(B-AB)+'</text><text class="vn" x="346" y="192">neither: '+(N-U)+'</text>';
    el.querySelector('.venn').innerHTML='<svg viewBox="0 0 360 204" width="360" height="204" role="img" aria-label="Two overlapping circles">'+s+'</svg>';
    var t=a===b?'Pick two different numbers to see an overlap. ':'';
    t+='Multiples of '+a+': <b>'+A+'</b>. Multiples of '+b+': <b>'+B+'</b>. In both lists (multiples of '+L+' = lcm('+a+', '+b+')): <b>'+AB+'</b>.<br>'+
      a+' or '+b+': '+A+' + '+B+' '+MINUS+' '+AB+' = <b>'+U+'</b>. Neither: '+N+' '+MINUS+' '+U+' = <b>'+(N-U)+'</b>.';
    el.querySelector('.wout').innerHTML=t;
  }
  wire(el,draw); draw();
};

W.grid=function(el,o){
  el.innerHTML='<div class="wctl">'+stepper('Width','w',1,6,o.w||3)+stepper('Height','h',1,6,o.h||2)+
    '<button type="button" class="rt">Draw a route</button></div><div class="gridw"></div><div class="wout"></div>';
  var sel=null, route=null, lastW=0, lastH=0;
  function draw(){
    var w=val(el,'w'), h=val(el,'h'), S=52, M=24, s='';
    if(w!==lastW||h!==lastH){sel=null;route=null;lastW=w;lastH=h;}
    function X0(i){return M+i*S;} function Y0(j){return M+(h-j)*S;}
    for(var i=0;i<=w;i++) s+='<line class="gl" x1="'+X0(i)+'" y1="'+Y0(0)+'" x2="'+X0(i)+'" y2="'+Y0(h)+'"/>';
    for(var j=0;j<=h;j++) s+='<line class="gl" x1="'+X0(0)+'" y1="'+Y0(j)+'" x2="'+X0(w)+'" y2="'+Y0(j)+'"/>';
    if(route){var pts=[],x=0,y=0;pts.push(X0(0)+','+Y0(0));
      route.forEach(function(st){if(st==='R')x++;else y++;pts.push(X0(x)+','+Y0(y));});
      s+='<polyline class="route" points="'+pts.join(' ')+'"/>';}
    for(j=0;j<=h;j++) for(i=0;i<=w;i++){
      var c='';
      if(sel){if(sel[0]===i&&sel[1]===j)c=' on';else if((sel[0]-1===i&&sel[1]===j)||(sel[0]===i&&sel[1]-1===j))c=' par';}
      var e=(i===0&&j===0)||(i===w&&j===h)?' end':'';
      s+='<circle class="gp'+e+c+'" data-i="'+i+'" data-j="'+j+'" cx="'+X0(i)+'" cy="'+Y0(j)+'" r="15"/>'+
        '<text class="gt'+c+'" x="'+X0(i)+'" y="'+Y0(j)+'">'+choose(i+j,i)+'</text>';
    }
    var Wd=w*S+2*M, Hd=h*S+2*M;
    el.querySelector('.gridw').innerHTML='<svg viewBox="0 0 '+Wd+' '+Hd+'" width="'+Wd+'" height="'+Hd+'" role="img" aria-label="Grid of routes">'+s+'</svg>';
    [].forEach.call(el.querySelectorAll('.gp'),function(p){p.onclick=function(){sel=[+p.dataset.i,+p.dataset.j];draw();};});
    var t;
    if(!sel) t='From the bottom-left corner to the top-right corner: <b>'+choose(w+h,h)+'</b> routes = C('+(w+h)+', '+h+'). Click any corner to see its sum.';
    else{var si=sel[0], sj=sel[1], v=choose(si+sj,si);
      if(si===0&&sj===0) t='This is the start: there is <b>1</b> way to be here (do not move).';
      else if(si===0||sj===0) t='On the edge there is only <b>1</b> route: straight along it.';
      else t='<b>'+v+'</b> = '+choose(si-1+sj,si-1)+' (from the left) + '+choose(si+sj-1,si)+' (from below).';}
    el.querySelector('.wout').innerHTML=t;
  }
  el.querySelector('.rt').onclick=function(){
    var w=val(el,'w'), h=val(el,'h'), r=[], i;
    for(i=0;i<w;i++) r.push('R'); for(i=0;i<h;i++) r.push('U');
    for(i=r.length-1;i>0;i--){var k=Math.floor(Math.random()*(i+1)), t=r[i];r[i]=r[k];r[k]=t;}
    lastW=w; lastH=h; route=r; draw();
  };
  wire(el,draw); draw();
};

W.share=function(el,o){
  el.innerHTML='<div class="wctl">'+stepper('Sweets','n',2,12,o.n||7)+'<span class="muted">click the gaps to put dividers in</span></div>'+
    '<div class="sweets"></div><div class="wout"></div>';
  var cut={}; (o.cuts||[]).forEach(function(g){cut[g]=1;});
  var box=el.querySelector('.sweets');
  function draw(){
    var n=val(el,'n'), h='', parts=[], cur=0, child=0;
    Object.keys(cut).forEach(function(g){if(+g>=n) delete cut[g];});
    for(var i=1;i<=n;i++){
      h+='<span class="sweet c'+(child%5+1)+'"></span>'; cur++;
      if(i<n){if(cut[i]){parts.push(cur);cur=0;child++;}
        h+='<button type="button" class="gap'+(cut[i]?' on':'')+'" data-g="'+i+'" aria-label="Gap after sweet '+i+'"></button>';}
    }
    parts.push(cur);
    box.innerHTML=h;
    [].forEach.call(box.querySelectorAll('.gap'),function(b){b.onclick=function(){var g=+b.dataset.g;if(cut[g])delete cut[g];else cut[g]=1;draw();};});
    var d=parts.length-1;
    el.querySelector('.wout').innerHTML=(d?plural(parts.length,'child','children')+' get '+parts.join(' + ')+' = '+n+'.':'No dividers: one child gets all '+n+'.')+
      '<br>'+plural(d,'divider')+' in '+(n-1)+' gaps: C('+(n-1)+', '+d+') = <b>'+choose(n-1,d)+'</b> ways to share '+n+' sweets among '+
      plural(d+1,'child','children')+', everyone getting at least one.';
  }
  wire(el,draw); draw();
};

[].forEach.call(document.querySelectorAll('.widget[data-w]'),function(el){
  var f=W[el.dataset.w], body=el.querySelector('.wbody');
  if(f) f(body,JSON.parse(el.dataset.o||'{}'));
});
"""

_BOOT_AT = JS.index("[].forEach.call(document.querySelectorAll('.widget[data-w]')")
JS_MAIN, JS_BOOT = JS[:_BOOT_AT], JS[_BOOT_AT:]

CODE_CSS = r"""
:root{--code-ink:#2d2a26;--kw:#8a4b1f;--str:#3f6b3f;--com:#9a948c;--num:#2f5c8a;--pre:#7a5ea8;
  --cur:#fbefc2;--cur-mark:#c98a00;--bp:#e51400;--bp-ink:#fff}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){--code-ink:#ddd8d1;--kw:#e0a06a;--str:#9ac48a;--com:#7b757f;--num:#84b4dd;
    --pre:#c0a2e8;--cur:#3b3319;--cur-mark:#f2c94c;--bp:#f14c4c;--bp-ink:#1e1d22}
}
:root[data-theme="dark"]{--code-ink:#ddd8d1;--kw:#e0a06a;--str:#9ac48a;--com:#7b757f;--num:#84b4dd;
  --pre:#c0a2e8;--cur:#3b3319;--cur-mark:#f2c94c;--bp:#f14c4c;--bp-ink:#1e1d22}
code,pre,kbd{font-family:"JetBrains Mono",Consolas,"SF Mono",Menlo,monospace}
code{background:var(--m-bg);padding:1px 5px;border-radius:4px;font-size:.86em;color:var(--code-ink);
  border:1px solid var(--line)}
pre{background:var(--m-bg);border:1px solid var(--line);border-left:3px solid var(--accent);border-radius:7px;
  padding:12px 15px;overflow-x:auto;font-size:13px;line-height:1.55;margin:14px 0;color:var(--code-ink)}
pre code{background:none;border:none;padding:0;font-size:inherit}
kbd{font-size:.82em;border:1px solid var(--line);border-bottom-width:2px;border-radius:4px;padding:0 5px;
  background:var(--panel)}
.kw{color:var(--kw);font-weight:600}.str{color:var(--str)}.com{color:var(--com);font-style:italic}
.num{color:var(--num)}.pp{color:var(--pre)}
.bcode{margin-top:10px;border:1px solid var(--line);border-radius:7px;background:var(--m-bg);padding:6px 0;
  overflow-x:auto}
button.bl{display:flex;width:100%;min-width:max-content;text-align:left;border:none;border-radius:0;
  background:none;padding:0 14px 0 0;font:13px/1.65 "JetBrains Mono",Consolas,monospace;color:var(--code-ink)}
button.bl:hover{background:var(--accent-soft);color:var(--code-ink)}
.bl .ln{flex:0 0 40px;text-align:right;padding-right:14px;color:var(--muted);user-select:none}
.bl code,.dl code{background:none;border:none;padding:0;font-size:inherit;white-space:pre;color:inherit}
button.bl.no{background:var(--bad-soft)}
.bl.no .ln{color:var(--bad);font-weight:700}
button.bl.yes{background:var(--ok-soft)}
.bl.yes .ln{color:var(--ok);font-weight:700}
.dbg{outline:none}
.dbg:focus-visible{outline:2px solid var(--accent);outline-offset:4px;border-radius:6px}
.dtool{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:8px}
.dtool button{display:inline-flex;align-items:center;gap:6px;padding:4px 9px}
.dtool .ic{font-size:14px;line-height:1;width:14px;text-align:center}
.dtool .ic.go{color:var(--c2)}.dtool .ic.red{color:var(--c4)}
.dtool button kbd{font-size:10.5px;color:var(--muted)}
.dtool button:disabled{opacity:.42;cursor:default}
.dtool button:disabled:hover{border-color:var(--line);color:var(--ink)}
.dstat{margin:0 0 8px;padding:6px 11px;border-radius:6px;background:var(--accent-soft)}
.dstat.err{background:var(--bad-soft);color:var(--bad);font-weight:600}
.dstat.end{background:var(--ok-soft);color:var(--ok)}
.dmain{display:grid;grid-template-columns:minmax(0,1fr) 248px;gap:10px;align-items:start}
@media(max-width:760px){.dmain{grid-template-columns:minmax(0,1fr)}}
.dcode{border:1px solid var(--line);border-radius:7px;background:var(--m-bg);padding:6px 0;overflow-x:auto}
.dl{display:flex;align-items:center;min-width:max-content;font:13px/1.7 "JetBrains Mono",Consolas,monospace;
  color:var(--code-ink);padding-right:14px}
.dl .gut{flex:0 0 22px;align-self:stretch;position:relative;cursor:pointer}
.dl .gut::before{content:"";position:absolute;left:6px;top:50%;width:10px;height:10px;margin-top:-5px;
  border-radius:50%;background:var(--bp);opacity:0}
.dl .gut:hover::before{opacity:.35}
.dl.bp .gut::before{opacity:1}
.dl.bp.off .gut::before{background:var(--muted);opacity:.7}
.dl.bp.cnd .gut::before{background:linear-gradient(var(--bp) 0 30%,var(--bp-ink) 30% 42%,var(--bp) 42% 58%,
  var(--bp-ink) 58% 70%,var(--bp) 70%)}
.dl.cur .gut::after{content:"";position:absolute;left:3px;top:50%;margin-top:-6px;border:6px solid transparent;
  border-left:10px solid var(--cur-mark)}
.dl .lno{flex:0 0 30px;text-align:right;padding-right:14px;color:var(--muted);user-select:none}
.dl.cursor .lno{color:var(--accent);font-weight:700}
.dl.cur{background:var(--cur)}
.dl.cur .lno{color:var(--ink);font-weight:700}
.dl.crash{background:var(--bad-soft)}
.dl .id{cursor:help}
.dside{display:flex;flex-direction:column;gap:8px;min-width:0}
.dp{border:1px solid var(--line);border-radius:7px;overflow:hidden;background:var(--panel)}
.dp h4,.dterm h4{margin:0;padding:3px 9px;font:700 10.5px/1.7 system-ui,sans-serif;letter-spacing:.08em;
  text-transform:uppercase;color:var(--muted);background:var(--accent-soft)}
.dp .db{padding:5px 9px 6px;font:12.5px/1.6 "JetBrains Mono",Consolas,monospace;max-height:190px;overflow:auto}
.dv,.dw{display:flex;gap:6px;align-items:baseline}
.dv .k,.dw .k{color:var(--c3)}
.dv .v,.dw .v{color:var(--ink);word-break:break-all}
.dv.chg .v{color:var(--accent);font-weight:700}
.dw .er{color:var(--bad);font-style:italic;font-family:system-ui,sans-serif;font-size:12px}
.dw button{margin-left:auto;border:none;padding:0 3px;background:none;color:var(--muted);font-size:13px}
.dadd,.dbr input{font:12px "JetBrains Mono",Consolas,monospace;border:1px solid var(--line);border-radius:5px;
  background:var(--bg);color:var(--ink);padding:3px 6px}
.dadd{width:100%;margin-top:5px;border-style:dashed}
.dbr{display:flex;gap:6px;align-items:center;margin:2px 0}
.dbr input[type=text]{flex:1 1 60px;min-width:0}
.dbr input[type=checkbox]{accent-color:var(--bp);margin:0}
.dsm{color:var(--muted);font:12px/1.5 system-ui,sans-serif}
.dterm{margin-top:10px;border:1px solid var(--line);border-radius:7px;overflow:hidden}
.dterm pre{margin:0;border:none;border-radius:0;min-height:36px;max-height:170px;background:var(--panel);
  padding:7px 11px}
.dtrace{margin-top:10px;max-height:300px;overflow:auto;border:1px solid var(--line);border-radius:7px}
.dtrace table{margin:0;font-size:13px}
.dtrace th{position:sticky;top:0;background:var(--panel)}
.dtrace td{font-family:"JetBrains Mono",Consolas,monospace;padding:4px 10px}
.dtrace td.nt{font-family:system-ui,sans-serif;color:var(--muted)}
.dtrace tr.now td{background:var(--cur)}
.dtrace td.chg{color:var(--accent);font-weight:700}
.dfw{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:600px){.dfw{grid-template-columns:1fr}}
.dfw label{display:flex;flex-direction:column;gap:4px;color:var(--muted);font-size:13px}
.dfw textarea{font:13px/1.5 "JetBrains Mono",Consolas,monospace;padding:6px 8px;border:1px solid var(--line);
  border-radius:6px;background:var(--bg);color:var(--ink);resize:vertical;min-height:84px}
.dfv{display:grid;grid-template-columns:auto 1fr;gap:2px 12px;margin-top:8px;font:13px/1.6 "JetBrains Mono",Consolas,monospace}
.dfv .lab{font:12px/1.9 system-ui,sans-serif;color:var(--muted)}
.dfv .sp{color:var(--muted);opacity:.75}
.dfv .bad{background:var(--bad-soft);color:var(--bad);outline:1px solid var(--bad);border-radius:2px}
"""

CODE_JS = r"""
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
[].forEach.call(document.querySelectorAll('pre code, .bl .src'),function(el){el.innerHTML=hl(el.textContent);});

[].forEach.call(document.querySelectorAll('.q[data-kind="bug"]'),function(q){
  var ok=JSON.parse(q.dataset.ok), ls=[].slice.call(q.querySelectorAll('.bl'));
  function mark(){ls.forEach(function(b){if(ok.indexOf(+b.dataset.ln)>=0) b.classList.add('yes');});}
  if(q.classList.contains('solved')) mark();
  ls.forEach(function(b){b.onclick=function(){
    if(q.classList.contains('solved')) return;
    if(ok.indexOf(+b.dataset.ln)>=0){mark();good(q);}
    else{b.classList.add('no');miss(q,'Line '+b.dataset.ln+' is fine. Look again.');}
  };});
});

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
    try{b.err='';return !!evalExpr(b.cond,scope(k));}catch(e){b.err=String(e);return true;}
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
    else{try{v='<span class="v">'+esc(fmtV(evalExpr(e,V)))+'</span>';}catch(x){v='<span class="er">'+esc(x)+'</span>';}}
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
    }else if(ended===1){out.textContent=o.final;status('The program has finished.'+(prev<0?' No breakpoint was hit, so it ran to the end.':''),'end');}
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

W.diff=function(el,o){
  el.innerHTML='<div class="dfw"><label>Expected output<textarea class="dfa" rows="4" spellcheck="false">'+esc(o.a||'')+
    '</textarea></label><label>Your output<textarea class="dfb" rows="4" spellcheck="false">'+esc(o.b||'')+
    '</textarea></label></div><div class="wout"></div><div class="dfv"></div>';
  var ta=el.querySelector('.dfa'), tb2=el.querySelector('.dfb'), wo=el.querySelector('.wout'), dv=el.querySelector('.dfv');
  function show(s,bad){
    var r='';
    for(var i=0;i<s.length;i++){
      var c=s[i]===' '?'<span class="sp">&middot;</span>':s[i]==='\t'?'<span class="sp">&rarr;</span>':esc(s[i]);
      r+=i===bad?'<span class="bad">'+c+'</span>':c;
    }
    if(bad>=s.length) r+='<span class="bad"><span class="sp">&para;</span></span>';
    return r||'<span class="sp">(empty line)</span>';
  }
  function draw(){
    var A=ta.value.replace(/\r/g,'').split('\n'), B=tb2.value.replace(/\r/g,'').split('\n'), i=0;
    while(i<A.length&&i<B.length&&A[i]===B[i]) i++;
    if(i===A.length&&i===B.length){wo.innerHTML='<b>Identical</b>: every character matches.';dv.innerHTML='';return;}
    if(i>=B.length){wo.innerHTML='Your output stops early: it has no line <b>'+(i+1)+'</b>.';dv.innerHTML='<span class="lab">expected</span><span>'+show(A[i],-1)+'</span>';return;}
    if(i>=A.length){wo.innerHTML='Your output has an extra line <b>'+(i+1)+'</b>.';dv.innerHTML='<span class="lab">yours</span><span>'+show(B[i],-1)+'</span>';return;}
    var a=A[i], b=B[i], j=0;
    while(j<a.length&&j<b.length&&a[j]===b[j]) j++;
    wo.innerHTML='Line <b>'+(i+1)+'</b> is different, from character <b>'+(j+1)+'</b>. Spaces are shown as &middot; and the end of a line as &para;.';
    dv.innerHTML='<span class="lab">expected</span><span>'+show(a,j)+'</span><span class="lab">yours</span><span>'+show(b,j)+'</span>';
  }
  ta.addEventListener('input',draw); tb2.addEventListener('input',draw); draw();
};
"""

HOME_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-8 9 8"/>'
            '<path d="M5 9.5V21h5v-6h4v6h5V9.5"/></svg>')


def lesson_titles():
    syl = json.loads((ROOT / "syllabus.json").read_text(encoding="utf-8"))
    return {l["slug"]: l for t in syl["tracks"] for l in t["lessons"]}


def q_block(sid, secno, idx, b):
    kind = b[0]
    num = "%d.%d" % (secno, idx)
    qid = "%s-%d" % (sid, idx)
    if kind == "bug":
        _, text, code, ok, hint, sol = b
        P = ['<div class="q" data-qid="%s" data-sec="%s" data-kind="bug" data-ok="%s">'
             % (qid, sid, attr(json.dumps(ok)))]
        P.append('<div class="qhead"><span class="qnum">%s</span><div class="qtext">%s</div></div>'
                 % (num, h(text)))
        P.append('<div class="bcode">' + ''.join(
            '<button type="button" class="bl" data-ln="%d" aria-label="Line %d"><span class="ln">%d</span>'
            '<code class="src">%s</code></button>' % (i, i, i, html.escape(line) or ' ')
            for i, line in enumerate(code.strip("\n").split("\n"), 1)) + '</div>')
        P.append('<div class="opts"><span class="muted">Click the line with the bug.</span>%s'
                 '<button type="button" class="solb">Show solution</button></div>'
                 % ('<button type="button" class="hintb">Hint</button>' if hint else ''))
        P.append('<div class="fb" aria-live="polite"></div>')
        if hint:
            P.append('<div class="hint" hidden><b>Hint.</b> %s</div>' % h(hint))
        P.append('<div class="sol" hidden><b>Solution.</b> %s</div>' % h(sol))
        P.append('</div>')
        return ''.join(P)
    if kind == "mc":
        _, text, opts, ok, sol = b
        hint = None
        data = 'data-kind="mc" data-ok="%d"' % ok
    else:
        _, text, ans, hint, sol = b
        if kind == "factor":
            qk, a_s, show, ph = "factor", str(ans), factor_show(ans), "e.g. 2^2 × 3"
        elif isinstance(ans, list):
            qk, a_s, show, ph = "set", json.dumps(ans), ", ".join(map(str, ans)), "e.g. 1, 2, 3"
        elif isinstance(ans, int):
            qk, a_s, show, ph = "num", str(ans), str(ans), "your answer"
        else:
            alts = [x.strip() for x in ans.split("|")]
            qk, a_s, show, ph = "text", json.dumps([x.lower() for x in alts]), alts[0], "your answer"
        data = 'data-kind="%s" data-ans="%s" data-show="%s"' % (qk, attr(a_s), attr(show))
    P = ['<div class="q%s" data-qid="%s" data-sec="%s" %s>'
         % (" mc" if kind == "mc" else "", qid, sid, data)]
    P.append('<div class="qhead"><span class="qnum">%s</span><div class="qtext">%s</div></div>'
             % (num, h(text)))
    if kind == "mc":
        P.append('<div class="opts">' + ''.join(
            '<button type="button" class="opt" data-i="%d">%s</button>' % (i, h(o))
            for i, o in enumerate(opts)) +
            '<button type="button" class="solb">Show solution</button></div>')
    else:
        im = "numeric" if qk == "num" else "text"
        P.append('<div class="qrow"><input type="text" inputmode="%s" autocomplete="off" spellcheck="false" '
                 'aria-label="Answer to question %s" placeholder="%s">'
                 '<button type="button" class="chk">Check</button>%s'
                 '<button type="button" class="solb">Show solution</button></div>'
                 % (im, num, attr(ph),
                    '<button type="button" class="hintb">Hint</button>' if hint else ''))
    P.append('<div class="fb" aria-live="polite"></div>')
    if hint:
        P.append('<div class="hint" hidden><b>Hint.</b> %s</div>' % h(hint))
    P.append('<div class="sol" hidden><b>Solution.</b> %s</div>' % h(sol))
    P.append('</div>')
    return ''.join(P)


def render(key, mods):
    M = mods[key]
    code_page = getattr(M, "CODE", False)
    CODE_INLINE[0] = code_page
    links_title = getattr(M, "LINKS_TITLE", "Next, in C++")
    lessons = lesson_titles()
    total = count_questions(M)
    P = []
    a = P.append
    a('<!DOCTYPE html>')
    a('<html lang="en"><head>')
    a('<meta charset="utf-8">')
    a('<meta name="viewport" content="width=device-width,initial-scale=1">')
    a('<title>%s</title>' % html.escape(M.TITLE))
    a('<style>%s</style>' % (CSS + CODE_CSS if code_page else CSS))
    a('</head><body>')
    a('<button id="themeBtn" title="Toggle light / dark">&#9681;</button>')
    a('<div class="wrap">')

    a('<nav id="nav"><a class="home" href="../index.html" title="All lessons">%sHome</a>' % HOME_SVG)
    a('<div class="brand">%s</div>' % html.escape(M.BRAND))
    a('<div class="grp">Sections</div>')
    for sid, title, _ in M.SECTIONS:
        a('<a href="#%s"><span class="sc" data-sc="%s"></span>%s</a>' % (sid, sid, html.escape(title)))
    others = [k for k in PAGES if k != key and PAGES[k] == PAGES[key]]
    if others:
        a('<div class="grp">%s</div>' % html.escape(getattr(M, "MORE", "More maths basics")))
        for k in others:
            a('<a href="%s.html">%s</a>' % (k, html.escape(mods[k].TITLE)))
    if M.CODE_LESSONS:
        a('<div class="grp">%s</div>' % html.escape(links_title))
        for slug, _ in M.CODE_LESSONS:
            l = lessons[slug]
            a('<a href="../%s/%s.html">Lesson %s &middot; %s</a>'
              % (slug, slug, l["num"], html.escape(l["title"])))
    a('</nav>')

    a('<main>')
    a('<header class="top"><h1>%s</h1><div class="sub">%s &middot; %d questions</div></header>'
      % (html.escape(M.TITLE), html.escape(M.SUBTITLE), total))
    a('<div id="bar"><strong id="cnt"></strong><div class="track"><div class="fill"></div></div>'
      '<button id="reset">Reset</button></div>')
    a('<p class="lead">%s</p>' % h(M.LEAD))

    for secno, (sid, title, blocks) in enumerate(M.SECTIONS, 1):
        a('<h2 id="%s">%s</h2>' % (sid, html.escape(title)))
        idx, prev_q = 0, False
        for b in blocks:
            kind = b[0]
            is_q = kind in QKINDS
            if is_q and not prev_q:
                a('<div class="yt">Your turn</div>')
            prev_q = is_q
            if is_q:
                idx += 1
                a(q_block(sid, secno, idx, b))
            elif kind == 'p':
                a('<p>%s</p>' % h(b[1]))
            elif kind == 'code':
                a('<pre><code>%s</code></pre>' % html.escape(b[1].strip("\n")))
            elif kind == 'h3':
                a('<h3>%s</h3>' % h(b[1]))
            elif kind == 'note':
                a('<div class="note">%s</div>' % h(b[1]))
            elif kind == 'list':
                a('<ul>' + ''.join('<li>%s</li>' % h(x) for x in b[1]) + '</ul>')
            elif kind == 'table':
                a('<div class="tblwrap"><table><thead><tr>' +
                  ''.join('<th>%s</th>' % html.escape(c) for c in b[1]) + '</tr></thead><tbody>' +
                  ''.join('<tr>' + ''.join('<td>%s</td>' % h(c) for c in row) + '</tr>' for row in b[2]) +
                  '</tbody></table></div>')
            elif kind == 'widget':
                opts = b[3] if len(b) > 3 else {}
                a('<div class="widget" data-w="%s" data-o="%s"><div class="wcap"><span class="wtag">Try it</span>%s</div>'
                  '<div class="wbody"></div></div>' % (b[1], attr(json.dumps(opts)), h(b[2])))
            else:
                raise ValueError("unknown block %r in %s" % (kind, sid))

    if M.CODE_LESSONS:
        a('<div class="next"><b>%s.</b> %s<ul>'
          % (html.escape(links_title), h(getattr(M, "LINKS_INTRO", "The same ideas, turned into programs:"))))
        for slug, what in M.CODE_LESSONS:
            l = lessons[slug]
            a('<li><a href="../%s/%s.html">Lesson %s &middot; %s</a> &mdash; %s</li>'
              % (slug, slug, l["num"], html.escape(l["title"]), h(what)))
        a('</ul></div>')

    a('<footer><a href="../index.html" style="color:var(--accent)">&larr; All lessons</a> &middot; %s</footer>'
      % getattr(M, "FOOTER", 'Maths basics for Part IV. No code: pencil, paper and the boxes on this page. '
                             'Your answers are saved in this browser only.'))
    a('</main></div>')
    a('<script>var PAGE_KEY=%s;</script>' % json.dumps(M.KEY))
    a('<script>%s</script>' % (JS_MAIN + CODE_JS + JS_BOOT if code_page else JS))
    a('</body></html>')

    out = page_dir(key) / (key + ".html")
    out.write_text('\n'.join(P), encoding='utf-8')
    return out, total


def main():
    keys = sys.argv[1:] or list(PAGES)
    for k in keys:
        if k not in PAGES:
            sys.exit("unknown page %r (choose from %s)" % (k, ", ".join(PAGES)))
    mods = {k: load(k) for k in PAGES}
    for k in keys:
        out, total = render(k, mods)
        print("%-14s -> %s  (%d questions, %d bytes)" % (k, out, total, out.stat().st_size))


if __name__ == "__main__":
    main()
