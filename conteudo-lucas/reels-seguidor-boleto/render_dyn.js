const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const S = process.env.S, mode = process.argv[2];
const PR = JSON.parse(fs.readFileSync('params.json','utf8'));
let html = fs.readFileSync('dinamico.html','utf8').replace('__TL__', fs.readFileSync('timeline.json','utf8'));
for (const k of Object.keys(PR)) html = html.replace('__'+k+'__', PR[k]);
fs.writeFileSync(S+'/dyn.html', html);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + S + '/dyn.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const total = await p.evaluate(() => window.TOTAL);
  const N = fs.readdirSync(S+'/src').length;
  const fr = t => 'file://' + S + '/src/f' + String(Math.min(N, Math.round(t*30)+1)).padStart(5,'0') + '.jpg';
  if (mode === 'preview') {
    const ts = process.argv.slice(3).map(Number);
    for (const t of ts) { await p.evaluate(([t,f]) => window.render(t,f), [t, fr(t)]); await p.screenshot({ path: `${S}/prev_${t}.jpg`, type:'jpeg', quality:80 }); }
  } else {
    const n = Math.round(total*30);
    const i0 = mode==='range'?+process.argv[3]:0, i1 = mode==='range'?+process.argv[4]:n;
    for (let i = i0; i < i1; i++) { const t = i/30; await p.evaluate(([t,f]) => window.render(t,f), [t, fr(t)]); await p.screenshot({ path: `${S}/out/o${String(i).padStart(5,'0')}.jpg`, type:'jpeg', quality:90 }); if (i%300==0) console.log(i,'/',n); }
  }
  await b.close();
})();
