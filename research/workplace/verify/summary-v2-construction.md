# V2 blind re-derivation, batch "construction"

Jobs: painter, roofer, asbestos-demolition, stone-worker, construction-labourer, electrician, plumber-pipefitter, carpenter-joiner, road-paver. Files: `v2-<job>.json`. Derivations were saved before `d3-links/` was opened.

Sources I opened: IARC Vols 25, 80, 87, 98, 100C, 100D, 100F, 103, 105, 118 (PDFs from publications.iarc.who.int), CAREX Canada profiles (asbestos, silica, solar UV, wood dust), Europe PMC full text (Georgia stone-fabrication study; Italian mesothelioma register by job). EU-OSHA WES/AWES figures were not opened, so D3 prevalence bands were not re-derived.

## Counts (derived by me / missing in D3 / extra in D3 / type-tier notes)
| job | derived | missing in D3 | extra in D3 | type/tier |
|---|---|---|---|---|
| painter | 10 | 2 (marginal) | 3 | 2 |
| roofer | 6 | 0 | 2 | 2 |
| asbestos-demolition | 4 | 0 | 3 | 2 |
| stone-worker | 1 | 0 | 0 | 1 (agree) |
| construction-labourer | 5 | 0 | 4 | 1 |
| electrician | 2 | 1 (policy) | 3 | 0 |
| plumber-pipefitter | 3 | 0 | 2 | 1 |
| carpenter-joiner | 4 | 0 | 4 | 0 |
| road-paver | 5 | 1 (handled in iarc_notes) | 1 | 1 |

Every agent I derived with confidence medium or high is present in D3. D3 is a superset except for the items below.

## Recommend dropping or downgrading (D3 links I could not support)
- Lead compounds, inorganic: roofer, construction-labourer, electrician, road-paver (EU WES sector figure only; no source names the job). Drop. Also asbestos-demolition lead is fine (bridge deleading data in Vol 87).
- Welding fumes: plumber-pipefitter (Vol 118 says welding frequency in plumbers is unclear and excludes them; drop or low/not_quantified), construction-labourer (list wording only).
- Polychlorinated biphenyls: electrician (IARC names transformer repair, not electricians) drop; asbestos-demolition keep only low (Vol 107 not opened by me).
- Solar radiation: painter (interior work; band "most" is a sector figure), carpenter-joiner (D3 notes workshop carpenters have none), roofer (sector only, keep low). Drop for painter and carpenter.
- Formaldehyde: painter (Table 1.1 only) drop.
- Silica band "most" for painter, roofer, electrician, carpenter-joiner is the construction-sector WES figure; set not_quantified. Electrician silica link itself is unsupported by IARC/CAREX job rankings (drop or low).
- Pentachlorophenol: carpenter-joiner (one 1986 study in furniture joiners) drop.
- Creosotes: construction-labourer (CAREX list wording only) drop or low.
- Lead for plumber-pipefitter: supported by CAREX Canada but period/confidence too strong; suggest mainly_past, medium.

## Agents I found that D3 lacks
- electrician: ELF magnetic fields (IARC Vol 80: 0.2-18.48 uT). D3 excluded on purpose (decision 4); owner decision.
- painter: cadmium pigments and coal-tar paints (Vol 98 has measurements, low levels or niche); optional.
- road-paver: straight-run bitumen paving evaluation (2B) has no explorer entry; D3 keeps it in iarc_notes. Agree.

## Type/tier
Where I wrote T3 initially it was for measurements that sit inside IARC Monographs; under the schema rule these are T2, so D3's T2 is right. No real tier disagreement found.

## Unreachable
NCBI Bookshelf was unreachable (used publications.iarc.who.int instead). Nothing else.
