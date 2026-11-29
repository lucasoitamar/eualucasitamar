const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const mode = process.argv[2] || 'preview';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve('chat.html'));
  await p.evaluate(() => document.fonts.ready);
  const total = await p.evaluate(() => window.TOTAL);
  console.log('duração', total.toFixed(1), 's');
  if (mode === 'preview') {
    fs.mkdirSync('preview', { recursive: true });
    for (const t of [1, 5, 12, 40, 90, total - 6, total - 0.5]) {
      await p.evaluate(t => render(t), t);
      await p.screenshot({ path: `preview/t${t.toFixed(0)}.png`, scale: 'css' });
    }
  } else {
    fs.mkdirSync('frames', { recursive: true });
    const fps = 30, n = Math.ceil(total * fps);
    for (let i = 0; i < n; i++) {
      await p.evaluate(t => render(t), i / fps);
      await p.screenshot({ path: `frames/f${String(i).padStart(5, '0')}.png` });
    }
    fs.writeFileSync('pops.json', JSON.stringify(await p.evaluate(() => window.POPS)));
    console.log('frames', n);
  }
  await b.close();
})();
