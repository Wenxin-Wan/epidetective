// Knowledge Gap Explorer: the page around the views.
const VIEWS = [["map", "Map"], ["chains", "Chains"], ["waiting", "Waiting room"], ["list", "Gap list"], ["asked", "My questions"]];
const viewHost = h("div", { class: "card" }), dossier = h("div", { class: "card sticky" }), result = h("div", { "aria-live": "polite" });
const tabBtns = Object.fromEntries(VIEWS.map(([k, label]) => [k, h("button", { type: "button", text: label, onclick: () => X.setView(k) })]));
const expIn = h("input", { type: "text", placeholder: "An exposure or product, in your own words", "aria-label": "Exposure or product" });
const outIn = h("input", { type: "text", placeholder: "A disease (optional)", "aria-label": "Disease" });

function run(a, b, remember = true) {
  expIn.value = a; outIn.value = b;
  const res = X.ask(a, b, { remember });
  result.replaceChildren();
  if (!res) return;
  fill(result, null, [h("div", { class: "verdict " + res.status },
    h("p", {}, h("span", { class: "g-chip " + X.STATUS[res.status].cls, text: X.STATUS[res.status].label })),
    res.lines.map((l) => h("p", { text: l })),
    res.alt.length ? h("p", { class: "small muted" }, "Other matches: ", res.alt.map((n) => h("button", { type: "button", class: "linkish", text: n, onclick: () => run(tr(n), b, false) }))) : null,
    h("p", { class: "small muted", text: res.status === "blind" ? "Try another word for it. If none works, it is a gap in the maps, which says nothing about whether the exposure is safe."
      : res.target ? "The detail is open in the panel beside the map." : "" }))]);
}

let mounted = null, lastSel = "";
function render() {
  if (!X.views[X.state.view]) X.state.view = "map";
  if (mounted !== X.state.view) { viewHost.replaceChildren(); X.views[X.state.view].mount(viewHost); mounted = X.state.view; }
  X.views[X.state.view].draw();
  for (const [k, btn] of Object.entries(tabBtns)) btn.setAttribute("aria-pressed", String(X.state.view === k));
  X.renderDossier(dossier);
  const sel = JSON.stringify([X.state.pair, X.state.agent, X.state.site]);
  if (sel !== lastSel && lastSel && (X.state.pair || X.state.agent || X.state.site) && matchMedia("(max-width: 880px)").matches) dossier.scrollIntoView({ behavior: "smooth", block: "nearest" });
  lastSel = sel;
}
X.on(render);

const c = GAP.meta.counts;
const EXAMPLES = ZH ? [["吸烟", "湿疹"], ["交通噪声", "痴呆"], ["夜班", "前列腺癌"], ["咖啡因", ""], ["纹身", "淋巴瘤"]]
  : [["smoking", "eczema"], ["road traffic noise", "dementia"], ["night shift work", "prostate"], ["caffeine", ""], ["tattoos", "lymphoma"]];
document.title = tr("Knowledge Gap Explorer") + (ZH ? "｜" : " — ") + "EpiDetective";
fill(document.querySelector("main"), null, [
  h("h1", { text: "Knowledge Gap Explorer" }),
  h("p", { class: "lede", text: "What the evidence maps do not hold, and why each gap might be worth a look. Ask a question, or start from the map." }),
  h("div", { class: "card" },
    h("form", { class: "ask", onsubmit: (ev) => { ev.preventDefault(); run(expIn.value, outIn.value); } }, expIn, outIn, h("button", { type: "submit", text: "Look it up" })),
    h("p", { class: "small muted", style: "margin:8px 0 0" }, "Try: ", EXAMPLES.map(([a, b]) => h("button", { type: "button", class: "linkish", text: b ? `${a} + ${b}` : a, onclick: () => run(a, b, false) }))),
    result),
  h("div", { class: "tabs" }, Object.values(tabBtns), h("a", { class: "tab-link", href: "streetlight.html" + location.search, text: "Streetlight: new exposures →" })),
  h("div", { class: "layout" }, viewHost, dossier),
  h("div", { class: "honesty" },
    h("p", {}, h("b", { text: "What is real on this page" })),
    honest("real", "Computed", T("The map, the chains, the gap list and the waiting room are computed by script from the tables behind this site's two evidence explorers, as they stood on {date}: {e} risk factors by {o} conditions, {a} IARC agents and {s} cancer sites. A gap is a prompt to look. It is not a finding, and a study showing no association may already exist.",
      { date: GAP.meta.snapshot, e: fmt(c.chronicExposures), o: fmt(c.chronicOutcomes), a: fmt(c.agents), s: fmt(c.cancerSites) })),
    honest("sourced", "Sourced", "The six unexplained trends in the waiting room come from research notes and link to their papers. They have not been checked a second time."),
    honest("placeholder", "Not settled", "The order of the gaps follows a first, simple rule: how strongly the neighbours point to a gap, plus the weight of the chains. It will change."),
    h("p", { text: "Your marks, notes and questions stay in this browser. Nothing is sent anywhere." })),
]);
render();
