# D4 summary: construction batch

Written 2 Dec 2026 by D4-construction. Nothing committed. Builder scripts in `work/` (build_sources.py, build_d4.py).

Files: painter, roofer, asbestos-demolition, stone-worker, construction-labourer, electrician, plumber-pipefitter, carpenter-joiner, road-paver (.json). Each has top3, items (one per task that has a D3 link; `for` = {agent: null, agents: [...], task: id, task_en, task_zh}), substitution_examples, link_outs, rights (+ us_scope_note), sources.

Items: painter 5, roofer 5, asbestos-demolition 5, stone-worker 5, construction-labourer 5, electrician 4, plumber-pipefitter 4, carpenter-joiner 5, road-paver 5 (43). No item for tasks with no D3 link: electrician `line-work`, plumber-pipefitter `solvent-cement`. Substitution examples: painter 2, one each for roofer, asbestos-demolition, stone-worker, construction-labourer, carpenter-joiner, road-paver; none for electrician and plumber-pipefitter (no source found, none invented).

## Read in full (verified true)
29 CFR 1926.1153, 1926.1101, 1926.62, 1926.1126 (eCFR 2026-11-30); Directive 2004/37/EC consolidated 2024-04-08 via Publications Office Cellar (Arts 2, 4, 5, 14, Annex I); EU-OSHA summaries of 2004/37 and 2009/148; EU-OSHA OSHwiki silica and diesel; NIOSH hierarchy, silica page (summarises the Feb 2026 countertop Hazard Alert; the alert page itself returned a redirect stub), asphalt toolbox talk 2022-138, pavers and welding and wood and autobody-paint pages, milling guide 2015-105; CDC sun safety; China: 工作场所职业卫生管理规定 (令第5号, arts 4, 10, 16, 24, 27, 30, 31 on gov.cn), GBZ/T 340-2025 (recommended standard, in force 2026-02-01; sections 6.2, 6.4.5, appendix C).

## Not verified (verified:false in the files)
- REACH Annex XVII entries 47 (Cr VI in cement) and 59 (dichloromethane strippers), Regulation 2023/1464 (formaldehyde), Directive 2004/42/EC, Directive 2019/130: ECHA/EUR-Lex blocked or only reached through search summaries. Used for substitution examples and three measures.
- OSHA wood dust eTool, OSHA welding fact sheet: osha.gov returns 403.
- OSH Act s.5(a)(1) text and the Chinese 职业病防治法 text: not readable (law hosts blocked); no article numbers cited for the Chinese law.
- HSE COSHH essentials and roadmaponcarcinogens.eu: unreachable; links listed with that note.

## Weak points
- Painter spray controls use a NIOSH autobody entry (analogue, flagged in citation); carpenter extraction uses NIOSH workshop machines (router, disc sander), not site tools.
- Torch-on membrane item reuses the kettle talk by analogy (flagged); no torch-specific guidance found.
- PCB, creosote and pentachlorophenol measures rest only on the generic EU carcinogens-directive hygiene and risk-assessment duties (low specificity). Those two agents may not be Directive-covered carcinogens; the rights line says the Directive only covers what it lists.
- Coal tar item: no coal-tar-specific official guidance read; only "check before disturbing".
- Chinese text is a draft for native review.

## For the coordinator
- US scope notes included per job (e.g. stone fabrication shops likely under general-industry silica standard 1910.1053, not read; no OSHA standard for asphalt fume, solar, diesel).
- EU rights line states Directive scope (1A/1B plus Annex I processes: hardwood dust, RCS from work processes, diesel exhaust, coal tar/pitch PAHs); asbestos is under 2009/148/EC.
- Low-confidence D3 links (V1 pruning) were not removed yet; items still list them (e.g. PCB, creosote, welding fumes for labourer).
