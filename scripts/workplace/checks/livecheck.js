// Every page of the section that goes live, at desktop and phone width: overflow, errors, failed or outside requests.
const { chromium } = require('playwright');
const fs = require('fs');
const BASE = process.env.WORK_BASE || 'http://127.0.0.1:8795/';
const ROOT = process.env.WORK_ROOT || require('path').resolve(__dirname, '../../..') + '/';
const out = process.argv[2];
const pages = [];
const walk = (dir) => fs.readdirSync(ROOT + dir, { withFileTypes: true }).sort((a, b) => a.name < b.name ? -1 : 1)
  .flatMap(e => e.isDirectory() ? walk(dir + e.name + '/') : e.name.endsWith('.html') ? [dir + e.name] : []);
for (const l of ['', 'zh/', 'fr/', 'es/', 'ru/']) if (fs.existsSync(ROOT + l + 'work')) pages.push(l + 'work.html', ...walk(l + 'work/'));
const ONLY = process.env.WORK_ONLY ? new RegExp(process.env.WORK_ONLY) : null;      // e.g. WORK_ONLY='work/agent/' to check one kind
if (ONLY) pages.splice(0, pages.length, ...pages.filter(p => ONLY.test(p)));
const SHOTS = Object.fromEntries((process.env.WORK_SHOTS || '').split(',').filter(Boolean).map(k => [k.trim(), 1]));
(async () => {
  const b = await chromium.launch();
  const problems = [], heights = {};
  for (const w of [1440, 390]) {
    const ctx = await b.newContext({ viewport: { width: w, height: w === 1440 ? 900 : 844 } });
    const p = await ctx.newPage();
    let errs = [], failed = [], ext = [];
    p.on('pageerror', e => errs.push(String(e)));
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    p.on('response', r => { if (r.status() >= 400) failed.push(r.status() + ' ' + r.url()); });
    p.on('request', r => { if (!r.url().startsWith(BASE) && !r.url().startsWith('data:')) ext.push(r.url()); });
    for (const path of pages) {
      errs = []; failed = []; ext = [];
      await p.goto(BASE + path, { waitUntil: 'load' });
      await p.waitForTimeout(120);
      const r = await p.evaluate(() => ({
        over: document.documentElement.scrollWidth - innerWidth, h: document.documentElement.scrollHeight,
        h1: !!document.querySelector('h1'), fig: !!document.querySelector('.w-job2 svg') || !document.body.classList.contains('w-job2'),
        answerTop: (() => { const e = document.querySelector('.w-job2 .j2-answer, .w-job2 h1'); return e ? Math.round(e.getBoundingClientRect().bottom) : 0; })(),
        clipped: [...document.querySelectorAll('.j2-row p, .ix-n, .j2-t summary')].filter(e => e.scrollWidth > e.clientWidth + 2).length,
      }));
      (heights[w] = heights[w] || []).push([r.h, path]);
      const bad = [];
      if (r.over > 0) bad.push('overflow ' + r.over);
      if (!r.h1) bad.push('no h1');
      if (!r.fig) bad.push('no figure');
      if (r.clipped) bad.push('clipped text ' + r.clipped);
      if (errs.length) bad.push('errors ' + JSON.stringify(errs).slice(0, 200));
      if (failed.length) bad.push('failed ' + JSON.stringify(failed).slice(0, 200));
      if (ext.length) bad.push('outside ' + JSON.stringify(ext).slice(0, 200));
      if (bad.length) problems.push(`${w} ${path}: ${bad.join('; ')}`);
      if (SHOTS[`${w} ${path}`]) await p.screenshot({ path: `${out}/live-${w}-${path.replace(/\W+/g, '_')}.png` });
    }
    await ctx.close();
  }
  for (const w of [1440, 390]) {
    const hs = heights[w].filter(x => /work\/[^/]+\.html$/.test(x[1]) && !/(method|agents|cancers|clinician|patients)\.html$/.test(x[1])).sort((a, b) => a[0] - b[0]);
    if (!hs.length) continue;
    console.log(`${w}px job pages: ${hs.length}; shortest ${hs[0][0]} (${hs[0][1]}), median ${hs[hs.length >> 1][0]}, longest ${hs[hs.length - 1][0]} (${hs[hs.length - 1][1]})`);
  }
  console.log('pages x widths checked:', pages.length * 2, '| problems:', problems.length);
  console.log(problems.slice(0, 30).join('\n'));
  if (ONLY) { await b.close(); return; }
  // the hub search on the published data
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  const p = await ctx.newPage();
  await p.goto(BASE + 'work.html', { waitUntil: 'networkidle' });
  for (const q of ['night shift', 'weld', 'benzene', 'nurse']) {
    await p.fill('#wsearch', q);
    await p.waitForTimeout(450);
    console.log(`search "${q}": ${await p.evaluate(() => [...document.querySelectorAll('.ix-sec li')].filter(r => r.offsetParent !== null).length)} jobs | ${(await p.locator('.ix-status').innerText()).slice(0, 80)}`);
  }
  await p.goto(BASE + 'zh/work.html', { waitUntil: 'networkidle' });
  await p.fill('#wsearch', '电焊');
  await p.waitForTimeout(450);
  console.log(`zh search "电焊": ${await p.evaluate(() => [...document.querySelectorAll('.ix-sec li')].filter(r => r.offsetParent !== null).map(r => r.innerText.split('\n')[0]).join(' | '))}`);
  // fr, es, ru: English words still find jobs; a job name with accents or Cyrillic letters is found again in capitals and without accents
  const sp = [];
  for (const l of ['fr', 'es', 'ru']) {
    await p.goto(`${BASE}${l}/work.html`, { waitUntil: 'networkidle' });
    const count = () => p.evaluate(() => [...document.querySelectorAll('.ix-sec li')].filter(r => r.offsetParent !== null).length);
    await p.fill('#wsearch', 'welding');
    await p.waitForTimeout(450);
    const en = await count();
    const names = await p.evaluate(() => [...document.querySelectorAll('.ix-n')].map(e => e.textContent));
    const name = names.find(n => /[^\u0000-\u007f]/.test(n));
    let msg = 'no job name with accents on this page';
    if (name) {
      const plain = name.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toUpperCase();
      await p.fill('#wsearch', plain);
      await p.waitForTimeout(450);
      const found = await count();
      msg = `"${plain}" -> ${found} jobs`;
      if (!found) sp.push(`${l}: search "${plain}" finds nothing`);
    }
    console.log(`${l} search: "welding" ${en} jobs | ${msg}`);
  }
  console.log('fr/es/ru search problems:', sp.length, sp.join('; '));
  await b.close();
})();
