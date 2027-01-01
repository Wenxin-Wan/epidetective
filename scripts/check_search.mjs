#!/usr/bin/env node
/* The site search: what people type and the card it must open, run through assets/search.js and the committed index.
   node scripts/check_search.mjs     exits 1 when an answer differs.
   Run it after a change to assets/search.js or to the words in scripts/build_search_index.py.
   A case is "words": "type:id" (the card), "list" (matches, no card: the words are too broad for one) or "none"
   (nothing found). A trailing "~" says the page must also say that it answers other words than the ones typed.
   Ids are those of the index; an entry of type v is named by its name, a job by its page. */
import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";
import { fileURLToPath } from "node:url";

const SITE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const CASES = {
  en: {
    // names, other names, spellings
    "lung cancer": "c:lung-cancer", "leukemia": "c:leukaemia", "leukaemia": "c:leukaemia", "asbestos": "e:asbestos",
    "pm2.5": "e:outdoor-air-pollution-particulate-matter", "pm25": "e:outdoor-air-pollution-particulate-matter",
    "x-ray": "e:x-rays-and-gamma-rays", "x ray": "e:x-rays-and-gamma-rays", "hepatitis-b": "e:hepatitis-b-virus", "h pylori": "e:helicobacter-pylori",
    "alzheimer's": "d:alzheimers", "alzheimers": "d:alzheimers", "alzheimer": "d:alzheimers", "tumour": "list", "pcb": "e:pcbs",
    "the pill": "e:the-combined-pill", "cisplatin": "v:Cisplatin", "hearing loss": "d:hearing_loss",
    // a name that starts with the word goes before another entry's alias
    "diesel": "e:diesel-engine-exhaust", "nurse": "j:night-shift-nurse", "coffee": "r:coffee", "statins": "r:statins",
    // the agent IARC evaluated goes before the chronic risk factor that measures the same exposure
    "lead": "e:inorganic-lead", "alcohol": "e:alcoholic-drinks", "air pollution": "e:outdoor-air-pollution", "salt": "r:high_sodium",
    "blood pressure": "d:hypertension", "firefighter": "j:firefighter", "truck driver": "j:driver", "bricklayer": "j:construction-labourer",
    // questions
    "does coffee cause cancer?": "r:coffee~", "is aspartame safe?": "e:aspartame~", "can alcohol cause breast cancer": "e:alcoholic-drinks~",
    "breast cancer risk factors": "c:breast-cancer~", "what causes lung cancer": "c:lung-cancer~",
    // the other word of a phrase decides: a vaccine against HPV is no flu vaccine, a kidney stone is no kidney cancer
    "hpv vaccine": "e:hpv-type-16~", "flu vaccine": "r:flu_vaccination", "kidney stones": "list~", "breast lump": "list~", "my son has leukaemia": "c:leukaemia~",
    // typing errors
    "asbestoes": "e:asbestos~", "smokng": "e:tobacco-smoking~", "diabetis": "d:t2d~", "luekemia": "c:leukaemia~",
    // too broad, or only a part of another name: no card
    "cancer": "list", "vegetables": "list", "fluoride": "list", "soy": "list", "games": "list", "cardiovascular": "list", "tea": "list",
    // words the tools do not hold: never the card of a leftover word
    "beta carotene": "none", "office worker": "none", "police officer": "none", "celiac disease": "none", "swimming pool": "none",
    "tap water": "none", "glass wool": "none", "scientist": "none", "waiter": "none", "microplastics": "none", "actor": "none",
  },
  zh: {
    "肺癌": "c:lung-cancer", "乙肝": "e:hepatitis-b-virus", "ＨＰＶ": "e:hpv-type-16", "农民": "j:farmer-pesticide", "农药": "r:pesticides", "铅": "e:inorganic-lead",
    "糖": "r:added_sugar", "盐": "r:high_sodium", "司机": "j:driver", "黄曲霉素": "e:aflatoxins", "发霉花生": "e:aflatoxins",
    "吸烟会得肺癌吗": "e:tobacco-smoking~", "甲醛会导致白血病吗": "e:formaldehyde~", "喝咖啡致癌吗": "r:coffee~", "厨房油烟": "e:high-temperature-frying-fumes~",
    "老师": "list", "油": "list", "水": "list", "癌症": "list", "喝茶": "list~", "程序员": "none",
  },
  fr: {
    "cancer du sein": "c:breast-cancer", "tabac": "e:tobacco-smoking", "l’amiante": "e:asbestos", "sucre": "r:added_sugar", "sel": "r:high_sodium",
    "infirmière": "j:night-shift-nurse", "coiffeuse": "j:hairdresser", "maçon": "j:construction-labourer", "chauffeur routier": "j:driver",
    "oesophage": "c:oesophageal-cancer", "œsophage": "c:oesophageal-cancer", "est-ce que le café donne le cancer": "r:coffee~", "thé": "list", "cancer": "list",
    "crème solaire": "none", "enseignant": "none",
  },
  es: {
    "cancer de pulmon": "c:lung-cancer", "tabaco": "e:tobacco-smoking", "azúcar": "r:added_sugar", "sal": "r:high_sodium", "enfermera": "j:night-shift-nurse",
    "peluquera": "j:hairdresser", "camionero": "j:driver", "albañil": "j:construction-labourer", "cocinera": "j:cook-chef",
    "¿el café causa cáncer?": "r:coffee~", "té": "list", "cáncer": "list", "profesor": "none",
  },
  ru: {
    "рак легких": "c:lung-cancer", "рак лёгкого": "c:lung-cancer", "свинец": "e:inorganic-lead", "соль": "r:high_sodium", "сахар": "r:added_sugar",
    "загрязнение воздуха": "e:outdoor-air-pollution", "ночная смена": "e:night-shift-work", "шахтер": "j:underground-miner",
    "вызывает ли кофе рак": "r:coffee~", "чай": "list", "рак": "list", "учитель": "none",
  },
};

const w = {};
vm.runInNewContext(fs.readFileSync(path.join(SITE, "assets/search.js"), "utf8"), {
  window: w,
  document: { querySelectorAll: () => [] },
  fetch: async (u) => ({ ok: true, json: async () => JSON.parse(fs.readFileSync(path.join(SITE, u), "utf8")) }),
});
const key = (it) => it[0] + ":" + (it[0] === "v" ? it[2] : it[1].replace(/^.*\/work\/|\.html$/g, ""));
const wrong = [];
let n = 0;
for (const [lang, cases] of Object.entries(CASES)) {
  const { idx } = await w.EpiSearch.getIndex("/assets/search/" + lang + ".json");
  const ask = (q) => w.EpiSearch.search(idx, q);
  const known = new Set(idx.map((o) => key(o.it)));
  for (const [q, want] of Object.entries(cases)) {
    n++;
    const id = want.replace(/~$/, "");
    if (id.includes(":") && !known.has(id)) wrong.push(`${lang}  ${q}: the case names ${id}, which is not in the index`);
    const r = ask(q), got = (r.best ? key(r.best.o.it) : r.length ? "list" : "none") + (r.via ? "~" : "");
    if (got !== want) wrong.push(`${lang}  ${q}: ${got}, expected ${want}`);
    if (r.best && r[0].r[0] !== r.best) wrong.push(`${lang}  ${q}: the first row of the list is not the card`);
  }
  /* every entry answers to its own name; two entries of one name share it, and the disease goes before the risk factor */
  for (const o of idx) {
    if (o.t === "s") continue;
    n++;
    const b = ask(o.it[2]).best;
    if (!b || (b.o !== o && !b.o.N.some((x) => o.N.some((y) => y[1] === x[1])))) wrong.push(`${lang}  ${o.it[2]}: its own name opens ${b ? key(b.o.it) : "no card"}`);
  }
}
if (wrong.length) { console.log(wrong.join("\n")); console.log(`${wrong.length} of ${n} answers differ`); process.exit(1); }
console.log(`ok, ${n} searches`);
