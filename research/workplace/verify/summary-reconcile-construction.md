# Reconciliation summary: construction batch

Reconciler, 2 Dec 2026. Jobs: painter, roofer, asbestos-demolition, stone-worker, construction-labourer, electrician, plumber-pipefitter, carpenter-joiner, road-paver. Edited: `d3-links/<job>.json` (structure kept, including the object form of `job`). Written: `verify/reconcile-<job>.json`, `verify/candidates-construction.md`. Nothing committed.

## Counts by action (55 items: 54 existing links plus 1 addition)
- keep: 12
- fix: 31
- drop: 11
- add: 1 (pending V1)

Links remaining in the D3 files: 10 + 6 + 5 + 1 + 7 + 1 + 4 + 5 + 5 = 44 (painter 10 includes the addition).

| Job | keep | fix | drop | add |
|---|---|---|---|---|
| painter | 3 | 6 | 2 (Formaldehyde, Solar radiation) | 1 (Coal-tar pitch) |
| roofer | 2 | 4 | 1 (Solar radiation) | 0 |
| asbestos-demolition | 2 | 3 | 1 (Chromium(VI)) | 0 |
| stone-worker | 0 | 1 | 0 | 0 |
| construction-labourer | 1 | 6 | 2 (Wood dust, Lead) | 0 |
| electrician | 0 | 1 | 3 (Silica, Lead, PCBs) | 0 |
| plumber-pipefitter | 1 | 3 | 0 | 0 |
| carpenter-joiner | 2 | 3 | 2 (Pentachlorophenol, Solar radiation) | 0 |
| road-paver | 1 | 4 | 0 | 0 |

## What drove the changes
- Drops (rule 1): every drop is a link where V1 gave occurs = "partly" and V2 listed it as doubtful, or (labourer Wood dust) no source names labourers. Dropped links sit in `considered_not_included` with the reason. No V1 verdict was `not_supported`.
- Links V2 doubted but V1 rated occurs = "yes" were kept (rule 1 needs both): roofer Lead, labourer Welding fumes and Creosotes, plumber Welding fumes, carpenter Formaldehyde and Silica, road-paver Lead, asbestos-demolition PCBs. Where V1 or V2 gave a correction, it was applied (reworded `how`, lower confidence).
- Bands: all AWES-only bands became `not_quantified`. WES construction-sector bands stayed only for core exposed groups: silica (labourer, plumber, asbestos-demolition), asbestos (labourer, electrician, plumber, carpenter; named by CAREX Canada), lead (plumber). Others became `not_quantified`. Every `not_quantified` prevalence now has `level: null`. The carpenter wood dust bands (WOODEX, an IARC table figure) were left as they are.
- Concrete corrections applied: painter asbestos locator (Williams 2007a, Section 1.5), painter Cr(VI) quote, painter TCE rescoped to industrial painting, roofer asbestos/silica/diesel `how` reworded to what IARC states (with type changed to exposure_sources for asbestos and silica, as V2 proposed), asbestos-demolition lead narrowed to paint stripping (zh aligned), PCB wording, stone-worker irrelevant CAREX Europe source removed, labourer solar/welding/creosote wording, plumber lead (confidence medium) and welding (confidence low, two non-supporting sources removed), carpenter formaldehyde (varnish wording, low), road-paver lead period and solar wording.
- Plumber lead: V2 proposed mainly_past; not adopted because WES Table 46 (2022-23) lists plumbing work as a current lead circumstance.

## Additions
- painter: Coal-tar pitch (T2, low, mainly_past, `added_from_v2`, pending V1). Source: IARC Vol. 98 Section 1.4.1, Korean shipyard painters using coal-tar paints. Needs its own V1 check before publication.

## Open questions for the owner
1. Asbestos-demolition silica keeps the "most" construction-sector band on the judgement that demolition is a core silica-exposed task (IARC Tables 1.2 and 1.3). Confirm, or set to not_quantified.
2. Asbestos "few" (WES civil engineering, 6.7%) is kept for labourer, electrician, plumber and carpenter because CAREX Canada names them; the figure is for civil engineering, not their own sub-sector. Confirm that reading of the core-group rule.
3. Roofer and road-paver coal-tar pitch remain T1 (IARC evaluated coal-tar pitch "as encountered in paving and roofing"); V1 asked for a policy check.
4. Electrician ELF magnetic fields stay out (decision 4); V2's occupational measurements are in `candidates-construction.md`.
5. The AWES figures remain unchecked. If someone opens the Safe Work Australia construction-industry report, the bands for solar radiation, diesel exhaust, benzene and formaldehyde could be restored with that report as the source.
6. Items emptied of `tasks` (roofer asbestos, silica, diesel; asbestos-demolition lead; plumber lead) rely on the `how` sentence only; the page should cope with an empty task list.
