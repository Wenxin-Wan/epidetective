// Streetlight: where public attention outruns research. Draws only; every number comes from data.js.
// Uses the helpers, the evidence tiers and gapPriority from lib.js.

document.title = tr("Streetlight") + (ZH ? "｜" : " — ") + "EpiDetective";

// ---- data (no DOM) -----------------------------------------------------------
const MEGA = GAP.curated.megatrends;
const SIG = (GAP.meta && GAP.meta.signals) || {};
const YEARS = Array.from({ length: 11 }, (_, i) => 2015 + i);
const sig2 = (v) => {                       // two significant figures, with thousands separators
  if (!isFinite(v)) return "n/a";
  if (v < 10) return String(Math.round(v * 10) / 10);
  const p = Math.pow(10, Math.floor(Math.log10(v)) - 1);
  return fmt(Math.round(v / p) * p);
};
const EXTRA = ((GAP.streetlight && GAP.streetlight.exposures) || []).map((g) => ({ ...g, extra: true }));
const items = [...GAP.curated.emerging, ...EXTRA].map((g) => {
  const sg = g.signals || {};
  const unk = g.extra || g.status === "unconfirmed";
  const tier = unk ? null : tierOf(g.status);
  const has = { views: sg.wiki != null, papers: sg.total != null && sg.cohort != null };
  const d = { g, id: g.id, name: g.name, mega: g.mega, unk, tier, tierLabel: g.extra ? "Not yet researched" : unk ? "Status not confirmed" : TIERS[tier].label, extra: !!g.extra, about: sg.about || null,
    has, ok: has.views && has.papers, views: sg.wiki, papers: sg.total, cohort: sg.cohort, byYear: sg.byYear || null,
    article: sg.wikiTitle || null, query: sg.parsedAs || null };
  if (d.ok) {
    d.ratio = d.views / Math.max(1, d.cohort);            // page views per cohort paper: what the map draws
    d.pri = gapPriority({ tier, attention: d.views, papers: d.papers, cohortPapers: d.cohort,
      growth: d.byYear ? (Number(d.byYear[2025]) || 0) / Math.max(1, Number(d.byYear[2015]) || 0) : null,
      evaluated: tier === 5, inChronicMap: g.chronicLinks || 0 });
  }
  return d;
});
const onMap = items.filter((d) => d.ok && d.views > 0);          // a log scale cannot place zero views
const offMap = items.filter((d) => !onMap.includes(d));
const ranked = [...onMap].sort((a, b) => b.pri - a.pri);
ranked.forEach((d, i) => { d.rank = i + 1; });
const byId = new Map(items.map((d) => [d.id, d]));

// ---- grouping ------------------------------------------------------------------------
const GROUPINGS = {
  none: { label: "No grouping", of: () => null, groups: [] },
  shift: { label: "Societal shift", of: (d) => (MEGA.some((m) => m.id === d.mega) ? d.mega : "?"),
    groups: [...MEGA.map((m) => ({ key: m.id, name: m.name, why: m.why })), { key: "?", name: "Other" }] },
  evidence: { label: "Evidence status", of: (d) => (d.extra ? "x" : d.unk ? "u" : String(d.tier)),
    groups: [...TIERS.map((t) => ({ key: String(t.t), name: t.label })), { key: "u", name: "Status not confirmed" }, { key: "x", name: "Not yet researched" }] },
};
const GCOL = {
  shift: { nicotine: "#f28482", beauty: "#cdb4db", food: "#84dcc6", digital: "#8ecae6", materials: "#b5e48c", climate: "#f4a261" },
  evidence: { 0: "#8d99ae", 1: "#6c8cd5", 2: "#7ea6f6", 3: "#b1bcec", 4: "#dcc48a", 5: "#fff0b8", u: "#ece7db", x: "#c9c3b5" },
};
const groupOf = (d) => GROUPINGS[state.group].of(d);
const colourOf = (key) => (GCOL[state.group] || {})[key] || "#ece7db";

// ---- state, kept in the address so a link reopens the same view -----------------
const K_MIN = 1, K_MAX = 5;                                // lamp slider: 10 to 100,000 views per cohort paper
const state = { sel: null, group: "shift", only: "all", edge: 3 };   // edge = log10 of where the dark begins
(() => {
  const q = new URLSearchParams(location.hash.slice(1));
  if (onMap.some((d) => d.id === q.get("x"))) state.sel = q.get("x");
  readGroup(q);
  const e = parseFloat(q.get("edge")); if (e >= K_MIN && e <= K_MAX) state.edge = e;
  if (!state.sel && ranked.length) state.sel = ranked[0].id;
})();
function readGroup(q) {
  const g = q.get("g"), f = q.get("f") || q.get("m");     // m: the shift filter of the first version
  state.group = GROUPINGS[g] ? g : "shift";
  state.only = GROUPINGS[state.group].groups.some((x) => x.key === f) ? f : "all";
}
function saveState() {
  const q = new URLSearchParams();
  if (state.sel) q.set("x", state.sel);
  if (state.group !== "shift") q.set("g", state.group);
  if (state.only !== "all") q.set("f", state.only);
  if (state.edge !== 3) q.set("edge", state.edge.toFixed(2));
  try { history.replaceState(null, "", "#" + q.toString()); } catch (err) { /* a file preview may refuse */ }
}
const r2 = (v) => { const p = Math.pow(10, Math.floor(Math.log10(v)) - 1); return Math.round(v / p) * p; };   // as printed
const litText = (d) => tr(inDark(d) ? "In the dark at this lamp setting." : "Under the light at this lamp setting.");
const inDark = (d) => r2(d.ratio) >= r2(Math.pow(10, state.edge));
const shown = (d) => state.only === "all" || groupOf(d) === state.only;

// ---- page skeleton ---------------------------------------------------------------
const lamp = s("svg", { class: "lamp", viewBox: "0 0 150 130", "aria-hidden": "true" },
  s("defs", {}, s("linearGradient", { id: "cone", x1: 0, y1: 0, x2: 0, y2: 1 },
    s("stop", { offset: "0", "stop-color": "#ffc857", "stop-opacity": "0.55" }), s("stop", { offset: "1", "stop-color": "#ffc857", "stop-opacity": "0" }))),
  s("polygon", { points: "96,22 30,128 150,128", fill: "url(#cone)" }),
  s("path", { d: "M22 128 V26 Q22 12 40 12 H86", fill: "none", stroke: "#a3abc4", "stroke-width": 3, "stroke-linecap": "round" }),
  s("path", { d: "M82 10 h28 l-5 12 h-18 z", fill: "#a3abc4" }), s("ellipse", { cx: 96, cy: 23, rx: 8, ry: 3, fill: "#ffc857" }));

const headline = h("p", { class: "headline" });
const filters = h("div", { class: "toolbar" });
const fsBtn = h("button", { type: "button", class: "fs-btn", "aria-pressed": "false", text: "⤢ Full screen" });
const chartHost = h("div", { class: "chart" });
const readout = h("p", { class: "reading" });
const edgeInput = h("input", { type: "range", min: K_MIN, max: K_MAX, step: 0.05, value: state.edge, id: "edge", style: "flex:1;min-width:140px;accent-color:#ffc857" });
const edgeText = h("b", { class: "num" });
const side = h("div", { class: "card sticky" });
const announce = h("p", { "aria-live": "polite", style: "position:absolute;left:-9999px" });
const rankList = h("ol", { class: "rank" });
const rankNote = h("p", { class: "small muted" });

fill(document.querySelector("main"), null, [
  h("p", { class: "g-crumb" }, h("a", { href: "index.html" + location.search, text: "← Knowledge Gap Explorer" }),
    h("span", { text: T("Counts fetched {date}", { date: SIG.fetched }) })),
  h("div", { class: "hero" },
    h("div", {}, h("h1", { text: "Streetlight" }),
      h("p", { class: "lede", text: "We search where the light is. This map places emerging exposures by how often their Wikipedia article is opened (a rough sign of interest) and how many papers mention them together with a cohort design (a text match, not a check of the study). The further into the dark, the more page views there are for each such paper." })),
    lamp),
  headline,
  h("section", { class: "g-stage", "aria-label": "Streetlight map" }, filters, h("div", { class: "sl-grid" },
    h("div", {},
      chartHost,
      h("div", { class: "filters", style: "margin:10px 0 0" },
        h("label", { for: "edge", class: "muted", text: "Move the lamp: the dark begins at" }), edgeInput, edgeText),
      readout,
      h("div", { class: "legend2" },
        TIERS.map((t) => h("span", {}, h("i", { class: t.t >= 3 ? "on-light" : "", style: "background:var(--t" + t.t + ")", text: String(t.t) }), t.label)),
        h("span", {}, h("i", { class: "unk", text: "?" }), "Status not confirmed"),
        EXTRA.length > 0 && h("span", {}, h("i", { class: "unk", text: "–" }), "Not yet researched")),
      h("p", { class: "reading", text: "The outline colour shows each point's group; pick a group above to draw its shape. A brighter point with a higher number has stronger evidence, from 0 (no human studies) to 5 (formally evaluated). Hover over a point for its numbers, or over empty space to read the map there. Select a point with a click, or with Tab and Enter." })),
    side)),
  h("div", { class: "below" },
    h("div", { class: "card" }, h("h2", { text: "Deepest in the dark" }), rankNote, rankList),
    h("div", { class: "card" }, h("h2", { text: "Not on the map yet" }),
      h("p", { class: "small muted", text: "These have a count missing, so they are not plotted. No value is guessed." }),
      h("ul", { class: "offmap" }, offMap.length ? offMap.map((d) => h("li", {}, h("b", { text: d.name }), h("div", { class: "small muted",
        text: [!d.has.papers && "no paper counts", !d.has.views && "no page-view count", d.tierLabel].filter(Boolean).map(tr).join(" · ") }),
        d.about && d.about.description && h("div", { class: "small", style: "margin-top:2px", text: sentence(tr(d.about.description)) }))) : h("li", { text: "Nothing is missing." })))),
  methodSection(), honesty(), announce]);

// ---- toolbar: group by, show one group, full screen -------------------------------------
function drawFilters() {
  const had = filters.contains(document.activeElement) ? (document.activeElement.closest(".seg") ? "seg" : document.activeElement.closest(".filters") ? "chips" : null) : null;
  filters.textContent = "";
  const by = h("div", { class: "seg", role: "group", "aria-label": "Group the exposures by" }, h("span", { class: "muted", text: "Group by" }));
  for (const [k, g] of Object.entries(GROUPINGS))
    by.append(h("button", { type: "button", text: g.label, "aria-pressed": String(state.group === k),
      onclick: () => { state.group = k; state.only = "all"; update(); } }));
  filters.append(h("div", { class: "toolrow" }, by, fsBtn));
  if (state.group === "none") { refocus(had); return; }
  const chips = h("div", { class: "filters", role: "group", "aria-label": "Show one group" });
  const list = GROUPINGS[state.group].groups.map((g) => ({ ...g, n: onMap.filter((d) => groupOf(d) === g.key).length }));
  for (const g of [{ key: "all", name: "All groups", n: onMap.length }, ...list]) {
    if (g.key !== "all" && !g.n) continue;
    chips.append(h("button", { type: "button", title: g.why || "", "aria-pressed": String(state.only === g.key),
        onclick: () => { state.only = state.only === g.key ? "all" : g.key; update(); } },
      g.key !== "all" && h("i", { class: "gsw", style: "background:" + colourOf(g.key) }), `${tr(g.name)} (${g.n})`));
  }
  filters.append(chips);
  refocus(had);
}
function refocus(had) {
  if (!had) return;
  const b = filters.querySelector(`.${had === "seg" ? "seg" : "filters"} [aria-pressed="true"]`) || filters.querySelector(".seg [aria-pressed='true']");
  if (b) b.focus();
}
fsBtn.addEventListener("click", () => {
  const stage = filters.parentNode, on = !stage.classList.contains("fs");
  setFs(on);                                    // fill the window at once; true full screen is a bonus where the browser allows it
  try {
    const req = on ? stage.requestFullscreen && stage.requestFullscreen() : document.fullscreenElement && document.exitFullscreen();
    if (req && req.then) req.then(() => {
      if (!stage.classList.contains("fs") && document.fullscreenElement) document.exitFullscreen().catch(() => {});   // turned off while the request was pending
    }, () => {});
  } catch (err) { /* no Fullscreen API (for example an iPhone): the stage still fills the window */ }
});
function setFs(on) {
  const stage = filters.parentNode;
  stage.classList.toggle("fs", on); document.documentElement.classList.toggle("fs-open", on);
  for (const el of [...stage.parentNode.children, ...document.body.children])          // everything behind the overlay is out of reach
    if (el !== stage && el !== stage.parentNode && !el.classList.contains("tip")) el.inert = on;
  fsBtn.setAttribute("aria-pressed", String(on)); fsBtn.textContent = tr(on ? "✕ Exit full screen" : "⤢ Full screen");
  tip.show("", { clientX: 0, clientY: 0 }); tip.hide();                     // the tooltip must live inside the full-screen element
  const t = document.querySelector(".tip"); if (t) (on ? stage : stage.parentNode).append(t);
  drawChart(); fsBtn.focus();
}
document.addEventListener("fullscreenchange", () => { if (!document.fullscreenElement && filters.parentNode.classList.contains("fs")) setFs(false); });
addEventListener("keydown", (ev) => { if (ev.key === "Escape" && filters.parentNode.classList.contains("fs") && !document.fullscreenElement) setFs(false); });
addEventListener("resize", () => { if (filters.parentNode.classList.contains("fs")) drawChart(); });
edgeInput.addEventListener("input", () => { state.edge = parseFloat(edgeInput.value); update(); });

// ---- chart -------------------------------------------------------------------------
const nodes = new Map();
let geom = null;
function drawChart() {
  nodes.clear(); chartHost.textContent = "";
  if (!onMap.length) { chartHost.append(h("p", { class: "muted", style: "padding:16px", text: "No exposure has both counts yet, so there is nothing to plot." })); return; }
  const fs = filters.parentNode.classList.contains("fs");
  const W = Math.max(330, Math.min(fs ? 1800 : 900, Math.round(chartHost.clientWidth || 760)));
  const narrow = W < 560;
  const H = fs ? Math.round(Math.max(320, Math.min(W * 0.8, innerHeight - (narrow ? 300 : 220)))) : Math.round(narrow ? W * 1.05 : W * 0.64);
  const L = 54, R = 16, Top = 18, B = 46;
  const lx = onMap.map((d) => Math.log10(d.views)), ly = onMap.map((d) => Math.log10(Math.max(1, d.cohort)));
  const xl = Math.floor(Math.min(...lx)), xh = Math.max(xl + 1, Math.ceil(Math.max(...lx)));
  const yl = Math.floor(Math.min(...ly)), yh = Math.max(yl + 1, Math.ceil(Math.max(...ly)));
  const px = (lg) => L + ((lg - xl) / (xh - xl)) * (W - L - R);
  const py = (lg) => H - B - ((lg - yl) / (yh - yl)) * (H - Top - B);
  geom = { px, py, xl, xh, yl, yh, L, R, T: Top, B, W, H };
  const lineAt = (k) => [[px(xl), py(xl - k)], [px(xh), py(xh - k)]];     // views / cohort = 10^k, in pixels
  const svg = s("svg", { viewBox: `0 0 ${W} ${H}`, width: W, height: H, role: "group",
    "aria-label": T("Map of page views against cohort papers for {n} exposures", { n: onMap.length }) });

  // light: full on the studied side, fading to nothing at the edge the lamp slider sets
  const [a0, a1] = lineAt(state.edge - 1.6), [b0] = lineAt(state.edge);
  const vx = a1[0] - a0[0], vy = a1[1] - a0[1], vl = Math.hypot(vx, vy), nx = -vy / vl, ny = vx / vl;
  const dist = (b0[0] - a0[0]) * nx + (b0[1] - a0[1]) * ny;
  svg.append(s("defs", {},
    s("linearGradient", { id: "light", gradientUnits: "userSpaceOnUse", x1: a0[0], y1: a0[1], x2: a0[0] + nx * dist, y2: a0[1] + ny * dist },
      s("stop", { offset: "0", "stop-color": "#ffc857", "stop-opacity": "0.30" }), s("stop", { offset: "1", "stop-color": "#ffc857", "stop-opacity": "0" })),
    s("clipPath", { id: "plot" }, s("rect", { x: L, y: Top, width: W - L - R, height: H - Top - B }))));
  const bg = s("rect", { x: L, y: Top, width: W - L - R, height: H - Top - B, fill: "url(#light)" });
  svg.append(bg);

  // grid and axes
  const tick = (e) => { const v = Math.pow(10, e); return v >= 1e6 ? v / 1e6 + "M" : v >= 1e3 ? v / 1e3 + "k" : String(v); };
  for (let e = xl; e <= xh; e++) svg.append(s("line", { class: "gridline", x1: px(e), x2: px(e), y1: Top, y2: H - B }), s("text", { x: px(e), y: H - B + 15, "text-anchor": "middle" }, tick(e)));
  for (let e = yl; e <= yh; e++) svg.append(s("line", { class: "gridline", x1: L, x2: W - R, y1: py(e), y2: py(e) }), s("text", { x: L - 6, y: py(e) + 4, "text-anchor": "end" }, tick(e)));
  svg.append(s("text", { x: (L + W - R) / 2, y: H - 10, "text-anchor": "middle" }, narrow ? "Wikipedia page views, 12 months →" : "Interest: English Wikipedia page views in twelve months →"),
    s("text", { transform: `translate(13 ${(Top + H - B) / 2}) rotate(-90)`, "text-anchor": "middle" }, narrow ? "Cohort papers (text match) →" : "Papers whose title or abstract mentions a cohort design (text match) →"));

  // lines of equal "views per cohort paper", and the edge of the light
  const iso = s("g", { "clip-path": "url(#plot)" });
  const angle = Math.atan2(vy, vx) * 180 / Math.PI;
  const boxes = [];                                    // space already taken: line labels, then points, then names
  const labelOn = (k, text, cls) => {
    const e0 = Math.max(xl, yl + k), e1 = Math.min(xh, yh + k);             // the part of the line inside the plot
    if (e1 - e0 < 0.35) return;
    const at = e0 + (e1 - e0) * 0.08, tx = px(at), ty = py(at - k) - 5, len = textWidth(text, 5.6);
    for (let i = 0; i < 8; i++) {                      // a slanted label takes a chain of small boxes, not one big one
      const cx = tx + (i + 0.5) / 8 * len * vx / vl, cy = ty + (i + 0.5) / 8 * len * vy / vl;
      boxes.push([cx - len / 16 - 2, cy - 12, cx + len / 16 + 2, cy + 5]);
    }
    iso.append(s("text", { class: cls, transform: `translate(${tx} ${ty}) rotate(${angle})` }, text));
  };
  for (let k = Math.ceil(xl - yh); k <= Math.floor(xh - yl); k++) {
    if (Math.abs(k - state.edge) < 0.3) continue;
    const [p0, p1] = lineAt(k);
    iso.append(s("line", { class: "iso", x1: p0[0], y1: p0[1], x2: p1[0], y2: p1[1] }));
    if (!narrow) labelOn(k, k === 0 ? tr("1 view per cohort paper") : T("{n} views per cohort paper", { n: fmt(Math.pow(10, k)) }), "isolabel");
  }
  const [e0, e1] = lineAt(state.edge);
  iso.append(s("line", { x1: e0[0], y1: e0[1], x2: e1[0], y2: e1[1], stroke: "#ffc857", "stroke-width": 1.6 }));
  labelOn(state.edge, T("the dark begins: {n} views per cohort paper", { n: sig2(Math.pow(10, state.edge)) }), "isolabel");
  const edgeOff = state.edge > xh - yl ? "The lamp's edge is beyond this map: everything plotted is under the light" : state.edge < xl - yh ? "The lamp's edge is beyond this map: everything plotted is in the dark" : null;
  const hoverLine = s("line", { stroke: "#ece7db", "stroke-opacity": 0.5, "stroke-width": 1, visibility: "hidden" });
  iso.append(hoverLine);
  svg.append(iso,
    s("text", { class: "corner lit", x: L + 8, y: Top + 18 }, "Under the light"),
    s("text", { class: "corner dark", x: W - R - 8, y: H - B - 10, "text-anchor": "end" }, "In the dark"),
    edgeOff && s("text", { class: "isolabel", x: (L + W - R) / 2, y: Top + 18, "text-anchor": "middle" }, edgeOff));

  // points; labels placed greedily, darkest first, wherever they do not collide
  const rad = narrow ? 6 : 7.5;
  const pos = new Map(onMap.map((d) => [d.id, [px(Math.log10(d.views)), py(Math.log10(Math.max(1, d.cohort)))]]));
  const hits = (b) => boxes.some((o) => b[0] < o[2] && b[2] > o[0] && b[1] < o[3] && b[3] > o[1]);
  for (const [x, y] of pos.values()) boxes.push([x - rad - 2, y - rad - 2, x + rad + 2, y + rad + 2]);
  if (state.group !== "none" && state.only !== "all") svg.append(hulls(pos, boxes, hits, { L, R, T: Top, B, W, H }));   // a shape only for the group picked
  const layer = s("g", {});
  for (const d of [...onMap].sort((a, b) => (b.id === state.sel) - (a.id === state.sel) || a.rank - b.rank)) {
    const [x, y] = pos.get(d.id), label = tr(d.name), w = textWidth(label, 6.3) + 4;
    const tries = [[x + rad + 5, y + 4, "start"], [x - rad - 5, y + 4, "end"], [x, y - rad - 6, "middle"], [x, y + rad + 14, "middle"]];
    let lab = null;
    for (const [tx, ty, anchor] of tries) {
      const x0 = anchor === "start" ? tx : anchor === "end" ? tx - w : tx - w / 2;
      const b = [x0, ty - 11, x0 + w, ty + 3];
      if (b[0] < L || b[2] > W - 2 || b[1] < Top || b[3] > H - B) continue;
      if (!hits(b)) { boxes.push(b); lab = s("text", { class: "name", x: tx, y: ty, "text-anchor": anchor }, d.name); break; }
    }
    const node = s("g", { class: "pt" + (d.unk ? " unk" : ""), tabindex: 0, role: "button",
        "aria-label": [label, T("{n} page views per cohort paper", { n: sig2(d.ratio) }), tr(d.tierLabel), state.group !== "none" && tr(groupName(groupOf(d)))].filter(Boolean).join(ZH ? "。" : ". ") },
      s("circle", { class: "ring", cx: x, cy: y, r: rad + 5 }),
      s("circle", { class: "dot", cx: x, cy: y, r: rad, fill: d.unk ? null : "var(--t" + d.tier + ")",
        style: state.group !== "none" ? `stroke:${colourOf(groupOf(d))};stroke-width:2.4` : null }),
      s("text", { class: "tn" + (d.tier >= 3 ? " on-light" : ""), x, y: y + 3.2 }, d.extra ? "–" : d.unk ? "?" : String(d.tier)), lab);
    const show = (ev) => {
      const k = Math.log10(d.ratio), [q0, q1] = lineAt(k);
      for (const [n, v] of [["x1", q0[0]], ["y1", q0[1]], ["x2", q1[0]], ["y2", q1[1]]]) hoverLine.setAttribute(n, v);
      hoverLine.setAttribute("visibility", "visible");
      if (ev) tip.show(`<b>${esc(label)}</b><br>` + [T("{n} page views per cohort paper", { n: sig2(d.ratio) }), T(d.cohort === 0 ? "{views} views · {cohort} cohort papers (drawn at 1)" : "{views} views · {cohort} cohort papers", { views: fmt(d.views), cohort: fmt(d.cohort) }), tr(d.tierLabel)].map(esc).join("<br>"), ev);
      readout.textContent = T("{name}: {n} page views for every cohort paper.", { name: label, n: sig2(d.ratio) }) + (ZH ? "" : " ") + litText(d);
    };
    node.addEventListener("mousemove", show);
    node.addEventListener("focus", () => show(null));
    node.addEventListener("mouseleave", () => { tip.hide(); hoverLine.setAttribute("visibility", "hidden"); });
    node.addEventListener("blur", () => hoverLine.setAttribute("visibility", "hidden"));
    node.addEventListener("click", () => select(d.id));
    node.addEventListener("keydown", (ev) => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); select(d.id); } });
    nodes.set(d.id, node); layer.append(node);
  }
  svg.append(layer);

  // empty space answers too: what a point here would mean
  bg.addEventListener("mousemove", (ev) => {
    const r = svg.getBoundingClientRect(), sx = W / r.width;
    const gx = xl + ((ev.clientX - r.left) * sx - L) / (W - L - R) * (xh - xl);
    const gy = yl + (H - B - (ev.clientY - r.top) * sx) / (H - Top - B) * (yh - yl);
    readout.textContent = T("Here: about {views} page views and {cohort} cohort papers, so {n} views per cohort paper.", { views: sig2(Math.pow(10, gx)), cohort: sig2(Math.pow(10, gy)), n: sig2(Math.pow(10, gx - gy)) });
  });
  chartHost.append(svg);
  paint();
}
function groupName(key) { const g = GROUPINGS[state.group].groups.find((x) => x.key === key); return g ? g.name : ""; }
// One soft shape per group: the convex hull of its points, drawn with a wide round stroke so it pads itself.
function hulls(pos, boxes, hits, f) {
  const layer = s("g", { "clip-path": "url(#plot)", "aria-hidden": "true", style: "pointer-events:none" });
  const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const half = (list) => { const out = []; for (const p of list) { while (out.length >= 2 && cross(out[out.length - 2], out[out.length - 1], p) <= 0) out.pop(); out.push(p); } return out; };
  for (const g of GROUPINGS[state.group].groups) {
    const pts = onMap.filter((d) => groupOf(d) === g.key).map((d) => pos.get(d.id)).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    if (!pts.length) continue;
    const hull = pts.length < 3 ? pts : [...half(pts).slice(0, -1), ...half([...pts].reverse()).slice(0, -1)];
    const col = colourOf(g.key), focus = state.only === g.key, faded = state.only !== "all" && !focus;
    if (faded) continue;                                   // only the picked group gets a shape
    const op = faded ? 0.025 : focus ? 0.18 : 0.07;
    const path = hull.length === 1 ? `M${hull[0][0]} ${hull[0][1]} l0.01 0`
      : "M" + hull.map((p) => p.map((v) => v.toFixed(1)).join(" ")).join(" L") + (hull.length > 2 ? " Z" : "");
    layer.append(s("path", { d: path, fill: hull.length > 2 ? col : "none", "fill-opacity": op,
      stroke: col, "stroke-opacity": op, "stroke-width": 30, "stroke-linejoin": "round", "stroke-linecap": "round" }));
    if (faded) continue;
    const top = hull.reduce((a, b) => (b[1] < a[1] ? b : a)), w = textWidth(tr(g.name), 6.4);
    const x0 = Math.min(Math.max(top[0] - w / 2, f.L + 2), f.W - f.R - w - 2), box = [x0, top[1] - 32, x0 + w, top[1] - 19];
    if (box[1] > f.T && !hits(box)) { boxes.push(box); layer.append(s("text", { class: "glabel", x: x0, y: top[1] - 21, fill: col }, g.name)); }
  }
  return layer;
}
function paint() {
  for (const [id, n] of nodes) {
    const on = shown(byId.get(id));
    n.classList.toggle("sel", id === state.sel); n.classList.toggle("dim", !on);
    n.setAttribute("aria-pressed", String(id === state.sel));
    n.setAttribute("tabindex", on ? "0" : "-1");
    if (on) n.removeAttribute("aria-hidden"); else n.setAttribute("aria-hidden", "true");
  }
}

// ---- ranked list, headline, detail -------------------------------------------------
function drawRank() {
  const list = ranked.filter(shown), logs = onMap.map((d) => Math.log10(d.ratio)), max = Math.max(...logs, 1), min = Math.min(...logs, 0);
  const hadFocus = rankList.contains(document.activeElement);
  const dark = list.filter(inDark).length;
  rankNote.textContent = T("{n} of the {all} shown here are in the dark at this lamp setting. Order: page views for every cohort paper.", { n: dark, all: list.length });
  rankList.textContent = "";
  const heads = state.group === "none" ? [null] : GROUPINGS[state.group].groups.map((g) => g.key);
  for (const key of heads) {
  const part = key === null ? list : list.filter((d) => groupOf(d) === key);
  if (key !== null && part.length) rankList.append(h("li", { class: "ghead" }, h("i", { class: "gsw", style: "background:" + colourOf(key) }), groupName(key), h("span", { class: "muted", text: ` · ${part.length}` })));
  for (const d of part) {
    const wide = 8 + 92 * (Math.log10(d.ratio) - min) / Math.max(0.001, max - min);
    rankList.append(h("li", {}, h("button", { type: "button", class: d.id === state.sel ? "sel" : "", onclick: () => select(d.id), "aria-pressed": String(d.id === state.sel) },
      h("span", { class: "rk", text: d.rank + "." }),
      h("span", {}, h("span", { class: "nm", text: d.name }), h("span", { class: "g-bar", style: `width:${wide.toFixed(0)}%;opacity:${inDark(d) ? 1 : 0.45}` })),
      h("span", { class: "val" }, sig2(d.ratio), h("span", { class: "muted small", text: " · " + tr(inDark(d) ? "dark" : "lit") })))));
  }
  }
  if (!list.length) rankList.append(h("li", { class: "muted small", style: "padding:8px 4px", text: "No exposure in this group has both counts yet." }));
  if (hadFocus) { const b = rankList.querySelector('[aria-pressed="true"]') || rankList.querySelector("button"); if (b) b.focus(); }
}
function drawHeadline() {
  const t = ranked[0]; headline.textContent = "";
  if (!t) return;
  const bold = { name: tr(t.name), views: fmt(t.views), cohort: fmt(t.cohort), n: sig2(t.ratio) };
  const line = tr(t.cohort === 1
    ? "Deepest in the dark: {name}. Its Wikipedia article was opened {views} times in twelve months, and {cohort} paper mentions it together with a cohort design in the title or abstract. That is about {n} page views for every cohort paper."
    : "Deepest in the dark: {name}. Its Wikipedia article was opened {views} times in twelve months, and {cohort} papers mention it together with a cohort design in the title or abstract. That is about {n} page views for every cohort paper.");
  line.split(/(\{\w+\})/).forEach((part) => headline.append(/^\{/.test(part) ? h("b", { text: bold[part.slice(1, -1)] }) : part));
}
function bars(d) {
  const vals = YEARS.map((y) => Number(d.byYear[y]) || 0), max = Math.max(1, ...vals), W = 300, H = 70, bw = 20;
  return s("svg", { class: "g-bars", viewBox: `0 0 ${W} ${H}`, style: "width:100%;max-width:300px;height:auto", role: "img",
      "aria-label": T("Papers per year: {a} in 2015, {b} in 2025", { a: vals[0], b: vals[10] }) },
    vals.map((v, i) => s("rect", { class: i === 10 ? "last" : "", x: 26 + i * 23, y: 52 - (v / max) * 42, width: bw, height: Math.max(1, (v / max) * 42), rx: 2 })),
    s("text", { x: 26, y: 66 }, "2015"), s("text", { x: 276, y: 66, "text-anchor": "end" }, "2025"),
    s("text", { x: 22, y: 52 - (vals[0] / max) * 42 + 4, "text-anchor": "end" }, fmt(vals[0])), s("text", { x: 280, y: 14 }, fmt(vals[10])));
}
function drawSide() {
  const d = byId.get(state.sel); side.textContent = "";
  if (!d || !d.ok) { side.append(h("p", { class: "muted", text: "Select a point on the map." })); return; }
  const g = d.g, mega = MEGA.find((m) => m.id === d.mega);
  const dl = h("dl", { class: "detail", style: "margin:0" });
  const add = (term, ...kids) => dl.append(h("dt", { text: term }), h("dd", {}, ...kids));
  if (d.byYear) add("All papers per year", bars(d));
  if (d.extra) add("Evidence", h("span", { class: "g-chip placeholder", text: "Not yet researched" }),
    h("div", { class: "small muted", style: "margin-top:4px", text: "Added for this map. Its evidence status, outcomes and references have not been looked up yet; only its counts are measured." }));
  else add("Evidence status", h("i", { class: d.unk ? "unk" : "", style: "display:inline-block;width:12px;height:12px;border-radius:50%;vertical-align:-2px;margin-right:6px;border:1px solid rgba(236,231,219,.75);" + (d.unk ? "" : "background:var(--t" + d.tier + ")") }),
    d.tierLabel, " ", h("span", { class: "g-chip sourced", text: "Sourced" }), g.unconfirmed && h("div", { class: "muted small", text: g.unconfirmed }));
  if (!d.extra) {
    add("Who is exposed", g.exposed || "Not stated");
    const outs = (g.outcomes || []).filter(Boolean);
    add("Outcomes raised as a question", outs.length ? outs.map((o) => h("span", { class: "g-chip", text: o })) : "None named yet");
    add("Reference", g.doi ? h("a", { href: "https://doi.org/" + g.doi, target: "_blank", rel: "noopener", text: g.ref || g.doi }) : (g.ref || "No reference opened"));
    add("Formal evaluation", g.evaluation || "None found");
  }
  if (g.iarc) add("In the IARC table", T(g.iarc.relation === "same" ? "Same agent: {agent}, Group {group}, last evaluated {year}" : "Nearest entry: {agent}, Group {group}, last evaluated {year}", { agent: tr(g.iarc.name), group: g.iarc.group, year: g.iarc.year }));
  if (g.chronicLinks != null) add("In the chronic-disease map", T("“{name}”, with {n} links", { name: tr(g.chronic), n: g.chronicLinks }));
  add("How this was measured", h("div", { class: "small" }, "Page views: the English Wikipedia article ", h("code", { text: d.article || "n/a" }), "."),
    h("div", { class: "small", style: "margin-top:4px" }, "Papers: OpenAlex, title or abstract matches", " ", h("code", { text: (d.query || "").replace(/^get the count of works with /, "").replace(/ in the title or abstract by year$/, "") })));
  side.append(h("div", { class: "muted small", text: (mega ? tr(mega.name) + " · " : "") + T("rank {n} of {all}", { n: d.rank, all: ranked.length }) }),
    h("h2", { text: d.name, style: "margin-top:4px" }),
    whatItIs(d),
    h("div", { class: "big-ratio", text: sig2(d.ratio) }),
    h("p", { class: "ratio-words", text: tr("page views for every paper that mentions a cohort design.") + (ZH ? "" : " ") + litText(d) }),
    h("div", { class: "trio" }, h("div", {}, h("b", { text: fmt(d.views) }), h("span", { text: "page views, 12 months" })),
      h("div", {}, h("b", { text: fmt(d.papers) }), h("span", { text: "papers in all" })),
      h("div", {}, h("b", { text: fmt(d.cohort) }), h("span", { text: T("cohort papers ({pct})", { pct: Math.round(100 * d.cohort / Math.max(1, d.papers)) + "%" }) }))),
    dl);
}

function cap(t) { return t ? t[0].toUpperCase() + t.slice(1) : t; }
function sentence(t) { return cap(String(t).trim().replace(/[.。]+$/, "")) + (HAN.test(t) ? "。" : "."); }
// Wikipedia's own short description and the first sentence of its summary, with the link.
function whatItIs(d) {
  const a = d.about;
  if (!a || !(a.description || a.firstSentence)) return h("p", { class: "g-about muted small", text: "No short description was fetched for this exposure." });
  let first = tr(a.firstSentence || "");
  if (first.length > 260) { const cut = first.lastIndexOf(" ", 250); first = first.slice(0, cut > 100 ? cut : 250) + " …"; }
  return h("div", { class: "g-about" },
    a.description && h("p", { class: "about-short", text: sentence(tr(a.description)) }),
    first && h("p", { class: "about-long", text: first }),
    h("p", { class: "about-src" }, ZH ? "译自英文维基百科（CC BY-SA 4.0）：" : "From Wikipedia (CC BY-SA 4.0): ", a.url ? h("a", { href: a.url, target: "_blank", rel: "noopener", text: a.title || d.name }) : (a.title || d.name)));
}

// ---- method and honesty -----------------------------------------------------------
function methodSection() {
  const win = SIG.wikiWindow ? `${String(SIG.wikiWindow[0]).slice(0, 4)}-${String(SIG.wikiWindow[0]).slice(4, 6)} – ${String(SIG.wikiWindow[1]).slice(0, 4)}-${String(SIG.wikiWindow[1]).slice(4, 6)}` : "";
  return h("details", { class: "card method" }, h("summary", { text: "How each number was measured, and what it cannot tell you" }),
    h("ul", {},
      h("li", { text: T("Attention is the number of views of one English Wikipedia article, {window}. It shows interest in the thing, not in its health effects, and a broad article overstates it.", { window: win }) }),
      h("li", { text: T("Papers are works in OpenAlex whose title or abstract matches the search shown. Cohort papers add the filter: {filter}. This is a text match, not a check of study design or quality.", { filter: SIG.cohortFilter }) }),
      h("li", { text: "A position in the dark is a reason to look, not evidence of harm. Under the light does not mean safe." }),
      h("li", { text: "Both axes use log scales, so each step is ten times the last. A diagonal line joins places with the same number of page views per cohort paper." })),
    h("div", { class: "scroll-x" }, h("table", {},
      h("thead", {}, h("tr", {}, h("th", { text: "Exposure" }), h("th", { text: "Wikipedia article" }), h("th", { text: "OpenAlex search" }),
        h("th", { class: "n", text: "Views" }), h("th", { class: "n", text: "Papers" }), h("th", { class: "n", text: "Cohort" }))),
      h("tbody", {}, items.map((d) => h("tr", {}, h("td", { text: d.name }), h("td", { text: d.article || "not fetched" }),
        h("td", {}, d.query ? h("code", { text: d.query.replace(/^get the count of works with /, "").replace(/ in the title or abstract by year$/, "") }) : "not fetched"),
        h("td", { class: "n", text: d.has.views ? fmt(d.views) : "n/a" }), h("td", { class: "n", text: d.has.papers ? fmt(d.papers) : "n/a" }),
        h("td", { class: "n", text: d.has.papers ? fmt(d.cohort) : "n/a" })))))));
}
function honesty() {
  const o = GAP.meta.checks.outcomes, st = GAP.meta.checks.status, r = GAP.meta.checks.reference;
  return h("div", { class: "honesty" }, h("p", {}, h("b", { text: "What is real on this page" })),
    honest("real", "Measured", T("Page views and paper counts are counted, not estimated. {n} of {all} exposures have both counts.", { n: onMap.length, all: items.length })),
    honest("sourced", "Quoted", "What each exposure is: Wikipedia's short description and the first sentence of its page summary, linked to the article."),
    honest("sourced", "Sourced", T("Evidence status, who is exposed, outcomes and references come from research notes. Two AI models then read a downloaded copy of every cited source, separately: both found {ok} of {n} outcomes named there, and a script matched {refOk} of {refN} references against Crossref. The status describes a whole literature, so both readers confirmed it for only {stOk} of {stN}; the rest are research-note judgements. No outside expert has reviewed this page.",
      { ok: o.ok, n: o.claims, refOk: r.ok, refN: r.claims, stOk: st.ok, stN: st.claims })),
    honest("placeholder", "Our choice", T("The choice of {all} exposures and their grouping under six shifts is editorial. {extra} of them have not been researched beyond their counts.", { all: items.length, extra: EXTRA.length })));
}

// ---- wiring ----------------------------------------------------------------------------
function select(id) {
  state.sel = id; update(false);
  const d = byId.get(id); announce.textContent = T("{name}: {n} page views for every cohort paper.", { name: tr(d.name), n: sig2(d.ratio) });
}
addEventListener("hashchange", () => {
  const q = new URLSearchParams(location.hash.slice(1)), x = q.get("x"), e = parseFloat(q.get("edge"));
  if (onMap.some((d) => d.id === x)) state.sel = x;
  readGroup(q);
  state.edge = e >= K_MIN && e <= K_MAX ? e : 3; edgeInput.value = state.edge;
  update();
});
function update(redraw = true) {
  edgeText.textContent = T("{n} views per cohort paper", { n: sig2(Math.pow(10, state.edge)) });
  edgeInput.setAttribute("aria-valuetext", edgeText.textContent);
  if (redraw) { drawFilters(); drawChart(); } else paint();
  drawRank(); drawSide(); saveState();
}
drawHeadline(); update();
let lastW = chartHost.clientWidth;
new ResizeObserver(() => { const w = chartHost.clientWidth; if (Math.abs(w - lastW) > 8) { lastW = w; drawChart(); } }).observe(chartHost);
