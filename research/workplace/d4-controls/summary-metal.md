# D4 summary, batch "metal" (2 December 2026, agent D4-metal)

Files: welder, foundry-worker, machinist, aluminium-smelter, coke-steel-worker, electroplater, battery-worker, shipyard-worker (`<job>.json`). Every D3 task has an item (5 to 7 per job, 44 in all); every D3 agent is named in at least one item. Items use `"for": {"agent": null, "agents": [...], "task": id, "task_en", "task_zh"}` per decisions-d4.md. Each job has `top3`, `rights` (eu/us/cn), `link_outs` (with `url_checked`), `sources`, `notes`. Build scripts and downloaded texts: `work/metal/` (not for publication). Chinese text is a draft for native review. Not committed.

## What is well sourced (read in full or in the relevant paragraphs)
- OSHA text from eCFR: 1910.1026 (Cr VI), 1915.1026, 1910.1025 (lead), 1910.1027 (cadmium incl. SECAL table), 1910.1029 (coke oven emissions, the best-covered job), 1910.1053 (silica), 1915.1001 (asbestos, shipyards), 1915.51 (welding ventilation), 1910.134, 1910.1200.
- Directive 2004/37/EC original 2004 text via publications.europa.eu (Art. 2, 4, 5, 11, 14, Annex I); later amendments (limit values, added Annex I items) not read. EU rights lines say the Directive covers the carcinogens and processes it lists, not every IARC agent. Annex I in the original names coal soot/tar/pitch PAH work (aluminium, coke).
- China: NHC Order No. 5 (工作场所职业卫生管理规定, in force 1 Feb 2021) read on gov.cn: arts. 10, 12, 16, 17, 18, 20, 27, 30, 31 cited. The 职业病防治法 itself was NOT read; cited without articles, `verified: false`.
- NIOSH pages: hierarchy of controls, welding LEV engineering-controls entry (2-60 to 3-13 mg/m3), silica, lead prevention.

## Not verified or thin
- Unreachable from this session: osha.gov, HSE, stopcarcinogensatwork.eu, ncbi, ECHA page body. Hence: chrome plating substitution (OSHA FS-3648, ECHA trivalent chromium) and "Cr(VI)-free welding products" (Roadmap) are search-result claims, marked `verified: false`; HSE WL3 and COSHH essentials links `url_checked: false`; OSHA Metalworking Fluids manual and NIOSH 98-102 PDF not read.
- Machinist is the weakest file: metalworking-fluid controls rest on the US respirator standard order of controls and the EU substitution duty only.
- Aluminium smelter, foundry binders, steelmaking, pickling, anodising, nickel plating: no task-specific control source found; items are flagged `verified: false` with `basis` saying so. 21 of 44 items are fully verified; the rest carry a flag.
- E-waste controls (no burning, skin contact) are inferred from the findings of two measurement-study abstracts (D3 sources).
- Substitution examples: welder 2 (one unverified), foundry 1 (principle only, from stone countertops), machinist 2, electroplater 1 (unverified); none for aluminium, coke-steel, battery, shipyard (nothing sourced).

## Scope notes carried into `rights`
- 1910.1026 is general industry; shipyards are 1915.1026, construction 1926.1126. Shipyard rights say so.
- 1910.1029 covers coke ovens only, not steelmaking, rolling or pickling.
- No OSHA standard specific to aluminium smelting; informal e-waste dismantling and PCBs are outside the lead and cadmium standards.
- Welding fume and nickel: no job-specific OSHA limit read.

## For the coordinator
- Respirator-note wording ("right type, fitted, trained; a dust mask does not stop vapours") is repeated in every item.
- Items for low-confidence D3 links (benzene, trichloroethylene for welders; asbestos in smelter and coke; cadmium/lead in foundry; arsenic in battery and shipyard) are included and flagged; prune if V1 drops the links.
- Foundry: benzo[a]pyrene (not in explorer) and cobalt (iarc_notes) get no controls.
