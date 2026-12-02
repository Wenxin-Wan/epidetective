# D3 summary, batch "metal" (2 December 2026, agent D3-metal)

Files: welder, foundry-worker, machinist, aluminium-smelter, coke-steel-worker, electroplater, battery-worker, shipyard-worker (`<job>.json`). 58 links in total. Build scripts and downloaded texts: `work/metal/` (not for publication). Coordinator decisions applied: `prevalence.level` on every link, `iarc_notes` for evaluations missing from the explorer (cobalt, three jobs), no proxy agents.

## Links per job (type / tier)
| Job | Links | iarc_occupation T1 | task_specific T2 | exposure_sources T2 | other |
|---|---|---|---|---|---|
| welder | 9 | 0 | 7 | 2 | |
| foundry-worker | 8 | 1 | 5 | 2 | |
| machinist | 9 | 0 | 9 | 0 | |
| aluminium-smelter | 4 | 2 | 2 | 0 | |
| coke-steel-worker | 6 | 1 | 5 | 0 | |
| electroplater | 6 | 0 | 6 | 0 | |
| battery-worker | 8 | 0 | 6 | 1 | 1 task_specific T3 (dioxin, Ghana) |
| shipyard-worker | 8 | 0 | 8 | 0 | painting task cross-references the painter page (`see_job`) |

Prevalence bands: only two links carry a figure for the job: welder "Welding fumes" = most (Vol. 118 Table 1.5, 64% and 98% of job periods), machinist "Welding fumes" = some (mechanics and fitters, 50%/44%; weak match). Battery-worker cadmium and nickel = some, level "sector" (WES, waste and material recovery sector, 13.6% and 14.0%). Everything else not_quantified. CAREX Canada gives exposed counts, not shares, and WES task shares are shares of exposed workers, so neither is used as a band.

## Weakest links (confidence low, for V1)
- welder: Trichloroethylene, Benzene (co-exposure figures for chlorinated solvents or welding-exposed job periods, not welders alone).
- foundry-worker: Welding fumes (one sentence in Vol. 100F), Cadmium and Lead (UK data from 1989 and earlier).
- machinist: Benzene (from the welding monograph), Cadmium (CAREX/WES list only). Welding fumes band is a related-occupation figure.
- aluminium-smelter: Asbestos (list entry).
- coke-steel-worker: Coal-tar distillation (IARC evaluated tar distillers; equivalence with coke by-product plants not established), Asbestos (list entry).
- electroplater: Silica (depends on blasting abrasive). Chrome-plating T3 abstract: country not confirmed.
- battery-worker: Arsenic (use in lead alloys only).
- shipyard-worker: Lead, Arsenic (general sources only). Painter link removed per decisions-d3.md item 7; the blasting-painting task has `see_job: painter` and the agent is listed in considered_not_included.
- Welding fumes for welders: tiered T2 because IARC evaluated the process, not the occupation; coordinator may prefer T1.

## Agents that matter but are not in the explorer (for the owner)
- Benzo[a]pyrene (Group 1, Vol. 92; foundry, aluminium, coke): https://publications.iarc.who.int/download/mono92-10.pdf
- Cobalt metal without tungsten carbide and soluble cobalt(II) salts (2A, Vol. 131; welders 36% of exposed in WES, machinists, battery and e-waste): https://publications.iarc.who.int/download/C02-Mono02-131.pdf (recorded in `iarc_notes`).
- Tetrabromobisphenol A (2A, Vol. 115; e-waste), furfuryl alcohol (2B, foundry binders), residual fuel oils (2B, ships), N-nitrosodiethanolamine / diethanolamine in metalworking fluids (2B, Vol. 77 / 101 as listed in D1), used engine oil (not checked): D1 lists several of these with sources in `d1-agents/agents_at_work.json`.
- Isocyanates (core binders) are not IARC-classified.

## Not verified / limits
- Steelmaking, rolling, blast furnace: no IARC occupation evaluation; only agent-level links.
- China: IARC texts already contain Chinese data (Ni-Cd battery factory, Chinese welders' blood cadmium, coke ovens, carbon electrodes in China, foundry in Taiwan, China); Chinese e-waste PCB studies and a battery plant study read as PubMed abstracts only (verified marks refer to abstracts). No Chinese official exposure survey was reachable or used.
- PCBs in shipyard paints, coal-tar in ship coatings: listed in the Vol. 100F painter table but the PDF column alignment is unreadable; not linked.
- Quotes for table-based facts (Vol. 118 Tables 1.1, 1.5, 1.8, 1.9; Vol. 131 Table 1.7) are null; figures were read from the table text.
- Welding-fume ELF magnetic fields, solar radiation and diesel exhaust left out (see each file's considered_not_included).
- No commit made.
