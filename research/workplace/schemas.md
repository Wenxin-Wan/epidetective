# Output formats

All JSON files are UTF-8, pretty-printed (indent 1), with a top-level `"_about"` string
(who made it, when, from what) and a `"items"` array unless stated otherwise. Agent ids are
the explorer ids in `data/workplace/explorer_agents.json` (`agents[].id`), copied exactly.

## Source object (used everywhere)
```json
{"citation": "IARC Monographs Vol. 118 (2018), Welding, Molybdenum Trioxide, and Indium Tin Oxide",
 "url": "https://publications.iarc.who.int/569",
 "locator": "Section 1.4, Table 1.12",
 "quote": "a short quote (max ~25 words) or null",
 "verified": true}
```

## D1 `d1-agents/agents_at_work.json`
```json
{"agent": "explorer id, or a proposed English name if not in the explorer",
 "in_explorer": true,
 "iarc_group": "1|2A|2B",
 "iarc_vol_year": "Vol. 118, 2018",
 "work_relevance": "occupational_circumstance|mainly_occupational|occupational_and_general",
 "where_at_work": ["short phrases: industries, jobs, tasks"],
 "loomis_2018": "Table 1|Table 2|Table 3|not listed|after 2017",
 "sources": [SOURCE],
 "notes": "string"}
```

## D2 `d2-jobs/jobs.json`
```json
{"id": "hairdresser", "name": {"en": "Hairdresser or barber", "zh": "理发师、美发师"},
 "synonyms": {"en": ["hair stylist", "colourist"], "zh": ["发型师", "染发师"]},
 "sector": "personal services",
 "isco08": [{"code": "5141", "title": "Hairdressers"}],
 "esco": [{"uri": "http://data.europa.eu/esco/occupation/...", "label": "hairdresser"}],
 "soc2018": [{"code": "39-5012", "title": "Hairdressers, Hairstylists, and Cosmetologists"}],
 "cn_occ": [{"code": "4-10-03-01", "title": "美发师", "source": "职业分类大典 2022", "verified": false}],
 "selection_reasons": ["iarc_occupation", "many_exposed", "eu_us_cn_relevance", "recognition_list"],
 "iarc_occupation": {"evaluated": true, "agent": "explorer id", "group": "2A"},
 "sources": [SOURCE], "notes": ""}
```

## D3 `d3-links/<job-id>.json` (one file per job, `items` = links)
```json
{"job": "welder", "agent": "Welding fumes",
 "type": "iarc_occupation|exposure_sources|task_specific",
 "tier": "T1|T2|T3",
 "prevalence": {"band": "most|some|few|not_quantified", "basis": "e.g. EU-OSHA WES 2022-23: 61% of welders reported…", "source": SOURCE},
 "period": "current|mainly_past|past_and_current|unknown",
 "tasks": [{"en": "welding stainless steel", "zh": "焊接不锈钢"}],
 "products": [{"en": "stainless-steel rods and wire", "zh": "不锈钢焊条、焊丝"}],
 "how": {"en": "one plain sentence on how the exposure happens", "zh": "…"},
 "confidence": "high|medium|low",
 "sources": [SOURCE], "notes": ""}
```
Tiers (panel round 1, decision 15): T1 = IARC evaluated the occupation or industry itself;
T2 = IARC Monograph exposure data, or an authoritative exposure assessment (CAREX, CAREX
Canada, published JEMs, national exposure surveys such as EU-OSHA WES or AWES); T3 =
measurement studies in the peer-reviewed literature. Expert judgement alone is not enough
for version 1: leave the link out and list it in `notes` of the summary instead.
`prevalence.band`: "most" (>50% of workers in the job), "some" (10–50%), "few" (<10%),
only when a source gives a figure; otherwise "not_quantified".

## D4 `d4-controls/<job-id>.json` (one file per job; `top3` + `items` keyed by agent or task)
`top3`: the three measures that matter most in this job, employer duties first, each
`{"en": "…", "zh": "…", "level": "eliminate_substitute|engineering|administrative|ppe", "source": SOURCE}`.
`rights` (optional): `{"eu": {"en","zh"}, "us": {...}, "cn": {...}}`: the employer's legal
duty in one plain sentence per jurisdiction with the legal reference (quote the law; no advice).
```json
{"for": {"agent": "Crystalline silica", "task": null},
 "hierarchy": {
   "eliminate_substitute": [{"en": "…", "zh": "…"}],
   "engineering": [{"en": "…", "zh": "…"}],
   "administrative": [{"en": "…", "zh": "…"}],
   "ppe": [{"en": "…", "zh": "…"}]},
 "substitution_examples": [{"en": "…", "zh": "…", "source": SOURCE}],
 "link_outs": [{"org": "EU-OSHA", "title": "…", "url": "…", "lang": "en", "jurisdiction": "eu|us|cn|intl"}],
 "sources": [SOURCE]}
```

## D5 `d5-limits/limits_<eu|us|cn>.json` (`items`)
```json
{"agent": "explorer id or null", "substance_in_source": "name as written in the legal text",
 "cas": "14808-60-7",
 "values": [{"kind": "8h TWA|STEL|ceiling|PC-TWA|PC-STEL|MAC|REL-TWA|PEL-TWA", "value": 0.1, "unit": "mg/m3", "fraction": "respirable", "note": ""}],
 "notations": ["skin", "carcinogen G1", "NIOSH Ca"],
 "legal_source": {"title": "Directive 2004/37/EC, Annex III (as amended by 2017/2398)", "row": "…", "url": "…"},
 "applies_from": "YYYY-MM-DD or null", "transitional": "string or null",
 "last_checked": "YYYY-MM-DD", "verified": true}
```

## D6 `d6-recognition/recognition_<eu|us|cn>.json` (one object, not `items`)
```json
{"jurisdiction": "eu|us|cn",
 "summary": {"en": "…", "zh": "…"},
 "listed_cancers": [{"agent": "explorer id or null", "cancer": "…", "list_item": "…", "source": SOURCE}],
 "programmes": [{"name": {"en": "…", "zh": "…"}, "who": {"en": "…", "zh": "…"}, "covers": "…", "url": "…", "last_checked": "YYYY-MM-DD"}],
 "pathway": [{"step": {"en": "…", "zh": "…"}, "official_link": "…"}],
 "time_limits": [{"en": "…", "zh": "…", "source": SOURCE}],
 "where_to_get_help": [{"name": "…", "url": "…"}],
 "sources": [SOURCE], "last_checked": "YYYY-MM-DD"}
```

## D7 `d7-burden/burden.json` (`items`)
```json
{"scope": "EU|US|China|World", "measure": "deaths per year|cases|attributable fraction",
 "value": "…", "year": "…", "what_it_covers": "…", "source": SOURCE}
```

## Panel review `panel/roundN/<role>.md`
Markdown, max ~600 words, headings in this order:
1. Who I am (one line, in character)
2. What I would come here for
3. First reaction: can I find what I need?
4. What is missing
5. What could mislead, alarm, falsely reassure or cause harm (each tagged high / medium / low)
6. Wording I would change (quote → suggestion)
7. My top 3 changes
