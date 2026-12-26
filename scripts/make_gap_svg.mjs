/* The Beta page's picture for the Knowledge Gap Explorer: a cut of its own map,
   drawn from knowledge-gap-explorer/data.js. Rows are risk factors, columns are
   diseases; a filled square is a link the map holds (darker = stronger grade),
   a dashed red square is a gap that its neighbours point to.
   Run: node scripts/make_gap_svg.mjs   writes assets/gap-map.svg */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const SITE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const window = {};
new Function('window', fs.readFileSync(path.join(SITE, 'knowledge-gap-explorer', 'data.js'), 'utf8'))(window);
const { exposures, outcomes, cells, ghosts } = window.GAP.chronic;
const N = 13, MIN = 0.3, STEP = 74, SIZE = 56, PAD = 27;
const FILL = { Strong: '#21231F', Moderate: '#5C5D57', Suggestive: '#8F8F88', Weak: '#BDBCB3' };
const cell = new Map(cells.map((c) => [c.e + c.o, c.grade]));
const gap = new Set(ghosts.filter((g) => g.score >= MIN).map((g) => g.e + g.o));
/* the N neighbouring rows and N neighbouring columns with most to show */
let best = { n: -1 };
for (let r = 0; r + N <= exposures.length; r++) for (let c = 0; c + N <= outcomes.length; c++) {
  let held = 0, open = 0;
  for (let i = r; i < r + N; i++) for (let j = c; j < c + N; j++) {
    const k = exposures[i].id + outcomes[j].id;
    if (cell.has(k)) held++; else if (gap.has(k)) open++;
  }
  const n = held + 2 * open;
  if (n > best.n) best = { n, r, c, held, open };
}
const out = [];
for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
  const k = exposures[best.r + i].id + outcomes[best.c + j].id;
  const x = PAD + j * STEP, y = PAD + i * STEP, box = `x="${x}" y="${y}" width="${SIZE}" height="${SIZE}"`;
  const grade = cell.get(k);
  if (grade && FILL[grade]) out.push(`<rect ${box} fill="${FILL[grade]}"/>`);
  else if (grade) out.push(`<rect ${box} fill="none" stroke="#21231F" stroke-width="4"/>`);
  else if (gap.has(k)) out.push(`<rect ${box} fill="#B8432F" fill-opacity=".28" stroke="#B8432F" stroke-width="4" stroke-dasharray="9 6"/>`);
  else out.push(`<circle cx="${x + SIZE / 2}" cy="${y + SIZE / 2}" r="4" fill="#C9C7BC"/>`);
}
fs.writeFileSync(path.join(SITE, 'assets', 'gap-map.svg'),
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000" role="img" aria-label="Part of the Knowledge Gap Explorer map: links held and gaps">${out.join('')}</svg>\n`);
console.log(`assets/gap-map.svg: ${best.held} links and ${best.open} gaps, from "${exposures[best.r].name}" and "${outcomes[best.c].name}"`);
