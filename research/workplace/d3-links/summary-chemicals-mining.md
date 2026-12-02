# D3 summary: chemicals-mining batch

Links by job (type / tier). All prevalence is `not_quantified` except the three mining jobs (sector-level WES figures, level "sector", n=158 for metal-ore and other mining/quarrying; WES had too few coal miners).

| Job | Links | Breakdown |
|---|---|---|
| rubber-worker | 10 | 1 iarc_occupation T1; 5 task_specific T2; 3 exposure_sources T2; 1 exposure_sources T3 |
| chemical-plant-operator | 16 | 1 T1 (isopropyl alcohol, strong-acid process); 2 task_specific T2; 13 exposure_sources T2 |
| plastics-composites-worker | 6 | 4 task_specific T2; 2 exposure_sources T2 |
| dye-pigment-worker | 10 | 3 T1 (textile industry 2B, auramine, magenta); 1 task_specific T2; 6 exposure_sources T2 |
| lab-technician | 5 | 5 task_specific T2 (strict rule below) |
| underground-miner | 6 | 1 T1 (haematite mining); 5 exposure_sources T2 |
| quarry-worker | 3 | 1 task_specific T2; 2 exposure_sources T2 |
| coal-miner | 3 | 1 task_specific T2; 2 exposure_sources T3 |

## Weakest links (confidence low)
Rubber: 4-aminobiphenyl, 2-MBT (rests on Working Group reasoning), trichloroethylene, 1,1,1-trichloroethane, formaldehyde, asbestos (T3). Chemical plant: BCME, benzidine, 2-NA, 4-ABP (historic). Plastics: dichloromethane, acrylonitrile, cadmium. Dye: 4-ABP. Lab: 4-chloro-o-toluidine, benzene, trichloroethylene. Mining: asbestos (all three), coal diesel and radon (single studies, Australia/Brazil).
Lab rule: included only where lab work is the leading WES circumstance or IARC corroborates; ethylene oxide, butadiene, arsenic, metals left out (see considered_not_included).

## iarc_notes
coal-miner: coal dust, Group 3, Vol 68 (not in explorer). No proxy link made.

## Agents that matter but are not in the explorer (for the owner)
- MOCA (Group 1), polyurethane curing: IARC Vol 100F ch. 9, https://publications.iarc.who.int/download/mono100F-9_new.pdf (chemical plant, plastics)
- Benzidine-based dyes (Group 1): IARC 100F ch. 8, mono100F-8_new.pdf (dye, textile)
- Epichlorohydrin, acrylamide, diethyl/dimethyl sulphate (2A): EU-OSHA WES sections 3.7.2-3.7.4 (chemical plant, lab)
- N-nitrosamines, PAHs, carbon black, talc in rubber: IARC 100F-36 sections 1.3.3-1.3.4, 2.4
- Styrene-7,8-oxide (2A): IARC Vol 121 (plastics composites)

## Could not verify
- Chinese official/peer-reviewed sources: only IARC-cited Chinese data (VCM plant, butadiene ~4 mg/m3, benzene industries, tin/gold/haematite mines) and the 2018 coal-workers paper; no current Chinese exposure surveys found.
- Acrylonitrile: only the Vol 136 Q&A read, not the full monograph.
- IARC benzene Table 1.3 values unreadable in text extraction (lab technicians listed only).
- CAREX formaldehyde plastics figure (16,000) read from extracted table; alignment inferred.
- WES figures are "probably exposed, any level" for sector aggregates; real exposure levels differ.
- Current use of strong-acid isopropanol process, benzene in rubber solvents: undocumented.
- Night shift work for process operators: no job-level source.
- Fetched files and scratch are in d3-links/work/ (dl/ holds untrusted downloads).
