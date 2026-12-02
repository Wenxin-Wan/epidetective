# D3 summary: manufacturing batch

Agent D3-manufacturing, 2 December 2026. Eight job files in this folder. Prevalence `level` is null wherever band is `not_quantified` (the decision file asks for job or sector; coordinator to confirm null is acceptable).

| Job | Links | By type / tier |
|---|---|---|
| furniture-woodworker | 2 | exposure_sources T2: 2 (wood dust, formaldehyde); carpentry and joinery removed, cross-reference `see_job: carpenter-joiner` on task cut-edgeband; furniture and cabinet-making (Group 1) in iarc_notes, group confirmed in the Suppl. 7 text |
| shoe-leather-worker | 4 | exposure_sources T2: 2 (leather dust, benzene); task_specific T2: 1 (formaldehyde); task_specific T3: 1 (trichloroethylene) |
| textile-worker | 5 | iarc_occupation T1: 1; task_specific T2: 4 (formaldehyde, TCE, benzidine, mineral oils) |
| electronics-assembly | 4 | exposure_sources T2: 1 (TCE); T3: 2 (benzene, dichloromethane); task_specific T2: 1 (arsenic) |
| printer | 5 | iarc_occupation T1: 1; exposure_sources T2: 4 (1,2-DCP, dichloromethane, TCE, mineral oils) |
| chimney-sweep | 1 | iarc_occupation T1: soot |
| cleaner | 0 | no links; asbestos moved to considered_not_included; page shows the not-evaluated state |
| glass-ceramics-worker | 7 | iarc_occupation T1: 1; exposure_sources T2: 4 (silica, arsenic, lead, antimony); task_specific T2: 2 (cadmium, asbestos) |

## Decisions applied
- No proxies: IARC "Furniture and cabinet-making" (Group 1) and "Boot and shoe manufacture and repair" are not explorer agents, so they are in `iarc_notes`, not linked to wood dust or leather dust. Wood dust and leather dust are linked as exposure_sources.
- Only one sector-level prevalence figure with a band: furniture wood dust 59% (WOODEX, EU-25, 2000-03, "most"). All else not_quantified. WES overview gives only "any carcinogen" shares by sector (furniture 87.0%, leather 81.2%, printing 54.9%, textiles 35.2%, electronics 30.7%, apparel 10.0%, non-metallic minerals 78.7%, services to buildings 48.1%); recorded in `_about`, not as agent prevalence.

## Cleaner (strict)
No IARC-evaluated link and no good T1-T3 link. The one candidate, asbestos (dropped by coordinator, now in considered_not_included), from CAREX Canada (19,000 janitors, caretakers and building superintendents); no task, probably maintenance, may not fit office or home cleaners. Candidate to drop. Night shift (night cleaners): IARC Vol. 124 gives sector shares only; no cleaner prevalence source found, so no link. Considered: night shift, formaldehyde/disinfectants, ethylene oxide, chlorinated degreasers, acid mists, cleaning products as such (listed in file).

## Weakest links
- shoe / formaldehyde (low, "may occur" in tanning); shoe / TCE (low, shoemaker means are small); glass / antimony and cadmium (low, no levels); electronics / arsenic (low, industry named only); textile / TCE (low, 1970s US data, one Chinese mean from 28 samples).
- Electronics / benzene is T3 and indirect (leukaemia surveillance, 62 cases = 8.9% of cases; two of ten plants measured benzene below 10% of the limit).

## Not in the explorer, relevant to the jobs (for the owner)
- Furniture and cabinet-making, Group 1 (Suppl. 7; Vol. 100C): https://publications.iarc.who.int/download/Suppl7-163.pdf
- Boot and shoe manufacture and repair, Group 1 (Suppl. 7; text in Vol. 100C leather dust): https://publications.iarc.who.int/download/mono100C-13-new.pdf
- Polycyclic aromatic hydrocarbons (chimney sweeps, Chinese pottery, glass): Vol. 100F Table 1.1 https://publications.iarc.who.int/download/mono100F-21_new.pdf
- n-Hexane in Chinese printing and electronics (not IARC-classified, but a main neurotoxic hazard): https://pmc.ncbi.nlm.nih.gov/articles/PMC11371762/
- Cotton and organic dusts in textile work, refractory ceramic fibres: not IARC Group 1/2.

## Could not verify / caveats
- IARC group numbers for Suppl. 7 evaluations were taken from the explorer list or known text and not re-read (iarc_notes flag this). Vol. 100F benzene chapter was not located; benzene rests on Vol. 100C leather dust text plus Chinese papers.
- Vol. 65 final evaluation page was not in the extracted PDF; the weak-evidence quote is from its summary.
- WES overview gives no agent-by-sector tables; per-sector agent shares would need EU-OSHA data tables not reached.
- Furniture benzene (Chinese furniture factories) and electronics/textile night shift: no usable source found; left out. K-CAREX (Korean matrices incl. night shift) is a web tool and could not be queried.
- Chinese TCE review Table 3 column meaning (task-based vs full-shift) read from text; two means quoted for electronics and printing only. Chinese sources are all open-access Europe PMC full text; no official Chinese pages used.
- Quotes were taken from OCR/extracted text; check against the PDFs before publication.
