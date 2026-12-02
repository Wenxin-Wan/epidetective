# D4 summary: energy-services batch (2 December 2026)

Files: oil-refinery-worker (5 items), fuel-handler (5), radiation-worker (6), driver (5), car-mechanic (5), hairdresser (5), beautician (5), dry-cleaner (5), cook-chef (5) = 46 task items, 9 `top3` blocks, `rights` for EU/US/CN in every file. Not committed.

## Read versus not read (verified flags)
- Read and verified: 29 CFR 1910.1028 (benzene), 1910.1001 (asbestos), 1910.1200, 10 CFR 20.1101 (eCFR); NIOSH Hierarchy of Controls and Nail Technicians pages; NIOSH Pocket Guide benzene; EU-OSHA Stop Carcinogens page; China NHC Order No. 5 (工作场所职业卫生管理规定, 2021, via gov.cn), full text with articles.
- Not reachable, so cited `verified: false`: EUR-Lex (Directive 2004/37/EC, 2009/148/EC, 2013/59/Euratom; article headings seen only in search summaries), HSE (all COSHH sheets and MVR pages; cited from search listings), osha.gov (general duty clause, nail-salon pages), EPA PCE rule (search summary only), the Law on Prevention and Control of Occupational Diseases itself (cited without article numbers; articles are cited only from the NHC Provisions I read).
- Network setting needed to finish verification: eur-lex.europa.eu, www.hse.gov.uk, www.osha.gov, www.legislation.gov.uk.

## Schema notes
- Task items use `for: {"agent": null, "agents": [...], "task": id}` (a task covers several agents); schemas.md shows a single agent string. Coordinator may want to flatten.
- Added `masks_note`, `link_outs[].url_checked` (true only where I fetched the page), `job_name`, per-item `notes`.
- `substitution_examples` is sparse by design: only two items (vapour recovery for fuel loading, wet cleaning vs PCE) and one weak one (water-based cleaning in vehicle repair, HSE listing only). Radiation, driver, hairdresser, beautician, cook files have none: no sourced example was reachable. No brands anywhere.

## Findings worth knowing
- OSHA's benzene standard does NOT apply to retail petrol dispensing (unless indoors over 4 h/day) or to bulk wholesale loading with vapour control (29 CFR 1910.1028(a)(2)). Fuel-handler and refinery loading pages say so, so US workers are not told a limit protects them when it does not.
- China: Art. 27 of the NHC Provisions requires employers to prefer and gradually substitute safer technology and materials; Art. 17 specifically requires radiation signs, interlocks, alarms and personal dosimeters; Art. 16 bans giving cash instead of protective equipment. These are good plain-language rights lines.
- EPA's Dec 2024 PCE dry-cleaning phase-out (to 2034) is under reconsideration (July 2025); status after that unknown. Page text says "check current status".
- US radiation: ALARA duty is read (10 CFR 20.1101); OSHA 1910.1096 dose limits not re-read (marked false).

## Weak spots / decisions for coordinator
1. Driver and cook-chef: no job-specific control guidance reached. Controls are general ventilation or exhaust practice; flagged in notes, some items have no source beyond NIOSH hierarchy. Consider an owner check or dropping detailed items until verified.
2. Beautician: strict D3 result (no T1/T2). Controls rest on NIOSH nail-technician page only. Peel and UV-lamp tasks carry no cancer link and no sources; consider dropping those two items.
3. Refuelling "self-service removes handler exposure" and gamma-radiography "non-source methods" are common practice with no source read; marked in item notes. Remove if not sourced by V1.
4. Car mechanic: low-confidence D3 links (welding fumes, Cr(VI), nickel, cadmium, tetrachloroethylene) have controls listed under bodywork and degreasing; if V1 drops the links, drop those agents from the item (controls remain generic). Painter evaluation not absorbed (D3 decision 7); item cross-refers to the painter page.
5. Hairdresser: IARC occupational evaluation does not say which task or product drives risk, so controls are general; personal hair-colourant use (Group 3) not covered.
6. EU rights line cites Directive 2004/37/EC Arts 4, 5, 11, 14 from headings seen in search results (note: information and training is Art. 11, hygiene and individual protection Art. 10). Needs a check against EUR-Lex text before launch. Directive scope is for agents it covers (not every IARC agent); the rights line says "carcinogen" and the page should add that Annex scope applies.
7. Chinese text is a first draft in worker register; native review needed (e.g. 油气回收, 适合性检验 terms).
