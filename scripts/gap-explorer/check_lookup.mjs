#!/usr/bin/env node
/* Knowledge Gap Explorer: questions whose answer must not go wrong, run through the page's own lookup.
   node scripts/gap-explorer/check_lookup.mjs     exits 1 when an answer differs.
   Each line: exposure, disease, the status, and words the answer must hold. */
import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";
import { fileURLToPath } from "node:url";

const DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../knowledge-gap-explorer");
const CASES = {
  en: [
    ["radon", "lung cancer", "answered", "Radon gas", "sufficient"],
    ["hpv", "cervical cancer", "answered", "HPV", "sufficient"],
    ["beer", "liver cancer", "answered", "“beer” was read as Alcoholic drinks", "Liver cancer: sufficient"],
    ["alcohol", "breast cancer", "answered", "Alcoholic drinks and Breast cancer: sufficient"],
    ["sun", "melanoma", "answered", "Skin cancer (melanoma)"],
    ["radiation", "thyroid cancer", "answered", "X-rays", "sufficient"],
    ["tea", "stroke", "declared", "Tea is in IARC Group 3"],
    ["pfas", "kidney cancer", "answered", "“pfas” was read as PFOA"],
    ["sugar", "diabetes", "answered", "Sugar-sweetened drinks"],
    ["road traffic noise", "dementia", "predicted"],
    ["tattoos", "lymphoma", "blind"],
  ],
  zh: [
    ["氡", "肺癌", "answered", "氡气", "充分"],
    ["乙肝", "肝癌", "answered", "乙型肝炎", "充分"],
    ["酒", "肝癌", "answered", "酒精饮料", "充分"],
    ["晒太阳", "黑色素瘤", "answered", "皮肤黑色素瘤"],
    ["盐", "胃癌", "unjoined", "高盐摄入"],
    ["茶", "食管癌", "declared", "3 类"],
    ["EB病毒", "霍奇金淋巴瘤", "answered", "与 霍奇金淋巴瘤"],
    ["吸烟", "湿疹", "answered", "弱"],
    ["纹身", "淋巴瘤", "blind"],
  ],
};

/** The page's scripts, run without a browser: any DOM call answers with a stand-in. */
function page(lang) {
  const el = () => new Proxy(function () {}, {
    get: (t, k) => k === Symbol.toPrimitive ? () => "" : k === "children" || k === "childNodes" ? [] : k === "style" ? {} : el(),
    apply: () => el(), set: () => true });
  const w = { location: { hash: "", search: "" }, history: { replaceState() {} }, localStorage: { getItem: () => null, setItem() {} }, addEventListener() {}, URLSearchParams, console,
    document: { documentElement: { lang }, createElement: el, createElementNS: el, createTextNode: el, querySelector: el, querySelectorAll: () => [], body: el(), addEventListener() {} } };
  w.window = w;
  const files = ["data.js", "words.js", lang === "zh" && "zh.js", "lib.js", "core.js"].filter(Boolean);
  vm.runInContext(files.map((f) => fs.readFileSync(path.join(DIR, f), "utf8")).join("\n;\n") + "\n;globalThis.pageForTest = X;", vm.createContext(w));
  return w.pageForTest;
}

let bad = 0, n = 0;
for (const [lang, cases] of Object.entries(CASES)) {
  const X = page(lang), lookup = X.lookup;
  for (const [exposure, disease, status, ...parts] of cases) {
    const r = lookup(exposure, disease), text = r.lines.join(" ");
    n++;
    if (r.status !== status || parts.some((p) => !text.includes(p))) { bad++; console.log(`FAIL ${lang} ${exposure} + ${disease}: [${r.status}] ${text}`); }
  }
  // A question that finds nothing must not leave the previous answer open in the side panel.
  const found = cases[0], blind = cases.find((c) => c[2] === "blind");
  X.ask(found[0], found[1], { remember: false });
  const opened = Boolean(X.state.agent || X.state.pair || X.state.site);
  X.ask(blind[0], blind[1], { remember: false });
  n++;
  if (!opened || X.state.agent || X.state.pair || X.state.site) { bad++; console.log(`FAIL ${lang}: the side panel keeps the answer to ${found[0]} after ${blind[0]}`); }
}
console.log(bad ? `${bad} of ${n} answers differ` : `ok, ${n} answers`);
process.exit(bad ? 1 : 0);
