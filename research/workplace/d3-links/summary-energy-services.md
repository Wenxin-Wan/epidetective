# D3 summary: energy-services batch (2 December 2026)

Files: oil-refinery-worker, fuel-handler, radiation-worker, driver, car-mechanic, hairdresser, beautician, dry-cleaner, cook-chef (.json). 45 links. No link is T1 except the three IARC-evaluated occupations. Decisions in decisions-d3.md applied: every prevalence has `level` (and `setting` when sector); hairdresser has `iarc_notes` (personal hair colourant use, Group 3); no proxies used.

| Job | Links | By type / tier | Weakest links |
|---|---|---|---|
| oil-refinery-worker | 7 | 1 iarc_occupation T1; 3 exposure_sources T2; 3 task_specific T2 | mineral oils, nickel, silica (listed in Vol. 45 Table 5 only, no measurements; low) |
| fuel-handler | 3 | 3 exposure_sources T2 | diesel exhaust (co-exposure; medium) |
| radiation-worker | 4 | 1 exposure_sources T2; 3 task_specific T2 | uranium, plutonium (medium; sub-groups only) |
| driver | 4 | 3 exposure_sources T2; 1 task_specific T2 | night shift (sector-level statement only; low) |
| car-mechanic | 11 | 7 exposure_sources T2; 4 task_specific T2 | tetrachloroethylene (low); welding fumes, Cr(VI), nickel, cadmium (a tick in Vol. 138 Table 1.10 from JEMs, no concentrations; low) |
| hairdresser | 2 | 1 iarc_occupation T1; 1 exposure_sources T3 | formaldehyde (Ghana salon measurements; low) |
| beautician | 2 | 2 exposure_sources T3 | both low |
| dry-cleaner | 5 | 1 iarc_occupation T1; 4 exposure_sources T2 | benzene, 1,1,1-trichloroethane (low) |
| cook-chef | 2 | 2 exposure_sources T2 | formaldehyde (medium) |

## Beautician / nail technician (strict result)
No T1 or T2 link. IARC Vol. 99 evaluated hairdressers and barbers only (beauticians: one ovarian SIR 1.0, 3 cases). CAREX Canada, WES and the Vol. 138 JEM table do not name the job. Only two T3 links exist (benzene, formaldehyde), from air measurements in beauty/nail salons in Iran, Ghana and South Africa, mixed salon types, low confidence; abstracts only read. Considered and left out: UV nail lamps (not an IARC-evaluated device; exposure is mainly clients' hands; scoping review 2025), toluene/acetone/acrylates (not carcinogens in IARC), talc. Owner decision: publish the two T3 links at low confidence, or show "no documented link".

## Agents that matter but are not in the explorer (for the owner)
- Gasoline engine exhaust, Group 2B (Vol. 105): drivers, mechanics, fuel handlers (Vol. 105 ranking, https://publications.iarc.who.int/download/mono105-005-Diesel-S5-S6.pdf).
- PAHs / benzo[a]pyrene: refinery (Vol. 45 s.2.4), mechanics, cooks (charbroiling).
- 1,2-Dibromoethane (2A): service station attendants ~40 ug/m3 in the leaded-petrol era (Vol. 45 s.2.5(e)).
- Used engine oils (2B): mechanics (Vol. 138 s.1.4.2 note).
- Carbon tetrachloride (2B): early dry cleaning (Vol. 63).
- Refinery bitumen processing (Vol. 45 Table 5): not the road/roofing evaluations in the explorer; under decision 1 not linked.
- Heterocyclic amines / acrolein in cooking fumes (Vol. 95).

## Could not verify / caveats
- Group 2A of petroleum refining and 2B of dry cleaning rest on the classification list (read by D1) plus OCR Vol. 45/63 text, which prints the group garbled.
- Europe PMC studies (T3): abstracts only; Gonabad formaldehyde units lost in abstract.
- No Chinese official exposure source reached for any job; cooks have Chinese kitchen data from Vol. 95 Table 1.11 and two Sci Rep papers. Chinese-language search for coal/wood commercial kitchens, dry-cleaning solvents and refinery data is open.
- Prevalence: no source gives a job-level share for these agents. Only band given: tetrachloroethylene in dry cleaners ("most", sector level: share of shops using it). WES circumstance shares are shares of exposed workers and are written as such.
- Driver night-shift: job-level source (e.g. Eurofound) not retrieved.
- Vol. 138 Table 1.10 links for mechanics (welding fumes, Cr(VI), nickel, cadmium) need CANJEM/MatEmESp check before keeping.
- Expert-judgement-only items left out: night shift for refinery, fuel handlers, cooks, radiation workers.
