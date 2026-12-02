# D4 summary: energy-services batch (2 December 2026)

Files: oil-refinery-worker (5 items), fuel-handler (5), radiation-worker (6), driver (5), car-mechanic (5), hairdresser (5), beautician (5), dry-cleaner (5), cook-chef (5) = 44 task items (beautician chemical-peel and UV-lamp items dropped per decisions-d4 no. 2), 9 `top3` blocks, `rights` for EU/US/CN in every file. Not committed.

## Read versus not read (verified flags), updated after decisions-d4
- Read and verified: 29 CFR 1910.1028, 1910.1001, 1910.1200, 10 CFR 20.1101 (eCFR); NIOSH hierarchy and nail-technician pages; NIOSH Pocket Guide benzene; EU-OSHA Stop Carcinogens page; China NHC Order No. 5 (2021) articles.
- Now also read (EU Publications Office, consolidated text via https redirect): Directive 2004/37/EC (08.04.2024 version) Arts 2, 4, 5, 10, 11, 12, 14, Annex I, Annex III; Directive 2009/148/EC Arts 3, 6, 7, 11, 15, 16, 18; Directive 2013/59/Euratom Arts 5, 9, 10-12. All now `verified: true`.
- Still not reachable, cited `verified: false`: HSE pages, osha.gov (general duty clause), EPA PCE rule (search summary), the Chinese Law on Prevention and Control of Occupational Diseases itself (no article numbers cited).
- Item-level `verified` is true only for items whose sources were all read and that carry no gap note: 16 of 44 (refinery 2, fuel 4, radiation 5, driver 2, beautician 2, cook 1; car-mechanic, hairdresser, dry-cleaner 0 because they rest on HSE/EPA pages that were unreachable). "Verified" means the sources were read, and the NIOSH hierarchy page supports only the general ordering of controls, not each specific measure.

## Corrections from reading the Directive
- Health surveillance is Art. 14: Member States must arrange it (not the employer directly). Rights line reworded; Art. 10 is hygiene and personal protection, Art. 11 information and training.
- Rights line now says it covers the carcinogens and processes the Directive lists (Annex I, category 1A/1B), not every IARC agent (decision 5).
- Annex I item 8 (work involving diesel engine exhaust emissions) and item 7 (dermal exposure to used engine oils) are listed: relevant to driver, fuel-handler and car-mechanic. Annex III has no separate diesel limit in the text read.
- Annex III binding limits now quoted in rights lines: benzene 0.2 ppm (0.66 mg/m3) from 5 April 2026; trichloroethylene 10 ppm; formaldehyde 0.3 ppm.
- Euratom: 20 mSv in a single year (Art. 9(2)); optimisation (ALARA) Art. 5.
- Asbestos Directive: exposure reduced to a minimum (Art. 6); identify presumed asbestos before maintenance (Art. 11).
- US scope notes kept (benzene standard excludes retail dispensing and vapour-controlled wholesale loading).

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
2. Beautician: strict D3 result (no T1/T2). Controls rest on the NIOSH nail-technician page only. Peel and UV-lamp items dropped.
3. Refuelling "self-service removes handler exposure" and gamma-radiography "non-source methods" are common practice with no source read; marked in item notes. Remove if not sourced by V1.
4. Car mechanic: low-confidence D3 links (welding fumes, Cr(VI), nickel, cadmium, tetrachloroethylene) have controls listed under bodywork and degreasing; if V1 drops the links, drop those agents from the item (controls remain generic). Painter evaluation not absorbed (D3 decision 7); item cross-refers to the painter page.
5. Hairdresser: IARC occupational evaluation does not say which task or product drives risk, so controls are general; personal hair-colourant use (Group 3) not covered.
6. EU articles now read and checked (see above); no open issue.
7. Chinese text is a first draft in worker register; native review needed (e.g. 油气回收, 适合性检验 terms).
