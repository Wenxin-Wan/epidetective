// Shared helpers for the Knowledge Gap Explorer and Streetlight. Plain browser JS, no dependencies.
// Loads after data.js (window.GAP) and, on the Chinese page, zh.js (window.GAP_ZH).

// ---- language ----------------------------------------------------------------
// Data, IDs and saved marks stay in English; Chinese is put in when text is drawn.
// tr() looks up a whole string (a label or a name); T() fills a sentence that holds values.
const ZH = document.documentElement.lang === "zh";
const DICT = (ZH && window.GAP_ZH && window.GAP_ZH.text) || {};
const tr = (t) => {
  if (!ZH || typeof t !== "string") return t;
  const core = t.trim();
  return Object.hasOwn(DICT, core) ? t.replace(core, () => DICT[core]) : t;
};
const HAN = /[\u3400-\u9fff]/;
const T = (tpl, vars) => tr(tpl).replace(/\{(\w+)\}/g, (_, k) => vars[k]);
/** A word used inside a sentence: lower case in English, its Chinese in Chinese. */
const low = (t) => (ZH ? tr(t) : String(t).toLowerCase());
const lowSystem = (t) => (ZH ? (window.GAP_ZH.systems[t] || t) : t.toLowerCase());
const listOf = (xs) => xs.map(tr).join(ZH ? "、" : ", ");
/** Rough width of a label in pixels, where a Latin letter is `k` wide and a Chinese character 1.8 times that. */
const textWidth = (t, k) => [...t].reduce((w, c) => w + (c > "\u2e80" ? 1.8 * k : k), 0);

// ---- evidence status, from least to most known --------------------------------
const TIERS = [
  { t: 0, label: "No human studies", match: ["no human studies", "mechanistic / animal only"] },
  { t: 1, label: "Case reports only", match: ["case reports only"] },
  { t: 2, label: "Cross-sectional only", match: ["cross-sectional only"] },
  { t: 3, label: "One or two cohorts", match: ["one or two cohorts, not replicated"] },
  { t: 4, label: "Several cohorts, inconsistent", match: ["few cohorts, inconsistent"] },
  { t: 5, label: "Formally evaluated", match: ["agency evaluation exists"] },
];
const tierOf = (status) => {
  const hit = TIERS.find((x) => x.match.includes(String(status).toLowerCase()));
  return hit ? hit.t : 0;
};

// ---- ranking rules: which gap a reader sees first ------------------------------
/** A pair the chronic-disease map does not hold: neighbour support scaled to ten, plus the weight of its chains. */
const pairPriority = (p) => p.support * 10 + p.chainWeight;
/** An emerging exposure: page views for every paper that mentions a cohort design. */
const gapPriority = (g) => g.attention / Math.max(1, g.cohortPapers);

// ---- building the page ---------------------------------------------------------
const SPOKEN = new Set(["title", "placeholder", "aria-label"]);
function fill(node, attrs, kids) {
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k === "class") node.setAttribute("class", v);
    else if (k === "text") node.textContent = tr(v);
    else if (k.startsWith("on")) node.addEventListener(k.slice(2), v);
    else node.setAttribute(k, SPOKEN.has(k) ? tr(v) : v);
  }
  for (const kid of kids.flat(Infinity)) {
    if (kid == null || kid === false) continue;
    node.append(kid.nodeType ? kid : document.createTextNode(tr(String(kid))));
  }
  return node;
}
/** h("div", {class: "card"}, child, "text") builds an HTML element. */
const h = (tag, attrs, ...kids) => fill(document.createElement(tag), attrs, kids);
/** s("circle", {cx: 1}) builds an SVG element. */
const s = (tag, attrs, ...kids) => fill(document.createElementNS("http://www.w3.org/2000/svg", tag), attrs, kids);
const esc = (x) => String(x).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const fmt = (n) => (n == null ? "–" : Number(n).toLocaleString("en-GB"));

/** One tooltip per page: tip.show("<b>html</b>", mouseEvent), tip.hide(). */
const tip = (() => {
  let node;
  const get = () => node || (node = document.querySelector("main").appendChild(h("div", { class: "tip", role: "status" })));
  return {
    show(html, ev) {
      const t = get();
      t.innerHTML = html;
      const x = Math.min(ev.clientX + 14, innerWidth - t.offsetWidth - 8);
      const y = Math.min(ev.clientY + 14, innerHeight - t.offsetHeight - 8);
      t.style.left = Math.max(8, x) + "px";
      t.style.top = Math.max(8, y) + "px";
      t.classList.add("on");
    },
    hide() { if (node) node.classList.remove("on"); },
  };
})();

/** A line of the "What is real on this page" box. */
const honest = (cls, label, text) => h("p", {}, h("span", { class: "g-chip " + cls, text: label }), " ", text);
