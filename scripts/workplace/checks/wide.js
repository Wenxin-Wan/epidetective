const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage();
  await p.goto((process.env.WORK_BASE || 'http://127.0.0.1:8795/') + process.argv[2], { waitUntil: 'load' });
  console.log(await p.evaluate(() => {
    const out = [];
    for (const e of document.querySelectorAll('main *')) {
      const r = e.getBoundingClientRect();
      if (r.right > innerWidth + 1 && r.width > 0) out.push(`${e.tagName}.${String(e.className).slice(0, 30)} w=${Math.round(r.width)} right=${Math.round(r.right)} :: ${e.textContent.trim().slice(0, 70)}`);
    }
    return out.slice(0, 8).join('\n');
  }));
  await b.close();
})();
