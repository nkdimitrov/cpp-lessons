var fs = require('fs'), path = require('path');
var C = require(path.join(__dirname, 'cppi.js'));
var EX = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
var bad = 0;
Object.keys(EX).sort().forEach(function (slug) {
  var e = EX[slug], msgs = [];
  var sol = C.compile(e.solution);
  if (!sol.ok) msgs.push('solution does not compile: line ' + sol.line + ': ' + sol.msg);
  else e.tests.forEach(function (t, i) {
    var t0 = Date.now(), r = C.run(sol.prog, e.call, t[0]), ms = Date.now() - t0;
    var got = r.ok ? r.ret : 'error: ' + r.err;
    if (got !== t[1]) msgs.push('test ' + (i + 1) + ': expected ' + t[1] + ', the solution gives ' + got);
    if (ms > 500) msgs.push('test ' + (i + 1) + ' is slow in the browser: ' + ms + ' ms');
    var tr = C.run(sol.prog, e.call, t[0], {trace: true, limit: 3e6, maxSteps: 3000});
    if (!tr.trace || !tr.trace.length) msgs.push('test ' + (i + 1) + ' cannot be debugged');
  });
  var st = C.compile(e.code);
  if (!st.ok) msgs.push('starting code does not compile: line ' + st.line + ': ' + st.msg);
  else if (e.tests.every(function (t) { var r = C.run(st.prog, e.call, t[0]); return r.ok && r.ret === t[1]; }))
    msgs.push('the starting code already passes every test');
  if (msgs.length) { bad++; console.log(slug + ':\n  ' + msgs.join('\n  ')); }
});
console.log(Object.keys(EX).length + ' exercises checked, ' + bad + ' with problems');
process.exit(bad ? 1 : 0);
