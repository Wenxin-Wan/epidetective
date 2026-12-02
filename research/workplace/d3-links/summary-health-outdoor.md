# D3 batch health-outdoor: summary (2 December 2026)

Files: firefighter, night-shift-nurse, radiology-staff, oncology-pharmacy-staff, healthcare-bloodborne, farmer-pesticide, outdoor-worker, forestry-sawmill (`.json` in this folder). Decisions-d3 applied (prevalence `level`, `iarc_notes`, no proxies).

| Job | Links | By type / tier |
|---|---|---|
| firefighter | 10 | 1 iarc_occupation T1; 6 exposure_sources T2; 3 task_specific T2 |
| night-shift-nurse | 6 | 1 exposure T2; 4 task T2 (X-rays, HBV, HCV, HIV); 1 task T3 (cyclophosphamide) |
| radiology-staff | 2 | 1 exposure T2 (X/gamma); 1 task T3 (radioiodine, low) |
| oncology-pharmacy-staff | 7 | 7 task T3 (cyclophosphamide medium; 6 others low) |
| healthcare-bloodborne | 3 | 3 exposure T2 (HBV, HCV, HIV-1) |
| farmer-pesticide | 13 | 1 T1 (non-arsenical insecticides); 12 exposure T2 |
| outdoor-worker | 2 | solar radiation T2; glyphosate task T2 |
| forestry-sawmill | 7 | 2 exposure T2; 5 task T2 |

## Weakest links (confidence low)
- Firefighter: solar radiation (one phrase in Vol. 132).
- Night-shift nurse: X- and gamma-radiation (Dutch nurse self-report, no doses).
- Radiology: radioiodine (external dose-rate study only).
- Oncology: melphalan, chlorambucil, busulfan, etoposide, thiotepa, treosulfan (named by IARC Vol. 124 as handled by Italian nurses; no agent-specific measurement).
- Farmer: arsenic (legacy use, not worker data); benzene (AWES sector figure, source inferred).
- Forestry: mineral oils.
- Medium: atrazine and alachlor (only the Vol. 140 Q&A read, not the monograph).

## Not verified / limits
- AWES figures taken from exposure-atlas/data/sectors.json; paper not read (`verified: false`).
- Twelve-French-settings study (PMC10049707) was not read; not cited as a source.
- Chinese-specific sources: Chongqing radiology dosimetry (abstract), Shaoxing blood exposures (abstract), Chinese rice knapsack-spraying study (abstract), Yu 2005 plywood factories via the IARC 100F table. No Chinese source found for firefighters, night nurses or sawmills. Abstract-only sources flagged in locators.
- Vol. 105 and Vol. 92 were read as summary sections only. Vol. 53 text is OCR.
- Parathion/tetrachlorvinphos groups in `iarc_notes` (farmer) are from memory (verified false).
- Sector WES figures do not exist per agent for health care; no health-sector prevalence bands given.

## Agents that matter but are not in the explorer
- Polycyclic aromatic hydrocarbons / benzo[a]pyrene (firefighters, Vol. 132; agriculture AWES 76%).
- Engine exhaust, gasoline (2B, Vol. 105): chain saws, loggers (in `iarc_notes`, forestry).
- 2,4-D (2B, Vol. 113), parathion, tetrachlorvinphos (2B, Vol. 112): farmers (in `iarc_notes`).
- Light at night (nurses); PBDEs/flame retardants (firefighters); aflatoxin-type grain exposure not sourced.

## For the coordinator
- Night shift work is tier T2 here, since IARC evaluated the exposure, not nursing.
- Tier for oncology drugs is T3 despite NIOSH hazard listing, because NIOSH lists hazard, not exposure.
- Vol. 132 Table 1.1 lists PFOA as 2B; explorer holds Group 1 (Vol. 135).
- Prevalence for the farmer rests on Australian sector data.
