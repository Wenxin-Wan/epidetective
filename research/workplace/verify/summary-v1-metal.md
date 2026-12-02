# V1 source check, batch "metal" (2 December 2026): record of recommendations

Reviewer: V1-metal. Jobs: welder, foundry-worker, machinist, aluminium-smelter, coke-steel-worker, electroplater, battery-worker, shipyard-worker. The author could not write this summary, so it was rebuilt from the coordinator's relay of V1's recommendations and checked by the reconciler against the eight `verify/v1-<job>.json` files (the verdict counts below come from those files). Outputs of V1: `verify/v1-<job>.json`.

## Counts (58 links + 3 iarc_notes)
| Verdict | Links | iarc_notes |
|---|---|---|
| supported | 41 | 2 |
| partly_supported | 11 | 1 |
| not_supported | 5 | 0 |
| source_unreachable | 1 | 0 |

## Recommend dropping
- aluminium-smelter / Asbestos: one word in a list of "other potential exposures" (not_supported).
- coke-steel-worker / Asbestos: one list entry for coke-oven workers (not_supported).
- coke-steel-worker / Coal-tar distillation: concerns tar distillers, a separate industry (partly_supported; V1 offered drop or low).
- machinist / Benzene: source is the welding monograph, no machinist data (not_supported).
- machinist / Welding fumes: figures are for mechanics and fitters (not_supported).
- electroplater / Silica: blasting before plating is the author's inference (not_supported).
- battery-worker / 2,3,7,8-TCDD: abstract of one Ghana study, full text unreachable (source_unreachable).
- shipyard-worker / Arsenic and Lead: general sources that do not name shipyards (partly_supported; V1 offered drop or low). Keep either only if a source places it in shipyards.

## Recommend changing
- aluminium-smelter coal-tar pitch: T2 exposure link; IARC's pitch evaluation concerns paving and roofing; remove "handled hot".
- aluminium-smelter carbon electrode manufacture: the Chinese study pooled electrode and pot-room workers (note for the page).
- battery-worker arsenic: cite Vol. 100C "battery assembly", period unknown, drop the casting-fume claim.
- machinist cobalt with tungsten carbide: low confidence, reworded; Cr(VI): cite WES "machining stainless steel, chromium-plated steel".
- welder benzene and TCE: low, reworded (V1 offered drop for benzene).
- foundry welding fumes: low, without "repair"; foundry lead: mainly_past.
- shipyard nickel values are arithmetic means, not medians.
- CAREX EU counts are sector level (coke-steel silica and acid mists, electroplater acid mists).
- Cobalt iarc_notes: cite the CAREX Canada cobalt profile and the Vol. 131 cobalt chapter (the Vol. 131 file cited for battery is the antimony chapter).

## Better sources V1 found
- machinist 1,1,1-trichloroethane: Vol. 130 s.1.4.4.
- shipyard silica: Vol. 100C table row "Shipbuilding and repair, abrasive blasting".
- battery antimony: Vol. 131 s.1.4.2(e); battery acid mists: Vol. 100F s.1.2.1 (formation and charging).
