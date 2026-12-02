# Reconcile summary, batch "metal" (2 December 2026)

Jobs: welder, foundry-worker, machinist, aluminium-smelter, coke-steel-worker, electroplater, battery-worker, shipyard-worker. D3 files edited in place; records in `verify/reconcile-<job>.json`; non-added candidates in `verify/candidates-metal.md`; V1 record in `verify/summary-v1-metal.md` (rebuilt, see below). Nothing committed.

## Counts (62 records: 58 existing links, 3 iarc_notes, 1 addition)
| Action | Count |
|---|---|
| keep | 24 |
| fix | 28 (3 are iarc_notes) |
| drop | 9 |
| add | 1 |

Links per job after reconcile: welder 8, foundry-worker 8, machinist 7, aluminium-smelter 3, coke-steel-worker 5 (1 added), electroplater 5, battery-worker 7, shipyard-worker 7. Total 50 links; 1 is `added_from_v2` and pending its own V1 check.

## Dropped (moved to considered_not_included)
- welder / Benzene (rule 1: V2 doubtful and V1 occurs "partly"). See open question 1.
- machinist / Benzene, Welding fumes (V1 not_supported).
- aluminium-smelter / Asbestos; coke-steel-worker / Asbestos (V1 not_supported, list entries only).
- coke-steel-worker / Coal-tar distillation (separate industry; V2 doubtful, V1 occurs partly).
- electroplater / Silica (V1 not_supported, V2 doubtful).
- battery-worker / 2,3,7,8-TCDD (source unreachable, V2 doubtful).
- shipyard-worker / Arsenic (antifouling-paint use only; no shipyard source).

## Main fixes
- Aluminium: coal-tar pitch re-typed exposure_sources with the note that IARC's pitch evaluation is paving and roofing, "handled hot" removed; carbon electrode note that the Chinese study pooled electrode and pot-room workers (T1 kept for anode-plant staff).
- Foundry: welding fumes reworded (no "repair") with the Vol. 100F source; lead mainly_past; nickel zh aligned.
- Machinist: mineral oils mainly_past; cobalt with tungsten carbide low and reworded, tasks emptied; Cr(VI) re-sourced to WES Table 44 machining; 1,1,1-TCA given Vol. 130 s.1.4.4.
- Coke-steel: CAREX EU counts marked sector level (silica, acid mists); Cr(VI) "tapping" removed.
- Battery: arsenic cited to Vol. 100C "battery assembly", period unknown, tasks emptied; antimony cited to Vol. 131 s.1.4.2(e); acid mists to formation and charging (Vol. 100F s.1.2.1); PCBs get Vol. 107 s.1.5.5 (T2); cadmium and nickel WES waste-sector bands converted to not_quantified.
- Shipyard: nickel values stated as arithmetic means; silica cited to the Vol. 100C row "Shipbuilding and repair, abrasive blasting"; lead re-sourced to Vol. 98 shipyard paint-removal measurements (T2, confidence medium).
- All three cobalt iarc_notes (welder, machinist, battery) now cite the CAREX Canada cobalt profile and the Vol. 131 cobalt chapter (https://publications.iarc.who.int/download/C01-Mono01-131.pdf, s.1.4.2 and s.6.4, opened and checked by the reconciler).

## Addition (`added_from_v2`, pending V1)
coke-steel-worker / Benzene (T2, task_specific, Vol. 120 s.1.3: USA 1978-83 coke-oven average 8.46 ppm; UK 1986 0.31-1.32 ppm). Rule 5 applied. The data are old; V1 should check the Vol. 120 text.

## Prevalence
Only one band remains: welder welding fumes ("most", level job, Vol. 118 Table 1.5). The two WES waste-sector bands in battery-worker became not_quantified. Every other object is not_quantified; level is null except the three CAREX EU sector counts (coke silica, coke acid mists, electroplater acid mists), where level is "sector" to say the figure is a sector count (V1 and the coordinator asked for this). No AWES band existed.

## Open questions for the owner
1. Welder benzene: the coordinator note said "stays low", but rule 1 requires a drop (V2 doubtful, V1 occurs "partly", how not supported). Restore it at low confidence only if you want that exception.
2. Period "unknown" (battery arsenic) is not one of the schema values (current, mainly_past, past_and_current); add it to schemas.md or choose a value.
3. Not_quantified with level "sector" (three CAREX counts) departs from the brief's wording (null for not_quantified); say if you prefer null.
4. Battery cadmium and nickel: I read the WES waste-sector band as not applying (battery manufacture is not in that sector), so it became not_quantified; V1 had called the sector label correct. Reverse it if you count e-waste recycling as a core exposed group.
5. Shipyard lead was kept with the Vol. 98 source (neighbouring painting data, an exposure measurement rather than the painter evaluation); you asked for lead to go unless a source places it in shipyards, and this one does. Drop it if you read decisions-d3 item 7 more widely. It needs its own V1 pass since V1 never saw the Vol. 98 source.
6. Candidates that meet the letter of rule 5 but were left out: welder thorium-232, machinist tetrachloroethylene, shipyard benzene and dichloromethane (see candidates-metal.md).
7. Machinist cobalt with tungsten carbide and the battery arsenic link now have empty `tasks` lists; check the page tolerates that.
8. summary-v1-metal.md was rebuilt from your relay and the v1 files, not from V1's own text.
