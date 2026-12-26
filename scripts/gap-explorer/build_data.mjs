#!/usr/bin/env node
/* Knowledge Gap Explorer: write knowledge-gap-explorer/data.js, words.js and zh.js.

   node scripts/gap-explorer/build_data.mjs --from <data.js of the evidence project>

   data.js  only what the two pages show: the links and gaps of the chronic map, the IARC agents and cancer
            sites, the new exposures with their counts. Anything else in the source file is left out.
   words.js everyday English words for the same entries ("vaping", "pfas"), from assets/search/en.json.
   zh.js    the Chinese page's texts: names and other search words from assets/search (so the explorer calls
            a disease what the rest of the site calls it), and the sentences from scripts/gap-explorer/zh.json; a few more words from zh_words.json.

   Without --from only words.js and zh.js are written. Run it locally and commit the output; the Rebuild Action does not run it. */
import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";
import { fileURLToPath } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url)), SITE = path.resolve(HERE, "../.."), OUT = path.join(SITE, "knowledge-gap-explorer");
const load = (file) => { const w = {}; vm.runInNewContext(fs.readFileSync(file, "utf8"), { window: w }); return w; };
const pick = (o, keys) => Object.fromEntries(keys.filter((k) => o[k] != null && o[k] !== "").map((k) => [k, o[k]]));
const write = (name, what, value) => {
  const file = path.join(OUT, name);
  fs.writeFileSync(file, `// Written by scripts/gap-explorer/build_data.mjs. Do not edit by hand.\n${what} = ${JSON.stringify(value)};\n`);
  console.log(name, Math.round(fs.statSync(file).size / 1024) + " KB");
};

const at = process.argv.indexOf("--from");
if (at > 0) {
  const G = load(path.resolve(process.argv[at + 1])).GAP;
  const about = (a) => a && pick(a, ["title", "description", "firstSentence", "url"]);
  const signals = (x) => ({ ...pick(x, ["total", "cohort", "byYear", "wiki", "wikiTitle", "parsedAs"]), about: about(x.about) });
  const check = (part) => { const c = G.meta.checks.parts[part]; return { claims: c.total - (c.not_checkable || 0), ok: (c.confirmed || 0) + (c.confirmed_by_script || 0) }; };
  write("data.js", "window.GAP", {
    meta: {
      snapshot: G.meta.snapshot,
      counts: pick(G.meta.counts, ["agents", "chronicExposures", "chronicOutcomes", "cancerSites", "group3", "group3Before2000"]),
      signals: pick(G.meta.signals, ["fetched", "cohortFilter", "wikiWindow"]),
      checks: { outcomes: check("outcomes"), status: check("status"), reference: check("reference") },
    },
    chronic: {
      exposures: G.chronic.exposures.map((e) => pick(e, ["id", "name", "cat"])),
      outcomes: G.chronic.outcomes.map((o) => pick(o, ["id", "name", "sys"])),
      cells: G.chronic.cells.map((c) => pick(c, ["e", "o", "grade", "dir"])),
      ghosts: G.chronic.ghosts.filter((g) => g.both).map((g) => pick(g, ["e", "o", "score", "row", "col", "sibOut", "sibExp", "nSibOut", "nSibExp"])),
      bridges: G.chronic.bridges.map((b) => ({ ...pick(b, ["a", "c", "n", "w", "fromTwin"]), via: b.via.map((v) => pick(v, ["via", "g1", "d1", "g2", "d2"])) })),
    },
    cancer: { agents: G.cancer.agents, links: G.cancer.links, sites: G.cancer.sites.map((x) => pick(x, ["name", "sufficient", "limited"])) },
    curated: {
      megatrends: G.curated.megatrends,
      emerging: G.curated.emerging.map((g) => ({ ...pick(g, ["id", "name", "mega", "exposed", "status", "unconfirmed", "outcomes", "ref", "doi", "evaluation", "iarc", "chronic", "chronicLinks"]), signals: signals(g.signals) })),
      trends: G.curated.trends,
    },
    streetlight: { exposures: G.streetlight.exposures.map((g) => ({ ...pick(g, ["id", "name", "mega"]), signals: signals(g.signals) })) },
  });
}

const data = load(path.join(OUT, "data.js")).GAP;
const index = (lang) => JSON.parse(fs.readFileSync(path.join(SITE, "assets/search", lang + ".json"), "utf8")).items;
const HAN = /[\u3400-\u9fff]/, zhItem = new Map(index("zh").filter((x) => x[1]).map((x) => [x[0] + x[1], x]));
const text = {}, systems = {}, words = {}, clash = [];
const put = (en, zh) => { if (!HAN.test(zh)) return; if (text[en] && text[en] !== zh) clash.push(`${en}: ${text[en]} / ${zh}`); else text[en] = zh; };
const used = new Set([...data.chronic.exposures, ...data.chronic.outcomes, ...data.cancer.sites].map((x) => x.name).concat(data.cancer.agents.map((a) => a[0])));
const addWords = (en, list) => { const w = list.filter((x) => HAN.test(x) && !/^[=~]/.test(x)); if (w.length) words[en] = [...new Set([...(words[en] || []), ...w])]; };
for (const e of index("en")) {
  const z = e[1] && zhItem.get(e[0] + e[1]);
  if (!z || !used.has(e[2])) continue;
  put(e[2], z[2]); addWords(e[2], z[3]);
  if (e[0] === "r") put(e[4], z[4]);
  if (e[0] === "d") systems[e[4]] = z[4];
}
for (const v of index("zh")) if (v[0] === "v" && used.has(v[2])) addWords(v[2], v[3]);     // agents that keep their English name
const more = JSON.parse(fs.readFileSync(path.join(HERE, "zh_words.json"), "utf8"));            // everyday words the search index lacks
for (const [en, list] of Object.entries(more)) if (used.has(en)) addWords(en, list); else console.log("not an entry:", en);
const everyday = {};
for (const e of index("en")) if (used.has(e[2]) && Array.isArray(e[3])) {
  const w = e[3].filter((x) => !/^[=~]/.test(x));
  if (w.length) everyday[e[2]] = [...new Set([...(everyday[e[2]] || []), ...w])];
}
write("words.js", "window.GAP_WORDS", everyday);
const sentences = path.join(HERE, "zh.json");
if (fs.existsSync(sentences)) for (const [en, zh] of Object.entries(JSON.parse(fs.readFileSync(sentences, "utf8")))) if (!text[en]) text[en] = zh;
write("zh.js", "window.GAP_ZH", { text, systems, words });
console.log(Object.keys(text).length, "texts,", Object.keys(words).length, "names with other Chinese words;", "two Chinese names for one English name:", clash.length ? clash : "none");
