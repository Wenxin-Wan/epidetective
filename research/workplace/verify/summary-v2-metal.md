# V2 summary, batch "metal" (agent V2-metal, 2026-12-02)

Jobs: welder, foundry-worker, machinist, aluminium-smelter, coke-steel-worker, electroplater, battery-worker, shipyard-worker.
Method: blind derivation from jobs.json, explorer_agents.json and IARC Monograph PDFs I downloaded (Vols 86, 87, 98, 100C, 100F, 105, 106, 107, 118, 120); `derived` saved before d3-links was opened. Not opened (unreachable or not downloaded): Vol. 110 (DCM, file returned HTML), Vol. 130 (1,1,1-TCA), Vol. 131 (cobalt, antimony), NCBI Bookshelf (blocked by proxy), EU-OSHA WES and CAREX Canada (not needed for derivation, not re-opened).

## Agreement
D3 is close to V2 for every job. Core links all re-derived: welder (fumes, UV, Cr(VI), Ni, Cd, Pb, asbestos), foundry (founding T1, silica, formaldehyde, Cr(VI), Ni), machinist (mineral oils, TCE, cobalt-WC, Cr(VI), Ni), aluminium (production T1, coal-tar pitch), coke-steel (coke T1, Cr(VI), silica, acid mists), electroplater (Cr(VI), Ni, acid mists, Cd, TCE), battery (Pb, Cd, Ni, acid mists, PCBs, As), shipyard (welding fumes, UV, asbestos, Cr(VI), Ni, silica, Pb).

## Agents V2 found that D3 lacks (recommend adding or deciding)
- coke-steel-worker: **Benzene** (T2, task_specific). Vol. 120 gives coke-oven and by-product worker measurements (USA 1978-83 average 8.46 ppm; UK 1986 0.31-1.32 ppm). D3 excluded it as "no exposure data read". Strongest finding of the batch.
- machinist: **Tetrachloroethylene** (and treat TCE, 1,1,1-TCA, PCE, DCM alike). D3 includes TCE and 1,1,1-TCA but excludes PCE/DCM on identical general metal-degreasing evidence. Make consistent.
- welder: Thorium-232 (T3, thoriated electrodes) and ELF magnetic fields (T3) are optional; D3 considered ELF and excluded it. Silica (fluxes) and formaldehyde: occurrence only, D3 exclusion defensible.
- shipyard-worker: Vol. 98 gives shipyard-specific benzene, dichloromethane and lead-paint data (painter cross-reference is a policy decision, item 7); ELF magnetic fields optional.

## Links V2 would drop, downgrade or re-source
- coke-steel-worker, Coal-tar distillation: source (Vol. 100F distillation s.5) shows carcinogenicity, not that coke/steel workers do it. Drop (by-product tar is inside the Coke production link).
- shipyard-worker, Arsenic: only antifouling-paint occurrence, no shipyard worker data. Move to considered_not_included.
- machinist, Welding fumes: prevalence "some" is sourced to Vol. 118 s.6.1 (cancer evidence). Set not_quantified or find a WES/CAREX job-level figure.
- machinist, Benzene and Cadmium; welder, Benzene: weak JEM or task-share sources; keep low or drop.
- foundry-worker, Welding fumes: occurrence is true, but the cited source (Vol. 118 s.6.1) does not show it; add Vol. 100F foundry s.1.2 ("fettling operations such as welding and flame cutting").
- aluminium-smelter, Carbon electrode manufacture: T1 iarc_occupation is valid for anode-plant staff only; consider task_specific or add that caveat.
- machinist, Mineral oils: period should be mainly_past (Vol. 100F: evidence is for untreated/mildly treated oils; studied metalworking oils "likely to be highly treated").
- battery-worker, PCBs: T2 only if Vol. 107 s.1.5.5 is added; the two cited journal papers alone are T3.
- battery-worker, Acid mists: Vol. 100F puts lead-battery workers in the lowest exposure group; keep confidence at medium or lower.

## Unreachable or unverified
- battery-worker, Trivalent antimony (Vol. 131 Table 1.7): not opened here; needs V1 check.
- machinist, 1,1,1-Trichloroethane (Vol. 130): not opened here.
- No source for electroplater arsenic (D3 and V2 agree on exclusion).

Files: verify/v2-<job>.json for the eight jobs. D3 files untouched, nothing committed.
