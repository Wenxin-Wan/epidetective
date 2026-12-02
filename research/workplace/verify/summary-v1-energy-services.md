# V1 source check: energy-services batch (2 December 2026)

Verifier V1-energy-services. Jobs: oil-refinery-worker, fuel-handler, radiation-worker, driver, car-mechanic, hairdresser, beautician, dry-cleaner, cook-chef. 40 links in the files (D3 summary says 45; the files hold 40) plus 1 iarc_note. D3 files not edited. Per-link detail in `verify/v1-<job>.json`.

## Verdict counts (40 links)
supported 24, partly_supported 13, not_supported 2, source_unreachable 1. The iarc_note (personal hair colourant use, Group 3) is supported.

## Recommended drops or changes
Drop (decision 8, not confirmed from full text):
- car-mechanic / Welding fumes: cited paper (Menicagli 2018) measures salivary oxidative stress, not welding fumes; CANJEM/MatEmESp unreachable.
- car-mechanic / Chromium(VI): cited study (Vitayavirasuk 2005) is of spray painters (painter page, decision 7) and total chromium, not Cr(VI).
- car-mechanic / Nickel compounds: basis (Ikese 2021, spent oil and fingernails, Nigeria) could not be opened (source_unreachable).
- car-mechanic / Cadmium: Khan 2023 (full text read) is blood biomonitoring in one small Pakistani sample; downgrade to T3 low or drop.
- driver / Night shift work: sector-level statement only; drop or keep as low and sector-labelled until a job-level source exists. Not found here.

Change:
- radiation-worker / X- and gamma-radiation: delete "industrial radiography can give higher doses" (en and zh); no source, and Vol. 100D Table 1.3 shows a lower average for industrial uses (0.5 mSv) than the fuel cycle (1.8 mSv).
- radiation-worker / Radon: the 1.25 million / 4.8 mSv figure is "above-ground workplaces (radon)", not nuclear industry or uranium mining. Fix or drop the figure and its setting label.
- oil-refinery-worker / Nickel and Silica: D3 says Vol. 45 has no measurements, but Sect. 2.5(p) (nickel oxides) and 2.5(m) (silica, turn-round) give them. Correct the basis and locators; can be medium. Nickel "how" should refer to furnace deposit cleaning, not catalyst handling (Vol. 45: no data for catalyst loading).
- oil-refinery-worker / Mineral oils: keep low, set mainly_past, cite Vol. 100F Sect. 2.2 (refinery wax-unit pressmen, 1937-56) and Vol. 45 note that skin exposure fell sharply.
- oil-refinery-worker / Automotive gasoline: remove the "on their hands" skin clause (Vol. 45: no skin-exposure data).
- driver / Diesel: note overstates; Vol. 105 gave less weight to job-title studies of drivers.
- car-mechanic / Gasoline: confidence high -> medium. Tetrachloroethylene: keep low (product use only).
- cook-chef / Formaldehyde: better supported than stated (Vol. 95 Table 1.11, Taiwan personal sampling); can be high.
- hairdresser / Formaldehyde: only partial (Kumasi area samples in mixed salons; keratin paper is spirometry). Keep low; add Pierce 2011 (abstract read only).
- beautician (both): confirmed from full text as measurements in salons (Tehran nail salons personal; Lahijan and Gonabad mixed salons, area). Benzene may be shown at T3 low per decision 9. Formaldehyde: all Gonabad values below the WHO guideline, Kumasi salons mostly hairdressers; weak. Drop the CAREX "nail hardeners < 5%" line as a source. Gonabad units confirmed as ug/m3.
- dry-cleaner / Benzene: set period mainly_past unless a current source is added.

## Unreachable
- doi.org is blocked in this session; DOIs were resolved through Europe PMC (full text read for the Iranian, Ghanaian, Pakistani and Taiwanese papers).
- Keratin lung-function paper (PMC13320075): abstract only.
- Vitayavirasuk 2005: abstract only (not open access). Pierce 2011: abstract only.
- Ikese 2021, CANJEM, MatEmESp: not reachable.
- Chinese `how` text was compared with English; the four metal links for car-mechanic share one generic zh sentence that does not match the agent-specific en.
