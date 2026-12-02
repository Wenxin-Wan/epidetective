# D4 summary: manufacturing batch

Agent D4-manufacturing, 2 December 2026. Eight job files in this folder. Chinese text is a draft for native review.

| Job | Items (tasks) | Substitution examples | Notes |
|---|---|---|---|
| furniture-woodworker | 5 | 0 | extraction at source (NIOSH table-saw and sander data); wood dust has no OSHA limit in 1910.1000 |
| shoe-leather-worker | 4 | 0 | benzene-free glue; 2 items lack a task-specific source (verified false) |
| textile-worker | 3 | 0 | benzidine (29 CFR 1910.1003); spin-card item unsourced beyond general duties |
| electronics-assembly | 3 | 0 | benzene, DCM, TCE cleaning; arsenic item rests on OSHA arsenic standard |
| printer | 2 | 2 (NIOSH) | water/oil-based cleaners; plant-based inks |
| chimney-sweep | 3 | 0 | NIOSH 2024-122 sweep sheet; EU Annex I covers coal-soot work |
| cleaner | 3 | 0 | no documented cancer link: general guidance for cleaning chemicals, flagged `no_documented_link` |
| glass-ceramics-worker | 5 | 0 | silica, lead, arsenic, cadmium, asbestos via OSHA standards and NIOSH silica page |

## Dropped (decision 2)
Tasks with no D3 agent link and no source: stitch (shoe), weave-knit and cut (textile), solder and night (electronics), plate/screen/bind (printer), inspect/roof (chimney sweep), hosp-waste and night-office (cleaner). The textile industry T1 agent is attached to the spinning and dyeing items.

## Not verified / sources not reachable
- HSE (UK), stopcarcinogensatwork.eu, NEPSI, osha.gov, cecc.gov: not reachable. Marked `verified: false` where cited (HSE wood dust; links only for NEPSI, S.T.O.P. chimney sweeper, HSE COSHH).
- Items marked `"verified": false` (shoe cut-skive, buff-grind; textile spin-card; printer press-ink) rest only on general hierarchy-of-controls and legal duties; their task wording is plain-language application, not sourced.
- Substitution lines inside hierarchies for glass batch and glaze rest only on the generic Directive Art. 4 / China Law Art. 23 duty; no glass or ceramics substitution example was found, so `substitution_examples` is empty. Same for furniture, shoe (GB 19340-2014 seen only in a search listing), textile, electronics (the only candidate, a NIOSH 1993 citrus-cleaner evaluation, was metal parts and caused skin problems), chimney sweep.
- Silica in EU: Annex I of the original 2004 text does not list it; later amendments (2017 onwards) not re-read.
- EU-OSHA `stopcarcinogensatwork` pages and HSE sheets would add task detail (e.g. wood-dust LEV, glass and ceramics silica) if allowed.

## Read in full this session
EU Directive 2004/37/EC original text via Publications Office Cellar (Arts 4, 5, 11, 14, Annex I); EU-OSHA Directive summary; PRC Occupational Diseases Law 2018 text (Arts 20, 22, 23, 26, 33-36, 39) from nirp.chinacdc.cn; NHC Provisions (Order 5) Arts 20, 27, 28; eCFR 29 CFR 1910.1000, .1001, .1003, .1018, .1025, .1027, .1028, .1048, .1052, .1053, .134, .1200; NIOSH Hierarchy of Controls, NIOSH ECD (table saws, random orbital sanders, printing substitution), NIOSH sweep sheet 2024-122, NIOSH silica page, OSHA/NIOSH cleaning InfoSheet 2012-126, EU-OSHA E-fact 41.

## For the coordinator
- The Directive text read is the original 2004 version; consolidated amendments not read, so article numbers (4, 5, 11, 14) are the original ones.
- Cleaner: the page should use the "not evaluated" state; the file carries `no_documented_link` and a plain `general_guidance_note`.
- `verified` per item is computed: true only when a task-/agent-specific verified source is attached beyond the general hierarchy and legal-duty sources.
- Scratch files are in `d4-controls/work/manuf/`.
