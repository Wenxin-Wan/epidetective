# Reconcile summary, batch "energy-services" (2 December 2026)

Jobs: oil-refinery-worker, fuel-handler, radiation-worker, driver, car-mechanic, hairdresser, beautician, dry-cleaner, cook-chef. D3 files edited in place; records in `verify/reconcile-<job>.json`; non-added candidates in `verify/candidates-energy-services.md`. Nothing committed.

## Counts (records; the hairdresser iarc_note on personal hair colourants is included as a keep)
| Action | Count |
|---|---|
| keep | 16 |
| fix | 19 |
| drop | 6 |
| add | 0 |
Total 41 records (40 links + 1 iarc_note before; 34 links after).

Links per job after reconcile: oil-refinery 7, fuel-handler 3, radiation 4, driver 3, car-mechanic 7, hairdresser 2, beautician 2, dry-cleaner 4, cook-chef 2.

## Dropped (moved to considered_not_included)
- driver / Night shift work: sector-level statement only (decision 10).
- car-mechanic / Welding fumes, Chromium(VI), Nickel compounds: V1 not_supported or source unreachable; Cr(VI) cited study is of spray painters (painter cross-reference, decision 7).
- car-mechanic / Tetrachloroethylene: rule 1 (V2 doubtful, V1 occurs = partly). The alternative you offered, low confidence with "products can contain" wording, is a one-line restore if the owner wants it.
- dry-cleaner / Benzene: rule 1 (V2 doubtful, V1 occurs = partly); no measurement, Vol. 63 found none in French spotting agents.

## Main fixes
- Refinery: nickel and silica basis and locators corrected to Vol. 45 Sect. 2.5(p) and 2.5(m), both medium; nickel "how" now about furnace-deposit cleaning, zh matched; mineral oils low and mainly_past on Vol. 100F Sect. 2.2 (wax-unit pressmen 1937-56), tasks cleared; gasoline "on their hands" removed, hydrocarbon figures labelled total hydrocarbons.
- Radiation: unsourced industrial-radiography sentence removed (en, zh); radon figure re-labelled as above-ground workplaces and no longer used as this job's figure.
- Driver: benzene task_specific (tanker work), low-level traffic exposure for other drivers; diesel note reworded (Vol. 105 gave less weight to driver cohorts).
- Car mechanic: gasoline medium; asbestos how says current exposure is from old vehicles and imported parts; 1,1,1-TCA quotes added; cadmium re-tiered T3 low, biomonitoring caveat, period current.
- Hairdresser: formaldehyde kept low, task_specific, Pierce 2011 added (abstract only), Kumasi labelled as area samples in mixed salons.
- Beautician: benzene and formaldehyde kept T3 low, confirmed from full text by V1; Gonabad range added; CAREX Canada "nail hardeners" line and Kumasi removed from formaldehyde; unsourced nail-hardener release claim removed; job_note says the page shows the not-evaluated state with these findings.
- Dry-cleaner: tetrachloroethylene band "most" -> not_quantified (figure is shops, not workers).
- Cook-chef: formaldehyde high, Vol. 95 Table 1.11 and the Taiwan personal-sampling paper added; Group 2A quote and Table 1.11 locators separated; "Chinese cafeteria" corrected to Kaohsiung, Taiwan.

## Prevalence
No AWES band existed. The only band was dry-cleaner tetrachloroethylene "most" (now not_quantified). Every other object was already not_quantified. All not_quantified objects now have `level: null` (brief rule 3); the `setting` text on sector-based bases was left in place.

## Open questions for the owner
1. Level null vs sector: the brief says null for not_quantified, so driver, refinery, fuel-handler and radiation bases that quote sector figures (WES, CAREX Canada counts) no longer carry `level: "sector"`. The metal batch kept "sector" for CAREX counts; say if you want that here.
2. Refinery arsenic and dichloromethane meet the letter of rule 5 (Vol. 138 Table 1.10 names petroleum manufacturing workers) but are matrix ticks only; left out, as V2 advised.
3. Car-mechanic tetrachloroethylene: dropped under rule 1; say if you prefer it kept low.
4. Radiation-worker: the "industrial gamma radiography" task stays (CAREX Canada and WES name radiography) although the dose sentence is gone.
5. Pierce 2011 (hairdresser) was cited from V1's abstract reading; the DOI was resolved through Europe PMC (PMID 22035353) but the full text was not read.
6. Car-mechanic cadmium is a single small Pakistani biomonitoring sample; the owner may prefer to drop it.
7. Hairdresser notes still carry the Vol. 99 period caveat; the decision 15 `unknown` period was not needed in this batch.
