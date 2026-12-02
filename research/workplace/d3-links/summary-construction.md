# D3 summary: construction batch

Written 2 Dec 2026 by research agent D3-construction. Files: one JSON per job in this folder. Nothing committed.

Method notes: IARC texts read from PDFs (Vol. 100C, 100D, 100F, 103, 105, 107, 117, 118 Section 1, Suppl. 7); EU-OSHA WES 2022-23 read in the full PDF; CAREX Canada profile pages read online; engineered stone from Fazio 2025 (open access). Every quote field was machine-checked against the source text; table values are given in the locator, not as quotes. AWES (Australia) figures come from exposure-atlas/data/sectors.json and are flagged `verified: false` (paper not open access, abstract only).

Prevalence bands are SECTOR figures (WES construction 57.5% silica, 19.1% lead, 21.4% Cr(VI), 6.7% asbestos civil engineering, 11.5% wood dust; AWES construction industry 86% solar, 37% diesel, 15% formaldehyde, 14% benzene, 4% asbestos), not job figures. Say so on the site.

## Links per job

| Job | Links | by type | by tier | confidence (high/med/low) |
|---|---|---|---|---|
| painter | 11 | exposure_sources 1, iarc_occupation 2, task_specific 8 | T1 2, T2 9 | 3/5/3 |
| roofer | 7 | exposure_sources 2, iarc_occupation 2, task_specific 3 | T1 2, T2 5 | 2/3/2 |
| asbestos-demolition | 6 | exposure_sources 2, task_specific 4 | T2 6 | 2/1/3 |
| stone-worker | 1 | exposure_sources 1 | T2 1 | 1/0/0 |
| construction-labourer | 9 | exposure_sources 8, task_specific 1 | T2 9 | 3/2/4 |
| electrician | 4 | exposure_sources 1, task_specific 3 | T2 4 | 1/1/2 |
| plumber-pipefitter | 4 | exposure_sources 2, task_specific 2 | T2 4 | 3/1/0 |
| carpenter-joiner | 7 | exposure_sources 3, iarc_occupation 1, task_specific 3 | T1 1, T2 6 | 3/2/2 |
| road-paver | 5 | exposure_sources 2, iarc_occupation 1, task_specific 2 | T1 1, T2 4 | 2/2/1 |

Total 54 links, 9 jobs.

## Weakest links (confidence low, for review)

- painter: Trichloroethylene
- painter: Formaldehyde
- painter: Solar radiation
- roofer: Engine exhaust, diesel
- roofer: Lead compounds, inorganic
- asbestos-demolition: Polychlorinated biphenyls
- asbestos-demolition: Engine exhaust, diesel
- asbestos-demolition: Chromium(VI) compounds
- construction-labourer: Wood dust
- construction-labourer: Lead compounds, inorganic
- construction-labourer: Welding fumes
- construction-labourer: Creosotes
- electrician: Lead compounds, inorganic
- electrician: Polychlorinated biphenyls
- carpenter-joiner: Pentachlorophenol
- carpenter-joiner: Solar radiation
- road-paver: Lead compounds, inorganic

## Decisions applied (decisions-d3.md, 2 Dec 2026)

- Road paver: the proxy link to "Bitumens (hard, mastic asphalt work)" was removed. IARC's evaluation (straight-run bitumens during road paving, Group 2B, inadequate human evidence, Vol. 103) is recorded under `iarc_notes` in road-paver.json; the removed agent is listed in considered_not_included. No other link in this batch used a proxy.
- Every prevalence object now has `level`: "sector" for WES, AWES and WOODEX figures (the sector is named in `basis`), "job" for the not_quantified entries (no figure).
- Carpenter-joiner wood dust has a list of two prevalence objects with a `setting` label: manufacture of joinery (most, 71%) and construction (few, 9%; WES 11.5%).
- Painter (maternal occupational) carries `"concerns": "children"`.
- ELF magnetic fields (electrician) and workplace secondhand smoke (construction-labourer) are in considered_not_included with the decision 4 reason.

## Still open

- Sector bands may overstate or understate individual jobs (e.g. silica 57.5% in construction applied to painters or electricians); the pages should always name the sector.
- Painter benzene/天那水 and Chinese silica reports: see "Could not verify".

## Agents that matter for these jobs but are not in the explorer

- Bitumens, straight-run, road paving (IARC Vol. 103, 2B): https://publications.iarc.who.int/download/mono103-006-Bitumens.pdf, Section 6.4.
- Titanium dioxide (2B), carbon black (2B), toluene diisocyanate (2B), 4,4'-methylenedianiline (2B), epichlorohydrin (2A), ethyl acrylate (2B), phenyl glycidyl ether (2B), 2-nitropropane (2B): all listed as painters' materials in IARC Vol. 100F Table 1.1 (https://publications.iarc.who.int/download/mono100F-35_new.pdf); no exposure data for painters beyond the table.
- Man-made vitreous fibres (insulation wool): relevant for demolition and insulation work; IARC current evaluation not read.
- Styrene (2A is in the explorer) was left out of stone work, but solvents of PVC cements (tetrahydrofuran etc.) used by plumbers are not in the explorer.
- Treated-timber agents (creosote 2A is in explorer; CCA arsenic is) were not linked to carpenters for lack of carpenter-specific data.

## Could not verify

- Chinese realities: no verified Chinese source for this batch. Search results pointed to reports of rapid silicosis in engineered-stone (人造石英石) workers in China (chinanews.com.cn, 2 Jul 2026; Dai Ai Qing Chen foundation report, June 2026) but chinanews.com.cn is not reachable from this session, so they were not cited. Benzene in 天那水/稀料: only Chinese poisoning case reports surfaced (not opened); IARC says benzene content varies by country. Whether Chinese asbestos-containing building materials are still common was not checked.
- AWES values: transcribed from the repo's sectors.json; paper full text not available.
- CAREX Canada gives numbers of exposed workers by occupation, not shares; they are quoted as counts and the band is left not_quantified.
- IARC Vol. 98 painter chapter was not read (Vol. 100F reproduces its evaluation and exposure section).
- Period statements (e.g. that coal-tar paving ended in Europe/US; PCP use fell; lead-free solder) are only partly sourced; items are marked in notes.

## Considered and left out (see each file's considered_not_included)

Magnetic fields ELF, welding fumes (electrician, painter), creosote and PCP for line workers, cadmium solder, night shift work, formaldehyde and styrene in stone work, and others with the reason in each file.
