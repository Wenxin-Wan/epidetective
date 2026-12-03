// Height of each part of a job page, at desktop and phone width.
//   node scripts/workplace/checks/sections.js work/painter.html work/welder.html
const { chromium } = require('playwright');
const BASE = process.env.WORK_BASE || 'http://127.0.0.1:8795/';
(async () => {
  const b = await chromium.launch();
  for (const w of [1440, 390]) {
    const p = await (await b.newContext({ viewport: { width: w, height: w === 1440 ? 900 : 844 } })).newPage();
    for (const path of process.argv.slice(2)) {
      await p.goto(BASE + path, { waitUntil: 'load' });
      const r = await p.evaluate(() => {
        const parts = [...document.querySelectorAll('main > *, main > .wrap > *')].filter(e => e.offsetHeight > 40 && !e.matches('.wrap'));
        return { total: document.documentElement.scrollHeight,
          parts: parts.map(e => (e.id || String(e.className).split(' ').slice(0, 2).join('.') || e.tagName) + ' ' + e.offsetHeight).join(' | ') };
      });
      console.log(`${w} ${path}: ${r.total}\n   ${r.parts}`);
    }
    await p.close();
  }
  await b.close();
})();
