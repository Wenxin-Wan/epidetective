// Knowledge Gap Explorer: the five views. Each view has mount(el), run once when its tab opens,
// and draw(), run whenever the selection, the review marks or its own controls change.
(() => {
  const groupSort = (list, f) => {
    const order = new Map();
    list.forEach((x) => { if (!order.has(f(x))) order.set(f(x), order.size); });
    return [...list].sort((a, b) => order.get(f(a)) - order.get(f(b)));
  };
  /** A name in the page's language, cut to about `n` Latin letters (a Chinese character counts as 1.8). */
  const clip = (name, n) => {
    const t = tr(name);
    if (textWidth(t, 1) <= n) return t;
    let cut = "";
    for (const c of t) { if (textWidth(cut + c, 1) > n - 1) break; cut += c; }
    return cut.trimEnd() + "…";
  };
  const pct = (v) => Math.round(v * 100) + "%";
  const set = (el, ...kids) => { el.replaceChildren(); fill(el, null, kids); };
  const checkbox = (ui, prop, label, redraw) => {
    const i = h("input", { type: "checkbox", onchange: (ev) => { ui[prop] = ev.target.checked; redraw(); } });
    i.checked = ui[prop];
    return h("label", {}, i, label);
  };
  const chainsText = (n) => T(n === 1 ? "{n} chain" : "{n} chains", { n });
  const dismissed = (id) => ["known", "no"].includes(X.markOf(id).mark);

  // ================================================================ Map, with chains overlaid
  X.views.map = (() => {
    const ui = { cat: "", min: 0.3, ghosts: true, chains: false, seen: null };
    const CELL = 11, LABEL = 184, HEAD = 134, GAP_PX = 5;
    const OP = { Strong: 1, Moderate: 0.75, Suggestive: 0.5, Weak: 0.3, related: 0.3 };
    const EXPS = groupSort(X.C.exposures, (e) => e.cat), OUTS = groupSort(X.C.outcomes, (o) => o.sys);
    let host, countEl;

    function describe(k) {
      const [e, o] = k.split("|"), c = X.cellAt.get(k), p = X.gapAt.get(k);
      const head = `<b>${esc(tr(X.exp.get(e).name))} → ${esc(tr(X.out.get(o).name))}</b><br>`;
      if (c) return head + esc(T("Held: {grade}, {dir}", { grade: low(c.grade), dir: low(c.dir) }));
      return head + esc([T("No entry. {reason}", { reason: tr(X.TYPE[p.type]) }), p.ghost && T("support {pct}", { pct: pct(p.ghost.score) }), p.bridge && chainsText(p.bridge.n)].filter(Boolean).join(ZH ? "，" : ", "));
    }

    function draw() {
      const rows = EXPS.filter((e) => !ui.cat || e.cat === ui.cat), y = new Map(), x = new Map(), catLabels = [];
      let yy = HEAD, last = null;
      for (const e of rows) {
        if (e.cat !== last) { yy += last === null ? 0 : GAP_PX; catLabels.push([e.cat, yy + 9]); yy += 13; last = e.cat; }
        y.set(e.id, yy); yy += CELL;
      }
      let xx = LABEL; last = null;
      for (const o of OUTS) { if (o.sys !== last) { xx += last === null ? 0 : GAP_PX; last = o.sys; } x.set(o.id, xx); xx += CELL; }
      const W = xx + 10, H = yy + 10;
      const svg = s("svg", { viewBox: `0 0 ${W} ${H}`, width: W, height: H, role: "img", "aria-label": "Risk factors by conditions: links held and gaps" });
      for (const [cat, cy] of catLabels) svg.append(s("text", { x: 4, y: cy, "font-size": 9.5, "font-weight": 700, fill: "var(--muted)" }, cat));
      for (const e of rows) svg.append(s("text", { x: LABEL - 6, y: y.get(e.id) + 8.5, "text-anchor": "end", "font-size": 9 }, clip(e.name, 36)));
      for (const o of OUTS) {
        const cx = x.get(o.id) + 8;
        svg.append(s("text", { x: cx, y: HEAD - 6, "font-size": 9, transform: `rotate(-90 ${cx} ${HEAD - 6})` }, clip(o.name, 27)));
      }
      const box = (k, e, o, attrs) => s("rect", { x: x.get(o) + 0.5, y: y.get(e) + 0.5, width: CELL - 1, height: CELL - 1, "data-k": k, ...attrs });
      for (const c of X.C.cells) {
        if (!y.has(c.e)) continue;
        svg.append(box(X.key(c.e, c.o), c.e, c.o, c.grade === "Conflicting"
          ? { fill: "var(--card)", stroke: "var(--ink)", "stroke-width": 1 } : { fill: "var(--ink)", "fill-opacity": OP[c.grade] ?? 0.3 }));
      }
      const sel = X.state.pair;
      let count = 0;
      for (const p of X.gaps) {
        if (!y.has(p.e)) continue;
        const isSel = sel && sel.e === p.e && sel.o === p.o; // the selected gap is always drawn, whatever the filters say
        const g = p.ghost && (isSel || (ui.ghosts && p.ghost.score >= ui.min)), b = p.bridge && (isSel || ui.chains);
        if (!g && !b) continue;
        count += 1;
        const look = g
          ? { fill: "var(--accent)", "fill-opacity": 0.18 + 0.6 * p.ghost.score, stroke: b ? "var(--cool)" : "var(--accent)", "stroke-width": b ? 1.5 : 1, "stroke-dasharray": b ? null : "2 1.5" }
          : { fill: "var(--cool-soft)", stroke: "var(--cool)", "stroke-width": 1, "stroke-dasharray": "2 1.5" };
        svg.append(box(p.k, p.e, p.o, { ...look, opacity: dismissed(p.id) ? 0.22 : 1, style: "cursor:pointer" }));
        if (X.markOf(p.id).mark === "look") svg.append(s("circle", { cx: x.get(p.o) + CELL / 2, cy: y.get(p.e) + CELL / 2, r: 1.9, fill: "var(--ink)", "pointer-events": "none" }));
      }
      if (sel && y.has(sel.e)) {
        const sx = x.get(sel.o), sy = y.get(sel.e), guide = { stroke: "var(--ink)", "stroke-opacity": 0.3, "pointer-events": "none" };
        svg.append(s("line", { x1: LABEL, x2: sx, y1: sy + CELL / 2, y2: sy + CELL / 2, ...guide }),
          s("line", { x1: sx + CELL / 2, x2: sx + CELL / 2, y1: HEAD, y2: sy, ...guide }),
          s("rect", { id: "xsel", x: sx - 1.5, y: sy - 1.5, width: CELL + 3, height: CELL + 3, fill: "none", stroke: "var(--ink)", "stroke-width": 2, "pointer-events": "none" }));
      }
      svg.addEventListener("click", (ev) => {
        const k = ev.target.getAttribute && ev.target.getAttribute("data-k");
        if (k) { const [e, o] = k.split("|"); X.select({ pair: { e, o } }); }
      });
      svg.addEventListener("mousemove", (ev) => {
        const k = ev.target.getAttribute && ev.target.getAttribute("data-k");
        if (k) tip.show(describe(k), ev); else tip.hide();
      });
      svg.addEventListener("mouseleave", tip.hide);
      set(host, svg);
      countEl.textContent = T("Showing {n} gaps", { n: fmt(count) });
      const pk = sel ? X.key(sel.e, sel.o) : null;
      if (pk !== ui.seen) { // a new selection: bring its cell into view
        ui.seen = pk;
        const mark = svg.querySelector("#xsel");
        if (mark && mark.scrollIntoView) mark.scrollIntoView({ block: "nearest", inline: "nearest" });
      }
    }

    function mount(el) {
      const cats = [...new Set(EXPS.map((e) => e.cat))];
      const sel = h("select", { "aria-label": "Category", onchange: (ev) => { ui.cat = ev.target.value; draw(); } },
        h("option", { value: "", text: "All categories" }), cats.map((c) => h("option", { value: c, text: c })));
      sel.value = ui.cat;
      const minOut = h("span", { class: "num", text: ui.min.toFixed(2) });
      const range = h("input", { type: "range", min: 0, max: 1, step: 0.05, "aria-label": "Minimum neighbour support",
        oninput: (ev) => { ui.min = +ev.target.value; minOut.textContent = ui.min.toFixed(2); draw(); } });
      range.value = ui.min;
      countEl = h("span", { class: "muted" });
      host = h("div", { class: "scroll-x" });
      fill(el, null, [
        h("div", { class: "controls" }, h("label", {}, "Category ", sel), h("label", {}, "Minimum support ", range, minOut),
          checkbox(ui, "ghosts", "predicted by neighbours", draw), checkbox(ui, "chains", "joined by chains", draw), countEl),
        h("p", { class: "swipe", text: "Swipe the map sideways to see every condition." }),
        host,
        h("div", { class: "g-legend" },
          h("span", {}, h("i", { style: "background:var(--ink)" }), "Link held (darker = stronger grade)"),
          h("span", {}, h("i", { style: "background:var(--accent-soft);outline:1px dashed var(--accent)" }), "Predicted by neighbours"),
          h("span", {}, h("i", { style: "background:var(--cool-soft);outline:1px dashed var(--cool)" }), "Joined by chains"),
          h("span", {}, h("i", { style: "background:var(--accent-soft);outline:1.5px solid var(--cool)" }), "Both reasons"),
          h("span", { text: "Dot = you marked it worth a search. Faded = you set it aside." })),
      ]);
    }
    return { mount, draw };
  })();

  // ================================================================ Chains
  X.views.chains = (() => {
    const ui = { a: null, all: false, hideMiddle: true, seen: undefined };
    const STROKE = { Strong: 3, Moderate: 2.2, Suggestive: 1.5, Weak: 1, related: 1, Conflicting: 1 };
    const ROW = 24, NW = 196, NH = 19, xA = 6, xB = 262, xC = 518, W = xC + NW + 6, TOP = 26, LIMIT = 16;
    let host, sel, note, hideBox;

    const byStart = () => {
      const m = new Map();
      for (const p of X.gaps) {
        if (!p.bridge || (ui.hideMiddle && p.bridge.fromTwin)) continue;
        if (!m.has(p.e)) m.set(p.e, []);
        m.get(p.e).push(p);
      }
      return m;
    };
    const curve = (x1, y1, x2, y2) => `M${x1} ${y1}C${(x1 + x2) / 2} ${y1},${(x1 + x2) / 2} ${y2},${x2} ${y2}`;
    function node(x, y, label, opts = {}) {
      const g = s("g", { class: "xnode" + (opts.on ? " on" : ""), transform: `translate(${x} ${y})`, tabindex: opts.click ? 0 : null, role: opts.click ? "button" : null, "aria-label": label },
        s("rect", { width: NW, height: NH, rx: 4 }), s("text", { x: 7, y: 13.5, "font-size": 11 }, clip(label, 32)));
      if (opts.click) {
        g.addEventListener("click", opts.click);
        g.addEventListener("keydown", (ev) => { if (ev.key === "Enter") opts.click(); });
      }
      g.addEventListener("mousemove", (ev) => tip.show(opts.tip || esc(tr(label)), ev));
      g.addEventListener("mouseleave", tip.hide);
      return g;
    }

    function draw() {
      const pair = X.state.pair, pk = pair ? X.key(pair.e, pair.o) : null;
      if (pk !== ui.seen) { // a new selection arrived from elsewhere: follow it
        ui.seen = pk;
        const b = pk && X.bridgeAt.get(pk);
        if (b) { ui.a = pair.e; if (b.fromTwin) ui.hideMiddle = false; }
      }
      hideBox.checked = ui.hideMiddle;
      const m = byStart(), opts = [...m.entries()].sort((p, q) => q[1].length - p[1].length);
      if (!m.has(ui.a)) ui.a = opts.length ? opts[0][0] : null;
      set(sel, opts.map(([e, ps]) => h("option", { value: e, text: `${tr(X.exp.get(e).name)} (${ps.length})` })));
      sel.value = ui.a || "";
      const ps = (m.get(ui.a) || []).slice().sort((p, q) => q.bridge.w - p.bridge.w);
      const selIdx = pair && pair.e === ui.a ? ps.findIndex((p) => p.o === pair.o) : -1;
      const shown = ui.all || selIdx >= LIMIT ? ps : ps.slice(0, LIMIT);
      const mids = [...new Set(shown.flatMap((p) => p.bridge.via.map((v) => v.via)))];
      const H = TOP + Math.max(shown.length, mids.length, 1) * ROW + 8, inner = H - TOP - 8;
      const yC = (i) => TOP + i * ROW, yB = (i) => TOP + (inner - mids.length * ROW) / 2 + i * ROW, yA = TOP + (inner - ROW) / 2, mid = NH / 2;
      const svg = s("svg", { viewBox: `0 0 ${W} ${H}`, width: "100%", style: `min-width:${W - 80}px`, role: "img", "aria-label": "Chains from the chosen risk factor" });
      [["Risk factor", xA], ["Middle condition", xB], ["Condition with no direct entry", xC]].forEach(([t, x]) =>
        svg.append(s("text", { x, y: 12, "font-size": 10.5, fill: "var(--muted)" }, t)));
      if (!ui.a) { set(host, h("p", { class: "muted", text: "No chains under this filter." })); note.replaceChildren(); return; }
      const aName = tr(X.exp.get(ui.a).name), legA = new Map();
      shown.forEach((p) => p.bridge.via.forEach((v) => legA.set(v.via, v)));
      mids.forEach((name, i) => {
        const v = legA.get(name);
        svg.append(s("path", { d: curve(xA + NW, yA + mid, xB, yB(i) + mid), fill: "none", stroke: "var(--cool)", "stroke-width": STROKE[v.g1] || 1, "stroke-dasharray": v.g1 === "Conflicting" ? "3 2" : null, opacity: 0.8 }));
      });
      shown.forEach((p, i) => p.bridge.via.forEach((v) => {
        const on = selIdx === i || (ui.all && pair && p.o === pair.o && p.e === pair.e);
        svg.append(s("path", { d: curve(xB + NW, yB(mids.indexOf(v.via)) + mid, xC, yC(i) + mid), fill: "none", stroke: "var(--cool)", "stroke-width": STROKE[v.g2] || 1,
          "stroke-dasharray": v.g2 === "Conflicting" ? "3 2" : null, opacity: selIdx < 0 || on ? 0.8 : 0.18 }));
      }));
      const selShown = pair && pair.e === ui.a ? shown.findIndex((p) => p.o === pair.o) : -1;
      if (selShown >= 0) { // the implied link arcs over the middle column and lands on the left edge of the chosen condition
        const ey = yC(selShown) + mid, top = Math.max(16, Math.min(yA, ey) - 70);
        svg.append(s("path", { d: `M${xA + NW} ${yA + 4}Q${(xA + NW + xC) / 2} ${top},${xC - 2} ${ey - 3}`, fill: "none", stroke: "var(--accent)", "stroke-width": 1.8, "stroke-dasharray": "5 4" }));
      }
      svg.append(node(xA, yA, aName, { on: true, tip: `<b>${esc(aName)}</b><br>${esc(tr(X.exp.get(ui.a).cat))}` }));
      mids.forEach((name, i) => svg.append(node(xB, yB(i), name, { tip: `<b>${esc(tr(name))}</b><br>${esc(tr("Held both as an outcome and as a risk factor"))}` })));
      shown.forEach((p, i) => svg.append(node(xC, yC(i), p.oName, { on: i === selShown, click: () => X.select({ pair: { e: p.e, o: p.o } }),
        tip: `<b>${esc(tr(p.oName))}</b><br>${esc(T("{chains} via {list}", { chains: chainsText(p.bridge.n), list: listOf(p.bridge.via.map((v) => v.via)) }))}` })));
      set(host, svg);
      set(note, T(ps.length === 1 ? "{e} reaches {n} condition with no direct entry. " : "{e} reaches {n} conditions with no direct entry. ", { e: aName, n: ps.length }),
        ps.length > LIMIT ? h("button", { type: "button", text: ui.all ? T("Show the strongest {n}", { n: LIMIT }) : T("Show all {n}", { n: ps.length }), onclick: () => { ui.all = !ui.all; draw(); } }) : null);
    }

    function mount(el) {
      sel = h("select", { "aria-label": "Risk factor", onchange: (ev) => { ui.a = ev.target.value; ui.all = false; draw(); } });
      hideBox = h("input", { type: "checkbox", onchange: (ev) => { ui.hideMiddle = ev.target.checked; draw(); } });
      host = h("div", { class: "scroll-x" });
      note = h("p", { class: "small muted" });
      fill(el, null, [
        h("div", { class: "controls" }, h("label", {}, "Risk factor ", sel), h("label", {}, hideBox, "hide chains that start from a middle condition")),
        host, note,
        h("div", { class: "g-legend" },
          h("span", {}, h("i", { style: "background:var(--cool)" }), "Stored link (thicker = stronger grade)"),
          h("span", {}, h("i", { style: "background:none;outline:1px dashed var(--accent)" }), "Implied link, not in the map")),
      ]);
    }
    return { mount, draw };
  })();

  // ================================================================ Waiting room
  X.views.waiting = (() => {
    const ui = { q: "", group: "both", onlyNone: false };
    const STEP = 9, SQ = 7, WRAP = 55;
    let chartHost, countEl, siteHost, groupBtns;

    function drawChart() {
      const list = X.waiting.filter((a) => ui.group === "both" || a.group === ui.group);
      const years = [...new Set(list.map((a) => a.year))].sort((a, b) => a - b), q = ui.q.trim().toLowerCase();
      const cols = [];
      let x = 8;
      for (const yr of years) {
        const as = list.filter((a) => a.year === yr), n = Math.ceil(as.length / WRAP);
        cols.push({ yr, as, x, n }); x += n * STEP + 7;
      }
      const base = WRAP * STEP, W = x + 8, H = base + 44;
      const svg = s("svg", { viewBox: `0 0 ${W} ${H}`, width: "100%", style: `min-width:${Math.min(W, 640)}px`, role: "img", "aria-label": "Agents without a firm verdict, by year of last evaluation" });
      let hits = 0;
      for (const col of cols) {
        col.as.forEach((a, i) => {
          const hit = !q || a.name.toLowerCase().includes(q) || tr(a.name).includes(q), on = X.state.agent === a.name, look = X.markOf(a.id).mark === "look";
          if (hit) hits += 1;
          svg.append(s("rect", { x: col.x + Math.floor(i / WRAP) * STEP, y: base - (i % WRAP) * STEP, width: SQ, height: SQ, "data-i": a.i, style: "cursor:pointer",
            fill: on ? "var(--ink)" : look ? "var(--accent)" : a.group === "3" ? "var(--card)" : "var(--accent-soft)",
            stroke: on ? "var(--ink)" : "var(--accent)", "stroke-dasharray": a.group === "3" && !on && !look ? "2 1.2" : null,
            opacity: hit ? (X.markOf(a.id).mark === "no" ? 0.35 : 1) : 0.12 }));
        });
        const lx = col.x + (col.n * STEP) / 2, ly = base + 22;
        svg.append(s("text", { x: lx, y: ly, "font-size": 9.5, "text-anchor": "end", fill: "var(--muted)", transform: `rotate(-60 ${lx} ${ly})` }, String(col.yr)));
      }
      const hitOf = (ev) => { const i = ev.target.getAttribute && ev.target.getAttribute("data-i"); return i == null ? null : X.agents[+i]; };
      svg.addEventListener("click", (ev) => { const a = hitOf(ev); if (a) X.select({ agent: a.name }); });
      svg.addEventListener("mousemove", (ev) => { const a = hitOf(ev); if (a) tip.show(`<b>${esc(tr(a.name))}</b><br>${esc(T("Group {group}, last evaluated {year}", { group: a.group, year: a.year }))}`, ev); else tip.hide(); });
      svg.addEventListener("mouseleave", tip.hide);
      set(chartHost, svg);
      countEl.textContent = q ? T("{n} of {all} match", { n: fmt(hits), all: fmt(list.length) }) : T("{n} agents", { n: fmt(list.length) });
      for (const [k, btn] of Object.entries(groupBtns)) btn.setAttribute("aria-pressed", String(ui.group === k));
    }

    function drawSites() {
      const sites = X.K.sites.filter((x) => !ui.onlyNone || x.sufficient === 0);
      const squares = (n, cls) => Array.from({ length: n }, () => h("i", { class: "sq " + cls }));
      set(siteHost, sites.map((x) => h("button", { type: "button", class: "rowbtn siterow" + (X.state.site === x.name ? " on" : ""), onclick: () => X.select({ site: x.name }) },
        h("span", { text: x.name }), h("span", {}, squares(x.sufficient, "suf"), squares(x.limited, "lim")), h("span", { class: "num muted", text: `${x.sufficient} · ${x.limited}` }))));
    }
    const draw = () => { drawChart(); drawSites(); };

    function mount(el) {
      const c = GAP.meta.counts, none = X.K.sites.filter((x) => x.sufficient === 0).length;
      const search = h("input", { type: "search", placeholder: "Search agent names", "aria-label": "Search agent names", oninput: (ev) => { ui.q = ev.target.value; drawChart(); } });
      search.value = ui.q;
      groupBtns = Object.fromEntries([["both", "Both"], ["3", "Group 3 only"], ["2B", "Group 2B only"]].map(([k, label]) =>
        [k, h("button", { type: "button", text: label, onclick: () => { ui.group = k; drawChart(); } })]));
      countEl = h("span", { class: "muted" });
      chartHost = h("div", { class: "scroll-x" });
      siteHost = h("div");
      fill(el, null, [
        h("h2", { text: "Causes waiting for a verdict" }),
        h("div", { class: "stats" },
          h("div", {}, h("b", { class: "big", text: fmt(c.group3) }), h("span", { text: "Group 3 agents (not classifiable)" })),
          h("div", {}, h("b", { class: "big", text: fmt(c.group3Before2000) }), h("span", { text: "of those last evaluated before 2000" })),
          h("div", {}, h("b", { class: "big", text: fmt(X.waiting.length - c.group3) }), h("span", { text: "Group 2B agents (possibly carcinogenic)" }))),
        h("div", { class: "controls" }, search, Object.values(groupBtns), countEl),
        h("div", { class: "g-legend" },
          h("span", {}, h("i", { style: "background:var(--card);outline:1px dashed var(--accent)" }), "Group 3"),
          h("span", {}, h("i", { style: "background:var(--accent-soft);outline:1px solid var(--accent)" }), "Group 2B"),
          h("span", {}, h("i", { style: "background:var(--accent)" }), "You marked it worth re-evaluating"),
          h("span", { text: "One square per agent, placed at the year of its last evaluation." })),
        ZH ? h("p", { class: "small muted", text: "Agents without a Chinese name on this site keep the English name IARC uses." }) : null,
        chartHost,
        h("h2", { style: "margin-top:22px", text: "Cancers waiting for a cause" }),
        h("div", { class: "controls" }, checkbox(ui, "onlyNone", T("only the {n} sites with no agent at sufficient evidence", { n: none }), drawSites),
          h("span", { class: "g-legend", style: "margin:0" }, h("span", {}, h("i", { class: "sq suf" }), "sufficient"), h("span", {}, h("i", { class: "sq lim" }), "limited"))),
        siteHost,
        h("h2", { style: "margin-top:22px" }, "Trends waiting for an explanation ", h("span", { class: "g-chip sourced", text: "Sourced" })),
        h("div", { class: "wall" }, GAP.curated.trends.map((t) => h("div", { class: "card qcard" },
          h("p", { class: "q", text: t.name }), h("p", { class: "small", text: t.where }),
          h("p", { class: "small" }, t.candidates.length ? t.candidates.map((x) => [h("span", { class: "g-chip", text: x }), " "]) : h("span", { class: "muted", text: "No candidate confirmed in this pass" })),
          h("p", { class: "small muted", text: T("Missing: {what}", { what: tr(t.missing) }) }),
          h("p", { class: "small" }, h("a", { href: "https://doi.org/" + t.doi, text: t.ref }))))),
      ]);
    }
    return { mount, draw };
  })();

  // ================================================================ Gap list (the working surface)
  X.views.list = (() => {
    const ui = { type: "all", cat: "", q: "", mark: "all", n: 60 };
    let body, countEl, typeBtns;
    const rows = () => {
      const q = ui.q.trim().toLowerCase();
      return X.gaps.filter((p) => (ui.type === "all" || p.type === ui.type) && (!ui.cat || p.cat === ui.cat)
        && (!q || `${p.eName} ${p.oName} ${tr(p.eName)} ${tr(p.oName)}`.toLowerCase().includes(q))
        && (ui.mark === "all" || (ui.mark === "none" ? !X.markOf(p.id).mark : X.markOf(p.id).mark === ui.mark)));
    };
    function draw() {
      const all = rows(), k = X.state.pair ? X.key(X.state.pair.e, X.state.pair.o) : null;
      countEl.textContent = T("{n} of {all} gaps", { n: fmt(all.length), all: fmt(X.gaps.length) });
      for (const [t, btn] of Object.entries(typeBtns)) btn.setAttribute("aria-pressed", String(ui.type === t));
      set(body,
        h("div", { class: "grow ghead" }, h("span", { text: "#" }), h("span", { text: "Risk factor → condition" }), h("span", { text: "Reason" }), h("span", { class: "opt", text: "Support" }), h("span", { class: "opt", text: "Chains" }), h("span", { text: "Your mark" })),
        all.slice(0, ui.n).map((p) => h("button", { type: "button", class: "rowbtn grow" + (p.k === k ? " on" : ""), onclick: () => X.select({ pair: { e: p.e, o: p.o } }) },
          h("span", { class: "num muted", text: p.rank }), h("span", { text: `${tr(p.eName)} → ${tr(p.oName)}` }),
          h("span", {}, h("span", { class: "g-chip " + (p.type === "both" ? "gap" : ""), text: X.TYPE[p.type] })),
          h("span", { class: "num opt", text: p.ghost ? pct(p.ghost.score) : "" }), h("span", { class: "num opt", text: p.bridge ? p.bridge.n : "" }),
          h("span", { class: "small", text: X.MARK_LABEL[X.markOf(p.id).mark] || "" }))),
        all.length > ui.n ? h("p", {}, h("button", { type: "button", text: T("Show {n} more", { n: Math.min(60, all.length - ui.n) }), onclick: () => { ui.n += 60; draw(); } })) : null,
        all.length ? null : h("p", { class: "muted", text: "No gap matches these filters." }));
    }
    function mount(el) {
      const cats = [...new Set(X.gaps.map((p) => p.cat))].sort();
      typeBtns = Object.fromEntries([["all", "All"], ["both", "Both reasons"], ["ghost", "Neighbours only"], ["chain", "Chains only"]].map(([t, label]) =>
        [t, h("button", { type: "button", text: label, onclick: () => { ui.type = t; ui.n = 60; draw(); } })]));
      const cat = h("select", { "aria-label": "Category", onchange: (ev) => { ui.cat = ev.target.value; ui.n = 60; draw(); } },
        h("option", { value: "", text: "All categories" }), cats.map((c) => h("option", { value: c, text: c })));
      cat.value = ui.cat;
      const mark = h("select", { "aria-label": "Your mark", onchange: (ev) => { ui.mark = ev.target.value; ui.n = 60; draw(); } },
        [["all", "Any mark"], ["none", "Not yet marked"], ["look", "Worth a literature search"], ["known", "Probably a known null"], ["no", "Not plausible"]].map(([v, t]) => h("option", { value: v, text: t })));
      mark.value = ui.mark;
      const q = h("input", { type: "search", placeholder: "Filter by name", "aria-label": "Filter by name", oninput: (ev) => { ui.q = ev.target.value; ui.n = 60; draw(); } });
      q.value = ui.q;
      countEl = h("span", { class: "muted" });
      body = h("div");
      fill(el, null, [
        h("div", { class: "controls" }, Object.values(typeBtns), cat, mark, q, countEl,
          h("button", { type: "button", text: "Download CSV", onclick: () => X.download("knowledge-gaps.csv", X.gapsCsv()) })),
        h("p", { class: "small muted", text: "Every pair the chronic-disease map does not hold but has a reason to look at, in order of neighbour support plus the weight of the chains. The order is a first, simple rule, not a judgement of importance." }),
        body,
      ]);
    }
    return { mount, draw };
  })();

  // ================================================================ My questions
  X.views.asked = (() => {
    let box;
    function draw() {
      const list = X.asked();
      set(box, list.length ? list.map((q) => {
        const res = X.lookup(q.exposure, q.outcome);
        return h("div", { class: "card qcard" },
          h("p", { class: "q", text: q.outcome ? `${q.exposure} + ${q.outcome}` : q.exposure }),
          h("p", {}, h("span", { class: "g-chip " + X.STATUS[res.status].cls, text: X.STATUS[res.status].label })),
          res.lines.map((l) => h("p", { class: "small", text: l })),
          h("p", {}, res.target ? h("button", { type: "button", class: "small", text: "Open what the map has", onclick: () => X.select(res.target) }) : null, " ",
            h("button", { type: "button", class: "small", text: "Remove", onclick: () => X.forget(q) })));
      }) : h("p", { class: "muted", text: "Nothing yet. Questions you ask in the box at the top are listed here." }));
    }
    function mount(el) {
      box = h("div", { class: "wall" });
      fill(el, null, [h("p", { class: "small muted", text: "The questions you asked, each looked up in the maps as they are now. The list is kept in this browser and is not sent anywhere." }), box]);
    }
    return { mount, draw };
  })();
})();
