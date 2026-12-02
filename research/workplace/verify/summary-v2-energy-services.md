# V2 summary: energy-services batch (blind re-derivation)

Agent: V2-energy-services. Date: 2026-12-02. Jobs: oil-refinery-worker, fuel-handler, radiation-worker,
driver, car-mechanic, hairdresser, beautician, dry-cleaner, cook-chef. Files: `verify/v2-<job>.json`.
Method: derived from `d2-jobs/jobs.json` and `explorer_agents.json`; sources opened (IARC PDFs read as
text, Europe PMC full text or abstracts); derivation saved first; D3 opened afterwards. The WES overview
PDF (EU-OSHA) was opened afterwards to check D3 claims that rest on it. No D3 file edited, nothing committed.

## Counts
| Job | V2 derived | D3 links | Agreed | In D3 not in V2 (doubtful) | In V2 not in D3 | Type/tier notes |
|---|---|---|---|---|---|---|
| oil-refinery-worker | 11 | 7 | 7 | 1 (mineral oils, shared weak link) | 2 low (arsenic, dichloromethane; JEM only) | 2 minor type |
| fuel-handler | 4 | 3 | 3 | 0 | 0 (lead withdrawn) | 1 period |
| radiation-worker | 4 | 4 | 4 | 0 | 0 | 0 |
| driver | 3 | 4 | 2 | 2 (night shift work; benzene weak) | 0 | 1 |
| car-mechanic | 10 | 11 | 9 | 1 (tetrachloroethylene) | 0 (benzene omitted by V2, D3 right) | 1 period |
| hairdresser | 2 | 2 | 2 | 0 | 0 | 1 minor |
| beautician | 2 | 2 | 2 | 0 | 0 | 2 minor |
| dry-cleaner | 4 | 5 | 4 | 1 (benzene) | 0 | 1 period |
| cook-chef | 2 | 2 | 2 | 0 | 0 | 2 minor type |

Overall: no disagreement on any T1 link; no tier disagreement above minor. No link I would call
unsupported outright.

## Links I recommend dropping or changing
1. driver, Night shift work: sector-level statement only (IARC Q&A: transportation sector). Drop for v1, or keep only
   with a job-level source (EWCS/Eurostat) added; D3 already says one is needed.
2. dry-cleaner, Benzene: inferred from solvent type; Vol. 63 found no benzene in French spotting agents; no
   measurement. Drop, or change period to mainly_past and keep low.
3. dry-cleaner, Tetrachloroethylene: prevalence band 'most' comes from share of businesses using the solvent, not
   of workers. Change band to not_quantified (basis text keeps the business figure).
4. car-mechanic, Tetrachloroethylene: product-use only, no exposure data. Downgrade to considered_not_included or
   keep at low with 'products can contain' wording.
5. oil-refinery-worker, Mineral oils: table listing only (Vol. 45 Table 5), no data; low already. Keep low or drop.
6. driver, Benzene: supported but weak outside tanker work; consider task_specific for tanker drivers and a
   plain 'low-level traffic exposure' wording for the rest.
7. car-mechanic, Asbestos period: I read it as mainly_past (Vol. 100C data), D3 says past_and_current; fine if the
   how-sentence says exposure now comes from old vehicles and non-compliant parts.
8. beautician, Formaldehyde: the nail-technician paper D3 can cite (Johannesburg, 2023) did not measure
   formaldehyde; only the mixed-salon Gonabad study did. Keep low and the 'owner decides' note.

## Possible additions (low priority)
- oil-refinery-worker: Arsenic and Dichloromethane (Vol. 138 Table 1.10, petroleum-manufacturing column, JEM
  listings only). D3's rule 'no data, no link' is consistent; list dichloromethane under considered_not_included
  for completeness.

## Open issues (not links)
- cook-chef: coal and biomass emissions in commercial or rural Chinese kitchens remain without a source.
- Chinese-language sources (national exposure surveys) were not searched in this pass.

## Unreachable
None. Europe PMC full text was missing for PMC6163743 (abstract used); other sources opened fully. The
EU-OSHA WES overview and IARC PDFs were reachable. A few proxy refusals appeared for unrelated hosts (hse.gov.uk,
legislation.gov.uk, ncbi.nlm.nih.gov); not needed.
