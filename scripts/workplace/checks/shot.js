// Viewport screenshots for review by eye.
//   WORK_BASE=http://127.0.0.1:8795/ node scripts/workplace/checks/shot.js <outdir> "work/painter.html@390@0" "work.html@1440@1200"
// Each item is path@width@scrollY (scrollY may be a CSS selector to scroll to).
const { chromium } = require('playwright');
const BASE = process.env.WORK_BASE || 'http://127.0.0.1:8795/';
(async () => {
  const b = await chromium.launch();
  const out = process.argv[2];
  for (const item of process.argv.slice(3)) {
    const [path, w, y] = item.split('@');
    const width = +w || 1440;
    const p = await (await b.newContext({ viewport: { width, height: width > 800 ? 900 : 844 }, deviceScaleFactor: 1 })).newPage();
    await p.goto(BASE + path, { waitUntil: 'load' });
    if (y && isNaN(+y)) await p.evaluate(s => { const e = document.querySelector(s); if (e) e.scrollIntoView(); }, y);
    else if (y) await p.evaluate(v => scrollTo(0, v), +y);
    await p.waitForTimeout(150);
    const name = `${out}/${path.replace(/\W+/g, '_')}-${width}-${String(y || 0).replace(/\W+/g, '')}.png`;
    await p.screenshot({ path: name });
    console.log(name);
    await p.close();
  }
  await b.close();
})();
