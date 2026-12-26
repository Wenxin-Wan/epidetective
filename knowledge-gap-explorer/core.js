// Knowledge Gap Explorer: one registry of gaps, one selection, one store of the reader's own marks.
// Loads after data.js and lib.js. The views are in views.js.
const X = (() => {
  const C = GAP.chronic, K = GAP.cancer, NOW = 2026;
  const key = (e, o) => e + "|" + o;
  const exp = new Map(C.exposures.map((e) => [e.id, e]));
  const out = new Map(C.outcomes.map((o) => [o.id, o]));
  const cellAt = new Map(C.cells.map((c) => [key(c.e, c.o), c]));
  const ghostAt = new Map(C.ghosts.map((g) => [key(g.e, g.o), g]));
  const bridgeAt = new Map(C.bridges.map((b) => [key(b.a, b.c), b]));
  const tally = (rows, f) => rows.reduce((m, r) => m.set(f(r), (m.get(f(r)) || 0) + 1), new Map());
  const expDeg = tally(C.cells, (c) => c.e), outDeg = tally(C.cells, (c) => c.o);

  // ---------------------------------------------------------------- the registry
  // Every pair the chronic map does not hold but has a reason to look at.
  const TYPE = { both: "Neighbours and chains", ghost: "Neighbours", chain: "Chains" };
  const gaps = [...new Set([...ghostAt.keys(), ...bridgeAt.keys()])].map((k) => {
    const [e, o] = k.split("|"), g = ghostAt.get(k) || null, b = bridgeAt.get(k) || null;
    return {
      id: "P:" + k, k, e, o, eName: exp.get(e).name, oName: out.get(o).name, cat: exp.get(e).cat, sys: out.get(o).sys,
      type: g && b ? "both" : g ? "ghost" : "chain", ghost: g, bridge: b,
      priority: pairPriority({
        support: g ? g.score : 0, rowShare: g ? g.row : 0, colShare: g ? g.col : 0,
        chains: b ? b.n : 0, chainWeight: b ? b.w : 0, fromMiddle: b ? b.fromTwin : false,
        exposureLinks: expDeg.get(e) || 0, outcomeLinks: outDeg.get(o) || 0,
      }),
    };
  }).sort((a, b) => b.priority - a.priority || a.eName.localeCompare(b.eName));
  gaps.forEach((p, i) => { p.rank = i + 1; });
  const gapAt = new Map(gaps.map((p) => [p.k, p]));

  // ---------------------------------------------------------------- the cancer side
  const GROUP_WORDS = { "1": "carcinogenic to humans", "2A": "probably carcinogenic", "2B": "possibly carcinogenic", "3": "not classifiable" };
  const agents = K.agents.map(([name, group, year], i) => ({ i, id: "A:" + name, name, group, year }));
  const agentByName = new Map(agents.map((a) => [a.name, a]));
  const waiting = agents.filter((a) => a.group === "3" || a.group === "2B");
  const sitesOfAgent = new Map(), agentsOfSite = new Map(), siteLink = new Map();
  for (const [a, site, ev] of K.links) {
    if (!sitesOfAgent.has(a)) sitesOfAgent.set(a, []);
    if (!agentsOfSite.has(site)) agentsOfSite.set(site, []);
    sitesOfAgent.get(a).push({ site, ev });
    agentsOfSite.get(site).push({ agent: a, ev });
    siteLink.set(a + "|" + site, ev);
  }
  const norm = (t) => String(t).toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
  const agentByNorm = new Map(agents.map((a) => [norm(a.name), a]));
  const expByNorm = new Map(C.exposures.map((e) => [norm(e.name), e]));
  /** The IARC agent with exactly the same name as a chronic risk factor, if there is one. */
  const iarcFor = (eid) => agentByNorm.get(norm(exp.get(eid).name)) || null;

  // ---------------------------------------------------------------- review marks (kept in this browser)
  const MARKS = {
    pair: [["look", "Worth a literature search"], ["known", "Probably a known null"], ["no", "Not plausible"]],
    agent: [["look", "Worth re-evaluating"], ["no", "Low priority"]],
  };
  const MARK_LABEL = Object.fromEntries([...MARKS.pair, ...MARKS.agent].reverse());
  const TKEY = "gapExplorer.review.v1";
  let review = {};
  try { review = JSON.parse(localStorage.getItem(TKEY)) || {}; } catch (err) { review = {}; }
  const markOf = (id) => review[id] || {};
  function setMark(id, patch) {
    const next = { ...markOf(id), ...patch, at: new Date().toISOString().slice(0, 10) };
    if (!next.mark && !next.note) delete review[id]; else review[id] = next;
    try { localStorage.setItem(TKEY, JSON.stringify(review)); } catch (err) { /* the page still works */ }
    emit();
  }

  // ---------------------------------------------------------------- selection, view and address bar
  const state = { view: "map", pair: null, agent: null, site: null };
  const subs = [];
  const on = (fn) => subs.push(fn);
  function writeHash() {
    const q = new URLSearchParams({ v: state.view });
    if (state.pair) q.set("p", key(state.pair.e, state.pair.o));
    if (state.agent) q.set("a", state.agent);
    if (state.site) q.set("s", state.site);
    try { history.replaceState(null, "", "#" + q.toString()); } catch (err) { /* file previews may refuse */ }
  }
  function readHash() {
    const q = new URLSearchParams(location.hash.slice(1));
    if (q.get("v")) state.view = q.get("v");
    const p = (q.get("p") || "").split("|");
    if (p.length === 2 && exp.has(p[0]) && out.has(p[1])) state.pair = { e: p[0], o: p[1] };
    if (agentByName.has(q.get("a"))) state.agent = q.get("a");
    if (agentsOfSite.has(q.get("s"))) state.site = q.get("s");
  }
  function emit() { writeHash(); subs.forEach((fn) => fn()); }
  /** Select one thing (a pair, an agent or a cancer site) and optionally switch view. */
  function select(sel) {
    state.pair = sel.pair || null; state.agent = sel.agent || null; state.site = sel.site || null;
    if (sel.view) state.view = sel.view;
    emit();
  }
  const setView = (v) => { state.view = v; emit(); };

  // ---------------------------------------------------------------- lookup: the front door
  const STOP = new Set("and of the in to as a an for with or by use cancer disease risk factor exposure is my does do are bad".split(" "));
  const tokens = (txt) => String(txt).toLowerCase().replace(/\bnon[- ]/g, "non").replace(/[^a-z0-9]+/g, " ").split(" ")
    .filter((w) => w && !STOP.has(w)).map((w) => (w.length > 3 ? w.replace(/s$/, "") : w));
  const indexOf = (list, nameOf, linksOf) => list.map((item) => ({
    item, name: nameOf(item), toks: new Set(tokens(nameOf(item))), links: linksOf(item),
    other: ((window.GAP_WORDS || {})[nameOf(item)] || []).map(tokens).filter((w) => w.length) }));
  const IDX = {
    chronicExp: indexOf(C.exposures, (x) => x.name, (x) => expDeg.get(x.id) || 0),
    chronicOut: indexOf(C.outcomes, (x) => x.name, (x) => outDeg.get(x.id) || 0),
    agents: indexOf(agents, (x) => x.name, (x) => (sitesOfAgent.get(x.name) || []).length),
    sites: indexOf(K.sites, (x) => x.name, (x) => (agentsOfSite.get(x.name) || []).length),
  };
  // Chinese questions: names are compared by characters, against the Chinese names and everyday words in zh.js.
  const ZH_FILLER = /[\s，。？?、,.（）()]|是否|会不会|会|导致|引起|增加|风险|有关|关系|关联|吗|和|与|的/g;
  const zhKey = (txt) => String(txt).replace(ZH_FILLER, "").toLowerCase();
  const pairsOf = (txt) => new Set(Array.from({ length: Math.max(0, txt.length - 1) }, (_, i) => txt.slice(i, i + 2)));
  const zhNames = new Map();
  /** The Chinese name of an entry and its other Chinese words, each with a flag: is it one of the other words? */
  function zhNamesOf(name) {
    if (!zhNames.has(name)) {
      const words = [tr(name), ...((window.GAP_ZH && window.GAP_ZH.words[name]) || [])].filter((w) => HAN.test(w));
      zhNames.set(name, words.flatMap((w, i) => [w, w.replace(/（.*?）/g, "")].map((x) => [zhKey(x), i > 0])).filter(([x]) => x));
    }
    return zhNames.get(name);
  }
  function matchZh(text, index, keep) {
    const q = zhKey(text), qp = pairsOf(q);
    if (!q) return [];
    return index.map((c) => {
      let score = 0, cost = Infinity, loose = false;
      for (const [name, other] of zhNamesOf(c.name)) {
        if (name.includes("非" + q) || (q === "糖" && name.includes("糖尿病")) || (q === "盐" && name.includes("酸盐"))) continue;   // 非霍奇金 is not 霍奇金
        let sc = 0, co = Math.abs(name.length - q.length) / 2 - Math.log(c.links + 1);
        if (name === q) { sc = 1; co = -10; }
        else if ((name.length > 1 && q.includes(name)) || (q.length > 1 && name.includes(q))) sc = 1;
        else if (q.length === 1 && name.includes(q) && !other) { sc = 1; co += name.startsWith(q) ? 0 : 1; }
        else if (qp.size) sc = [...pairsOf(name)].filter((p) => qp.has(p)).length / qp.size * 0.99;
        const near = other || sc < 1 || (q.length === 1 && !name.startsWith(q));
        if (other) sc *= 0.98;                                        // an entry's own name comes first
        if (sc > score || (sc === score && co < cost)) { score = sc; cost = co; loose = near; }
      }
      return { ...c, score, cost, loose };
    }).filter((c) => c.score >= 0.5).sort((a, b) => b.score - a.score || a.cost - b.cost).slice(0, keep);
  }
  /** Best matches for free text: share of the query's words found, then the fewest extra words,
   *  where every e-fold (about 2.7x) more links the map holds for a name cancels one extra word. */
  function match(text, index, keep = 4) {
    if (HAN.test(text)) return matchZh(text, index, keep);
    const q = tokens(text);
    if (!q.length) return [];
    return index.map((c) => {
      const hit = q.filter((w) => c.toks.has(w)), links = Math.log(c.links + 1);
      let best = { score: hit.length / q.length, long: hit.some((w) => w.length >= 4) || hit.length === q.length, cost: c.toks.size - hit.length - links, loose: hit.length < q.length };
      // An everyday word counts only whole: all of it is in the question, or all of the question is in it.
      for (const w of c.other) {
        const inQ = w.filter((x) => q.includes(x)).length, whole = inQ === w.length, all = q.every((x) => w.includes(x));
        if (!whole && !all) continue;
        const score = 0.98 * (all ? 1 : inQ / q.length), cost = w.length - inQ - links;
        if (score > best.score || (score === best.score && (cost < best.cost || !best.long))) best = { score, cost, loose: true, long: whole || w.some((x) => x.length >= 4 && q.includes(x)) };
      }
      return { ...c, ...best };
    }).filter((c) => c.score >= 0.5 && c.long)
      .sort((a, b) => b.score - a.score || a.cost - b.cost || a.toks.size - b.toks.size).slice(0, keep);
  }
  const STATUS = {
    answered: { label: "Answered in the map", cls: "real" },
    predicted: { label: "Predicted gap", cls: "gap" },
    declared: { label: "Declared unknown", cls: "sourced" },
    unjoined: { label: "Both known, never joined", cls: "" },
    blind: { label: "Not in either map", cls: "blind" },
  };
  /** Of the equally good word matches for the disease, take the one the chosen exposure has the strongest entry for. */
  const fitTo = (cands, strength) => cands.filter((c) => c.score === cands[0].score)
    .reduce((best, c) => (strength(c) > strength(best) ? c : best), cands[0]);
  const EV_RANK = { Sufficient: 2, Limited: 1 };
  const inGroup = (a) => T("{agent} is in IARC Group {group} ({meaning}), last evaluated in {year}.", { agent: tr(a.name), group: a.group, meaning: tr(GROUP_WORDS[a.group]), year: a.year });
  /** Among the equally good matches (an everyday word counts as good as a name here), the first that has an entry with the other side; else the first. */
  const firstWith = (cands, has) => cands.filter((c) => c.score >= cands[0].score - 0.03).find(has) || cands[0];
  const topOf = (cands) => cands.filter((c) => c.score === cands[0].score);
  const CANCER_WORD = /cancer|carcinom|tumou?r|lymphom|leuka?em|melanom|myelom|sarcom|mesotheliom|癌|瘤|白血病/i;
  /** Look one question up. Returns { status, lines, alt, target }. When a word was not an entry's own name, the
   *  first lines say which entry it was read as, so a reader can tell an answer from a near miss. */
  function lookup(expText, outText) {
    const read = [], res = findPair(expText, outText, (text, c) => {
      if (c && c.loose) read.push(T("“{text}” was read as {name}.", { text: text.trim(), name: tr(c.name) }));
      return c;
    });
    return { ...res, lines: [...read, ...res.lines] };
  }
  function findPair(expText, outText, reads) {
    const all = (text, index) => match(text, index, 60);
    const ce = all(expText, IDX.chronicExp), co = CANCER_WORD.test(outText) ? [] : all(outText, IDX.chronicOut);
    const ag = all(expText, IDX.agents), si = match(outText, IDX.sites, 60);
    const chronicOk = ce.length && co.length, cancerOk = ag.length && si.length;
    const agent = cancerOk && firstWith(ag, (a) => topOf(si).some((x) => siteLink.has(a.name + "|" + x.name))), agentHas = agent && topOf(si).some((x) => siteLink.has(agent.name + "|" + x.name));
    // Without an entry, the exposure goes to the map that names it best: "salt" is a food before it is a dye salt.
    const agentFits = agentHas || !ce.length || !ag.length || ag[0].score > ce[0].score || (ag[0].score === ce[0].score && ag[0].cost <= ce[0].cost);
    const useCancer = cancerOk && agentFits && (!chronicOk || ag[0].score + si[0].score > ce[0].score + co[0].score);
    // The name the answer below uses, in the same order as the branches; "Other matches" never repeats it.
    const used = reads(expText, useCancer ? agent
      : chronicOk ? firstWith(ce, (e) => topOf(co).some((o) => cellAt.has(key(e.item.id, o.item.id)))) : ce.length && si.length ? ce[0] : ag[0] || ce[0]);
    const alt = [...new Set([...ce.slice(0, 4), ...ag.slice(0, 4)].map((c) => c.name))].filter((n) => n !== used?.name).slice(0, 3);
    if (useCancer) {
      const a = used.item, site = reads(outText, fitTo(si, (c) => EV_RANK[siteLink.get(a.name + "|" + c.name)] || 0)).name, ev = siteLink.get(a.name + "|" + site);
      const target = { agent: a.name, view: "waiting" };
      if (ev) return { status: "answered", alt, target, lines: [T("{agent} and {site}: {level} evidence in humans (IARC Group {group}, last evaluated {year}).", { agent: tr(a.name), site: tr(site), level: low(ev), group: a.group, year: a.year })] };
      if (a.group === "3" || a.group === "2B") return { status: "declared", alt, target, lines: [inGroup(a), T("No entry links it to {site}.", { site: tr(site) })] };
      return { status: "unjoined", alt, target, lines: [T("{agent} is in IARC Group {group}, but the table has no entry linking it to {site}.", { agent: tr(a.name), group: a.group, site: tr(site) })] };
    }
    if (chronicOk) {
      const e = used.item, o = reads(outText, fitTo(co, (c) => (cellAt.has(key(e.id, c.item.id)) ? 2 : gapAt.has(key(e.id, c.item.id)) ? 1 : 0))).item, k = key(e.id, o.id), c = cellAt.get(k), g = gapAt.get(k);
      const target = { pair: { e: e.id, o: o.id }, view: "map" }, en = { e: tr(e.name), o: tr(o.name) };
      if (c) return { status: "answered", alt, target, lines: [T("{e} and {o}: graded {grade}, {dir}.", { ...en, grade: low(c.grade), dir: low(c.dir) })] };
      if (g) return { status: "predicted", alt, target, lines: [T("{e} and {o} have no entry, but the map around them points here ({reason}).", { ...en, reason: low(TYPE[g.type]) })] };
      return { status: "unjoined", alt, target, lines: [T("{e} and {o} are both in the chronic-disease map. Nothing links them and nothing nearby predicts a link.", en)] };
    }
    if (ce.length && si.length) return { status: "unjoined", alt, target: { site: si[0].name, view: "waiting" }, lines: [T("{e} is in the chronic-disease map and {site} is in the cancer map. The two maps are not joined, so the pair cannot be looked up.", { e: tr(ce[0].name), site: tr(si[0].name) })] };
    if (ag.length) {
      const a = ag[0].item, declared = a.group === "3" || a.group === "2B";
      return { status: declared ? "declared" : "unjoined", alt, target: { agent: a.name, view: "waiting" }, lines: [inGroup(a), outText ? T("The disease “{text}” was not found for it.", { text: outText }) : "No disease was named."] };
    }
    if (ce.length) return { status: "unjoined", alt, target: null, lines: [T("{e} is in the chronic-disease map.", { e: tr(ce[0].name) }), outText ? T("The disease “{text}” is not.", { text: outText }) : "No disease was named."] };
    return { status: "blind", alt: [], target: null, lines: [T("Nothing in either map matches “{text}”.", { text: expText })] };
  }

  // ---------------------------------------------------------------- the reader's own questions (kept in this browser)
  const QKEY = "gapExplorer.asked.v1";
  let asked = [];
  try { asked = (JSON.parse(localStorage.getItem(QKEY)) || []).filter((q) => q && q.exposure); } catch (err) { asked = []; }
  function saveAsked() { try { localStorage.setItem(QKEY, JSON.stringify(asked)); } catch (err) { /* the page still works */ } }
  /** Look a question up, remember it when it is new, and select what it points at, or nothing. */
  function ask(expText, outText, { remember = true } = {}) {
    expText = expText.trim(); outText = (outText || "").trim();
    if (!expText) return null;
    const res = lookup(expText, outText);
    if (remember && !asked.some((q) => q.exposure === expText && q.outcome === outText)) { asked.unshift({ exposure: expText, outcome: outText }); saveAsked(); }
    select(res.target || {});                    // nothing found: close the previous answer
    return res;
  }
  const forget = (q) => { asked = asked.filter((x) => x !== q); saveAsked(); emit(); };

  // ---------------------------------------------------------------- export
  const csvCell = (v) => { const t = v == null ? "" : String(v); return /[",\n]/.test(t) ? '"' + t.replace(/"/g, '""') + '"' : t; };
  function gapsCsv() {
    const head = ["rank", "risk_factor", "category", "condition", "body_system", "reason", "neighbour_support", "row_share", "column_share", "chains", "chain_weight", "via", "my_mark", "my_note", ...(ZH ? ["risk_factor_zh", "condition_zh"] : [])];
    const rows = gaps.map((p) => [p.rank, p.eName, p.cat, p.oName, p.sys, TYPE[p.type], p.ghost ? p.ghost.score : "", p.ghost ? p.ghost.row : "", p.ghost ? p.ghost.col : "",
      p.bridge ? p.bridge.n : "", p.bridge ? p.bridge.w : "", p.bridge ? p.bridge.via.map((v) => v.via).join("; ") : "", MARK_LABEL[markOf(p.id).mark] || "", markOf(p.id).note || "", ...(ZH ? [tr(p.eName), tr(p.oName)] : [])]);
    return [head, ...rows].map((r) => r.map(csvCell).join(",")).join("\n") + "\n";
  }
  function download(name, text, mime = "text/csv") {
    const a = h("a", { href: URL.createObjectURL(new Blob([ZH && mime === "text/csv" ? "\ufeff" + text : text], { type: mime })), download: name });
    document.body.append(a); a.click(); a.remove();
  }

  // ---------------------------------------------------------------- the detail panel
  const pct = (v) => Math.round(v * 100) + "%";
  const chip = (cls, text) => h("span", { class: "g-chip " + cls, text });
  const back = () => h("button", { type: "button", text: "← Back to the summary", onclick: () => select({}) });
  function reviewBlock(id, kind) {
    const m = markOf(id);
    const note = h("textarea", { rows: 2, placeholder: "A note to yourself (kept in this browser)", "aria-label": "Note", style: "width:100%;font:inherit;margin-top:6px" });
    note.value = m.note || "";
    note.addEventListener("change", () => setMark(id, { note: note.value.trim() }));
    return [h("h3", { text: "Your review" }),
      h("div", { class: "marks" }, MARKS[kind].map(([k, label]) => h("button", { type: "button", "aria-pressed": String(m.mark === k), text: label, onclick: () => setMark(id, { mark: m.mark === k ? null : k }) }))),
      note, m.at ? h("p", { class: "small muted", text: T("Last changed {date}", { date: m.at }) }) : null];
  }
  const impliedDir = (v) => ((v.d1 === "harmful") === (v.d2 === "harmful") ? "harmful" : "protective");

  function pairDossier(pair) {
    const e = exp.get(pair.e), o = out.get(pair.o), k = key(pair.e, pair.o);
    const c = cellAt.get(k), p = gapAt.get(k), a = iarcFor(pair.e), en = { e: tr(e.name), o: tr(o.name) };
    const kids = [back(), h("h2", { style: "margin-top:12px", text: `${en.e} → ${en.o}` })];
    if (c) kids.push(h("p", {}, chip("real", "Held in the map")), h("p", { text: T("Graded {grade}, {dir}.", { grade: low(c.grade), dir: low(c.dir) }) }));
    else if (p) {
      kids.push(h("p", {}, chip("gap", "No entry in the map"), " ", chip("", TYPE[p.type])),
        h("p", { class: "small muted", text: T("Number {n} of {all} by the current ranking rule.", { n: fmt(p.rank), all: fmt(gaps.length) }) }));
      if (p.ghost) {
        const g = p.ghost;
        kids.push(h("h3", { text: T("Neighbours (support {pct})", { pct: pct(g.score) }) }),
          h("p", { class: "small", text: T("{e} is already linked to {n} of {all} other conditions of the same body system ({system}): {list}.", { ...en, n: g.sibOut.length, all: g.nSibOut, system: lowSystem(o.sys), list: listOf(g.sibOut) }) }),
          h("p", { class: "small", text: T("{n} of {all} other risk factors in the same category ({cat}) are already linked to {o}: {list}.", { ...en, n: g.sibExp.length, all: g.nSibExp, cat: low(e.cat), list: listOf(g.sibExp) }) }));
      }
      if (p.bridge) {
        kids.push(h("h3", { text: T("Chains ({n})", { n: p.bridge.n }) }),
          h("ul", { class: "plain" }, p.bridge.via.map((v) => h("li", { class: "small" },
            `${en.e} → `, h("b", { text: v.via }), T(" ({g1}, {d1}), then → {o} ({g2}, {d2}). Implied: {dir}.", { ...en, g1: low(v.g1), d1: low(v.d1), g2: low(v.g2), d2: low(v.d2), dir: low(impliedDir(v)) })))),
          h("p", { class: "small muted", text: "Implied, not observed. A chain is not a cause: the middle step may not carry the effect." }));
      }
      kids.push(h("p", { class: "small muted", text: "Possible readings: nobody has looked, a null result exists but was not picked up, or the link is real and unreported." }),
        reviewBlock(p.id, "pair"));
    } else kids.push(h("p", {}, chip("", "No entry in the map")), h("p", { class: "small", text: "Both are in the chronic-disease map. Nothing links them and nothing nearby predicts a link." }));
    if (a) kids.push(h("h3", { text: "Same name in the IARC table" }),
      h("button", { type: "button", class: "rowbtn", text: T("{agent}: Group {group}, last evaluated {year}", { agent: tr(a.name), group: a.group, year: a.year }), onclick: () => select({ agent: a.name, view: "waiting" }) }));
    kids.push(h("p", { class: "open" },
      h("button", { type: "button", text: "Show in the map", onclick: () => select({ pair, view: "map" }) }), " ",
      bridgeAt.has(k) ? h("button", { type: "button", text: "Show the chains", onclick: () => select({ pair, view: "chains" }) }) : null));
    return kids;
  }

  function agentDossier(name) {
    const a = agentByName.get(name), sites = sitesOfAgent.get(name) || [], twin = expByNorm.get(norm(name));
    const isWaiting = a.group === "3" || a.group === "2B";
    return [back(), h("h2", { style: "margin-top:12px", text: a.name }),
      h("p", {}, chip(isWaiting ? "gap" : "real", T("IARC Group {group}", { group: a.group })), " ", h("span", { class: "muted", text: GROUP_WORDS[a.group] })),
      h("p", {}, h("span", { class: "big num", text: String(NOW - a.year) }), h("span", { class: "muted", text: T(" years since the last evaluation ({year})", { year: a.year }) })),
      a.group === "3" ? h("p", { class: "small muted", text: "Group 3 means the evidence did not allow a verdict. It does not mean the agent is safe." }) : null,
      h("h3", { text: "Cancer sites on record" }),
      sites.length ? sites.map((x) => h("button", { type: "button", class: "rowbtn", onclick: () => select({ site: x.site, view: "waiting" }) }, x.site, h("span", { class: "muted", style: "float:right", text: low(x.ev) })))
        : h("p", { class: "small muted", text: "None. No cancer site is linked to this agent." }),
      twin ? [h("h3", { text: "Same name in the chronic-disease map" }), h("p", { class: "small", text: T("{e}: {n} links held.", { e: tr(twin.name), n: expDeg.get(twin.id) || 0 }) })] : null,
      isWaiting ? reviewBlock(a.id, "agent") : null];
  }

  function siteDossier(name) {
    const list = agentsOfSite.get(name) || [], suf = list.filter((x) => x.ev === "Sufficient"), lim = list.filter((x) => x.ev !== "Sufficient");
    const rows = (xs) => xs.map((x) => h("button", { type: "button", class: "rowbtn", text: x.agent, onclick: () => select({ agent: x.agent, view: "waiting" }) }));
    return [back(), h("h2", { style: "margin-top:12px", text: name }),
      suf.length ? null : h("p", {}, chip("gap", "No established cause on record")),
      h("h3", { text: T("Sufficient evidence in humans ({n})", { n: suf.length }) }), suf.length ? rows(suf) : h("p", { class: "small muted", text: "No agent." }),
      h("h3", { text: T("Limited evidence in humans ({n})", { n: lim.length }) }), lim.length ? rows(lim) : h("p", { class: "small muted", text: "No agent." })];
  }

  function summary() {
    const n = (t) => gaps.filter((p) => p.type === t).length;
    const marked = Object.keys(review).length, look = Object.values(review).filter((r) => r.mark === "look").length;
    return [h("h2", { text: "What the map does not hold" }),
      h("div", { class: "stats" },
        h("div", {}, h("b", { class: "big", text: fmt(gaps.length) }), h("span", { text: "pairs with no entry and a reason to look" })),
        h("div", {}, h("b", { class: "big", text: fmt(n("both")) }), h("span", { text: "of them with two independent reasons" })),
        h("div", {}, h("b", { class: "big", text: fmt(waiting.length) }), h("span", { text: "IARC agents left without a firm verdict" }))),
      h("h3", { text: "Look here first" }),
      gaps.slice(0, 8).map((p) => h("button", { type: "button", class: "rowbtn", onclick: () => select({ pair: { e: p.e, o: p.o } }) },
        `${tr(p.eName)} → ${tr(p.oName)}`, h("span", { class: "muted small", style: "display:block", text: TYPE[p.type] }))),
      h("p", { class: "small muted", text: "Order: neighbour support, plus the weight of the chains. A first, simple rule, not a judgement of importance." }),
      h("h3", { text: "Your review" }),
      h("p", { class: "small", text: marked ? T("{n} items marked, {look} of them worth a closer look.", { n: fmt(marked), look: fmt(look) }) : "Nothing marked yet. Open a gap and say what you make of it." }),
      h("p", {}, h("button", { type: "button", text: "Download the gap list (CSV)", onclick: () => download("knowledge-gaps.csv", gapsCsv()) }), " ",
        h("button", { type: "button", text: "Download my marks (JSON)", onclick: () => download("gap-review.json", JSON.stringify(review, null, 1), "application/json") }))];
  }

  function renderDossier(el) {
    el.replaceChildren();
    fill(el, null, state.pair ? pairDossier(state.pair) : state.agent ? agentDossier(state.agent) : state.site ? siteDossier(state.site) : summary());
  }

  readHash();
  return { C, K, NOW, key, exp, out, cellAt, gapAt, bridgeAt, gaps, TYPE, agents, waiting, agentsOfSite, GROUP_WORDS,
    MARK_LABEL, markOf, setMark, state, on, emit, select, setView, STATUS, lookup, ask, asked: () => asked, forget, gapsCsv, download, renderDossier, views: {} };
})();
