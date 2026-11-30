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
