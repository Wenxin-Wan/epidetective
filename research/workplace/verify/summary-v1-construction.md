# V1 summary: construction batch

Verifier V1-construction, 2 Dec 2026. Jobs: painter, roofer, asbestos-demolition, stone-worker, construction-labourer, electrician, plumber-pipefitter, carpenter-joiner, road-paver (54 links, plus 1 `iarc_notes` entry). Files: `verify/v1-<job>.json`. D3 files not edited; nothing committed.

## Method
Every cited source was downloaded and read: IARC PDFs (Vol. 100C, 100D, 100F, 103, 105, 107, 117, 118, Suppl. 7), the EU-OSHA WES 2022-23 PDF (tables 1, 9, 11, 12, 46, 50 and the sector text), 12 CAREX Canada pages, Fazio 2025 (via Europe PMC full-text XML, because PMC served a captcha). All 110 quote fields were machine-matched against the source text: 107 match exactly, 3 differ only by PDF line-break hyphenation (checked by eye). Table-row evidence (WES, IARC Tables 1.2/1.3) was checked against the table text. No quote was fabricated or misattributed.

## Verdict counts (54 links)
- supported: 30
- partly_supported: 24
- not_supported: 0
- source_unreachable: 0 as a whole-link verdict (but see AWES below)

## Unreachable: AWES industry figures
The Carey 2014 paper (doi.org, oem.bmj.com, ncbi, crossref, Safe Work Australia hosts) could not be opened from this session; only the abstract came through Europe PMC and it has no industry table. D3 flagged these as `verified: false` itself. The values used (solar 86, diesel 37, wood dust 36, lead 24, Cr(VI) 18, formaldehyde 15, benzene 14, asbestos 4, silica 38, TCE 4) all match `exposure-atlas/data/sectors.json`, but that file cites the Safe Work Australia AWES industry reports as origin, not the paper; a web search confirms a construction-industry report exists but its figures could not be read. Where the band depends only on AWES the link is `partly_supported` with `prevalence: "no"` meaning unverified, not contradicted. Proposed: a human opens the Safe Work Australia construction report, cites it instead of the paper, or sets band to not_quantified. Links affected (14):
- asbestos-demolition: Engine exhaust, diesel
- carpenter-joiner: Formaldehyde
- carpenter-joiner: Solar radiation
- construction-labourer: Solar radiation
- construction-labourer: Engine exhaust, diesel
- painter: Asbestos (all forms)
- painter: Benzene
- painter: Formaldehyde
- painter: Solar radiation
- road-paver: Engine exhaust, diesel
- road-paver: Solar radiation
- roofer: Asbestos (all forms)
- roofer: Solar radiation
- roofer: Engine exhaust, diesel

WES figures were all confirmed in the PDF (57.5, 21.4, 19.1, 6.7, 11.5% and the 8.4/4.7/3.8/1.7/3.2% comparators). Caveat: the WES sentence does not say which construction sub-sector the 21.4% (Cr(VI)) and 11.5% (wood dust) refer to ("even more important in the construction of buildings and in specialised construction"); D3's reading is plausible but not certain. Table 50 gives only overall shares, so every per-agent sector figure comes from that one sentence.

## Links recommended for dropping or changing
Drop unless a job-specific source is found:
- electrician: Lead compounds, inorganic (only a generic WES row on lead solder across all jobs; nothing names electricians; 'contaminates hands' unsourced).
Change (reword, rescope or lower confidence):
- painter: Trichloroethylene (CAREX names industrial painters/coaters, not decorators; rescope or drop); Formaldehyde (CAREX sentence is about furniture-factory painters); Solar radiation (no source names painters).
- roofer: Asbestos (the 'removing old asbestos sheets' mechanism is unsourced; IARC only lists asbestos among roofers' exposures); Silica (tile-cutting not in sources); Solar radiation (generic).
- asbestos-demolition: Lead (narrow to paint stripping; drop 'pipework' and 'burning off', and the zh omits burning off); Chromium(VI) (only a NIOSH survey of paint removal by blasting, no demolition link).
- electrician: Silica (task inference only, keep low confidence); PCBs (IARC names transformer repair, not electricians).
- construction-labourer: Wood dust and Lead (inference from sector/task, no labourer source); Solar radiation ('reflective concrete' unsourced).
- carpenter-joiner: Pentachlorophenol (one 1986 furniture-joiner biomonitoring row; reword to furniture joiners; zh omits the English clause 'IARC lists it among exposures of wood workers'); Formaldehyde (resin-bonded boards unsourced; floor varnish is sourced); Solar radiation (Spee row is wood dust, not UV).
- road-paver: Lead (period 'mainly_past' contradicts a 2022-23 WES finding; propose past_and_current); Solar radiation (generic).
- painter asbestos: locator names Williams 2007b but the quote is from 2007a (Section 1.5). painter Cr(VI): swap the aircraft zinc-chromate quote for the 'red lead and chromate-containing pigments' sentence.
- stone-worker: the CAREX Europe '87% construction' quote is irrelevant to stone cutting (link itself is supported).

## Other observations
- Bands are consistent with the schema thresholds (most >50, some 10-50, few <10) for every figure used.
- Tier labels: all accepted. Roofer and road-paver coal-tar pitch T1 rests on IARC evaluating 'coal-tar pitch as encountered in paving and roofing' (an agent-in-trade evaluation); reviewer may confirm policy.
- Road-paver `iarc_notes` (Vol. 103 Group 2B, inadequate human evidence, mechanistic rationale, exposure lower than roofers, decline 2-3x per decade) all confirmed; zh matches.
- Chinese `how` text matches English in 52 of 54 links; mismatches: asbestos-demolition Lead (zh omits 'burning off'), carpenter-joiner PCP (zh omits the IARC clause).
- Strongest links (primary-source, job-specific): painter occupation and maternal, roofer bitumens and coal-tar pitch, asbestos removal asbestos and silica, stone-worker silica, plumber asbestos/lead/silica, carpenter-joiner occupation/wood dust/asbestos, labourer silica/asbestos/Cr(VI).
