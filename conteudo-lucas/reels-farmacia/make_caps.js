const { chromium } = require('playwright');
const fs = require('fs');
const caps = JSON.parse(fs.readFileSync('captions.json'));
const css = `@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800;900&display=swap');
*{margin:0;padding:0;box-sizing:border-box} html,body{background:transparent;width:1080px;height:1920px;font-family:Montserrat,sans-serif}
.box{position:absolute;left:90px;right:90px;top:1240px;display:flex;justify-content:center}
.t{background:rgba(8,8,8,.82);color:#fff;font-weight:900;font-size:56px;line-height:1.18;text-align:center;padding:22px 34px;border-radius:22px;border:3px solid rgba(255,196,0,.55);text-transform:uppercase;letter-spacing:-.5px}
y{color:#FFC400} n{display:inline-grid;place-items:center;width:72px;height:72px;border-radius:50%;background:#FFC400;color:#080808;margin-right:14px;vertical-align:middle;font-size:46px}
.tag{position:absolute;top:300px;left:0;right:0;text-align:center}
.tag span{display:inline-block;background:#FFC400;color:#080808;font-weight:900;font-size:34px;letter-spacing:4px;padding:12px 26px;border-radius:10px}`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const shot = async (html, file) => {
    await p.setContent(`<html><head><style>${css}</style></head><body>${html}</body></html>`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: file, omitBackground: true });
  };
  await shot(`<div class="tag"><span>CASO REAL • FARMÁCIA</span></div>`, 'caps/tag.png');
  let k = 0;
  for (const [, , parts] of caps) for (const t of parts) {
    await shot(`<div class="box"><div class="t">${t.replace(/R\$ /g,"R$$\u00a0").replace(/(\d) mil/g,"$1\u00a0mil")}</div></div>`, `caps/c${String(k++).padStart(2,'0')}.png`);
  }
  await b.close();
  console.log('caps', k);
})();
