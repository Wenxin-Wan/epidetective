# Reconciliation: chemicals-mining batch

Reconciler, 2 December 2026. Eight jobs, 59 existing links. D3 files edited in place; one `verify/reconcile-<job>.json` per job. Nothing committed.

## Counts by action
| Job | keep | fix | drop | add | links now |
|---|---|---|---|---|---|
| chemical-plant-operator | 13 | 2 | 1 | 1 | 16 |
| rubber-worker | 4 | 4 | 2 | 0 | 8 |
| plastics-composites-worker | 4 | 1 | 1 | 1 | 6 |
| dye-pigment-worker | 7 | 3 | 0 | 0 | 10 |
| lab-technician | 3 | 2 | 0 | 1 | 6 |
| underground-miner | 2 | 3 | 1 | 0 | 5 |
| coal-miner | 0 | 1 | 2 | 0 | 1 |
| quarry-worker | 0 | 2 | 1 | 1 | 3 |
| Total | 33 | 18 | 8 | 4 | 55 |

## Dropped (moved to `considered_not_included` with reason)
- rubber-worker: 4-aminobiphenyl (history only, no measurements), asbestos (cohort risk finding, not exposure).
- chemical-plant-operator: benzidine (cited CAREX table lists no chemical manufacturing).
- plastics-composites-worker: acrylonitrile (polymer plants only; ABS moulding non-detectable in the Vol 136 text).
- underground-miner: asbestos (WES sector figure only).
- coal-miner: diesel (Australian method study), radon (one Brazilian mine).
- quarry-worker: asbestos (WES sector figure, "some rock contains asbestos" not in source).

## Main fixes
- rubber-worker: benzene rescoped to exposure_sources, mainly_past, locator fixed; trichloroethylene and 1,1,1-trichloroethane to T3 with a reworded how; 2-MBT how states it is an IARC Working Group judgement.
- chemical-plant-operator: acrylonitrile now task_specific, with the Vol 136 monograph exposure text (reactor cleaning and loading; read and quote-checked by me); dichloromethane mainly_past.
- plastics-composites-worker: dichloromethane period widened to past_and_current on V2's polyurethane-manufacture measurement (Vol 110 Table 1.2; not yet V1-checked).
- dye-pigment-worker: textile industry mainly_past; auramine how matches IARC's process-chemical list; unsourced market-withdrawal remark removed from benzidine.
- lab-technician: stricter D3 rule kept (coordinator a). Benzene kept only as refinery lab technicians (IARC Table 1.3) plus CAREX Canada, mainly_past, low. 4-Chloro-o-toluidine period set to "unknown".
- underground-miner: WES silica and diesel bands now name the sector "mining of metal ores or other mining and quarrying" and say most respondents (119 of 158) were quarry workers and the figure is not underground-specific (coordinator b). Arsenic band set to not_quantified (not a core group); how reworded to WES's copper/gold circumstance.
- coal-miner: silica note corrected: 10,072 is China's national silicosis total, all industries, not coal workers (coordinator c). Type exposure_sources.
- quarry-worker: silica type exposure_sources; diesel how and tasks reduced to what the sources say. WES bands kept (sector level) because quarry workers are the majority of the sector sample.
- All not_quantified prevalence objects now have `level: null`. No AWES-based bands existed in this batch.

## Additions from V2 (`added_from_v2: true`, final `pending_v1`)
1. chemical-plant-operator: 4-chloro-o-toluidine (IARC Vol 99 exposure data, organic colorants production), low, mainly_past.
2. plastics-composites-worker: N,N-dimethylformamide (IARC Vol 115 table, polyurethane production), low, mainly_past.
3. lab-technician: N,N-dimethylformamide (IARC Vol 115 table, laboratories, 1992 Chinese data), low, mainly_past.
4. quarry-worker: solar radiation (CAREX Canada, open-pit mining), low, qualitative.
Other V2 candidates are in `verify/candidates-chemicals-mining.md`.

## Open questions for the owner
1. lab-technician trichloroethylene rests only on the WES lab-work share (27%, the leading circumstance). It was kept under D3's rule, but coordinator rule (a) asks for IARC or CAREX to name lab work. Drop it if the stricter reading applies.
2. lab-technician 4-chloro-o-toluidine has `period: "unknown"`, which is outside the D3 enum (current, mainly_past, past_and_current). Either add "unknown" to schemas.md or choose mainly_past.
3. Asbestos was dropped for underground-miner and quarry-worker as sector inference only. If the owner wants a sector-level "few" entry shown for mining, restore it as a labelled sector note.
4. Lab benzene was kept although V2 listed it among doubtful links, because V2 also derived it from the CAREX Canada profile that names laboratory technicians. Literal rule 1 would drop it.
5. Auramine and magenta production on chemical-plant-operator were not added (V2 opened only evaluation sections). They are T1 process evaluations; the owner may want them cross-referenced to dye-pigment-worker.
6. Rubber-worker 4-aminobiphenyl: V1 allowed "a clearly labelled historical-only entry"; I dropped it. Restore if wanted.
7. The four added links need their own V1 check before publication.
