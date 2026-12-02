# V2 blind re-derivation: batch chemicals-mining

Date 2026-12-02. Jobs: chemical-plant-operator, rubber-worker, plastics-composites-worker, dye-pigment-worker, lab-technician, underground-miner, coal-miner, quarry-worker. Method: derived from D2 job profile + explorer agents + sources I opened (IARC Monograph PDFs, EU-OSHA WES 2023 report, CAREX Canada, Europe PMC). Derivations were saved before `d3-links/` was opened; every quote was machine-checked against the downloaded text. D3 files not edited, nothing committed.

## Counts

| Job | V2 agents | D3 links | In both | V2 only | D3 only |
|---|---|---|---|---|---|
| chemical-plant-operator | 18 | 16 | 15 | 3 (auramine production, magenta production, 4-Cl-o-toluidine; all optional) | 1 (styrene; supported) |
| rubber-worker | 8 | 10 | 7 | 1 (1,3-butadiene; withdrawn) | 3 (TCE, 1,1,1-TCA supported; asbestos doubtful) |
| plastics-composites-worker | 8 | 6 | 6 | 2 (1,3-butadiene withdrawn; DMF proposed) | 0 |
| dye-pigment-worker | 10 | 10 | 10 | 0 | 0 |
| lab-technician | 9 | 5 | 4 | 5 (EtO, 1,3-butadiene, arsenic, mineral oils, DMF) | 1 (4-Cl-o-toluidine; supported) |
| underground-miner | 6 | 6 | 6 | 0 | 0 |
| coal-miner | 2 | 3 | 2 | 0 | 1 (radon, single mine) |
| quarry-worker | 4 | 3 | 3 | 1 (solar radiation; optional) | 0 |
| Total | 65 | 59 | 53 | 12 | 6 |

## Recommended changes to D3 (for the reconciler)

Drop or downgrade:
- rubber-worker / Asbestos: the cited sentence is a lung-cancer association in a German cohort, not an exposure measurement; no plant source of asbestos. Drop or move to notes.
- coal-miner / Radon: single Brazilian mine with unusually high radon; keep only at low confidence or move to notes. Diesel (coal): source is a TC/EC correlation abstract, not an exposure level; low confidence stays.
- quarry-worker / Asbestos: only a sector-level WES figure and a NIOSH "some mineral commodities" estimate; consider dropping.
- plastics-composites-worker / Cadmium: only "PVC compounding" in a list; no period or job data; consider dropping or mainly_past.
- lab-technician / Benzene: values not read; keep low or drop.

Fix source or type:
- chemical-plant-operator / Acrylonitrile (and plastics-composites-worker / Acrylonitrile): D3 cites only the Vol 136 Q&A. The monograph itself gives task data (manual reactor cleaning, reactor unloading; lowest exposure in resin production). Use it; chemical-plant link becomes task_specific, plastics link should be exposure_sources.
- plastics-composites-worker / Dichloromethane: Vol 110 Table 1.2 has a recent polyurethane-manufacture measurement (8 ppm TWA), so period could be past_and_current.
- chemical-plant-operator / TCE and o-toluidine: WES names "chemical or pharmaceutical products manufacturing" as a task (22%, 13% of exposed); type could be task_specific. Minor.

Consider adding:
- plastics-composites-worker: N,N-Dimethylformamide (Vol 115, polyurethane production mean 11.9 mg/m3).
- lab-technician: ethylene oxide, 1,3-butadiene, arsenic (WES lab-work circumstance 15-18% of exposed). D3 applied a stricter internal rule than schemas.md; this is a coordinator decision.
- chemical-plant-operator: auramine and magenta production, 4-chloro-o-toluidine (optional, plant-type specific).
- quarry-worker: solar radiation (CAREX Canada lists open-pit mining; qualitative, low).

D3 correctly left out 1,3-butadiene for rubber-worker and plastics-composites-worker. V2 had listed it blind, then found Vol 100F: butadiene "is not usually found in detectable concentrations in workplace air during the manufacture of finished rubber and plastic products". V2 withdraws it.

## Other notes
- underground-miner: identical agent set, types and tiers. Prevalence bands are WES sector-level (mining of metal ores or other mining and quarrying, n=158), labelled `sector` in D3; no WES coal-mining data exist (cell suppressed).
- V2 period claim for isopropyl alcohol manufacture (mainly_past) was not sourced; withdrawn. D3's past_and_current may stand if current use is documented.
- Locators in the V2 files carry PDF page numbers (of the downloaded file) rather than monograph section numbers where I could not confirm the section number.
- Unreachable: none. Europe PMC full text of the coal-mine diesel aerosol paper (PMC9380601) returned HTTP 500, so it was not used.
- Sources came through the proxy; IARC downloads redirect to S3 (opened and read in full text). Nothing was read only as a snippet.
