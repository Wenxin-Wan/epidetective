# V1 source check, batch "manufacturing" (2 December 2026)

Reviewer: V1-manufacturing. Jobs: furniture-woodworker, shoe-leather-worker, textile-worker,
electronics-assembly, printer, chimney-sweep, cleaner, glass-ceramics-worker. All cited
sources opened and read in full text (IARC PDFs, EU-OSHA WES, CAREX Canada, PMC). Nothing was
unreachable. D3 files were read at their 12:00 versions: furniture-woodworker has 2 links
(the Carpentry and joinery link was removed by the author) and cleaner has 0 links.
Outputs: `verify/v1-<job>.json` (8 files).

## Counts (28 links + 2 iarc_notes)
| Verdict | Links | iarc_notes |
|---|---|---|
| supported | 18 | 1 |
| partly_supported | 9 | 1 |
| not_supported | 1 | 0 |
| source_unreachable | 0 | 0 |

By job (supported / partly / not): furniture 2/0/0; shoe-leather 2/1/1; textile 3/2/0;
electronics 1/3/0; printer 4/1/0; chimney-sweep 1/0/0; cleaner no links; glass-ceramics 5/2/0.

## Recommend dropping
- **shoe-leather-worker / Formaldehyde** (low confidence, not_supported): rests on one 1981
  sentence ("may also occur", tanning finishing) and CAREX EU headcounts (9000 footwear, 6000
  leather). The two quotes cited in D3 are about furniture and leather dust. Tanning/dyeing is not
  a shoe-worker task. Drop (or reduce to a sector headcount note).

## Recommend changing
Low-confidence links (decisions-d3 item 8), outcome of full-text check:
- shoe-leather-worker / TCE: confirmed as measured in Chinese footwear plants (29% of measurements)
  but at a low level (shoe-makers 2.2 mg/m3 task-based); remove "glue-related" and the adhesive task;
  keep low.
- textile-worker / TCE: confirmed (Vol. 48 and Vol. 106 full text); change period to
  mainly_past; keep low.
- electronics-assembly / Arsenic: confirmed only as a one-line sector statement (Vol. 100C 1.5.2);
  keep low, fix locator (1.5.2, not 1.4), type exposure_sources, task "semiconductor and electronics
  manufacturing", period past_and_current.
- glass-ceramics-worker / Antimony: confirmed and stronger than D3 shows (Vol. 58 1.3.3, batch-area
  air above 300 ug/m3); raise to medium and cite it.
- glass-ceramics-worker / Cadmium: colourant in glass confirmed; "glazes" and the glazing task are
  not supported by Vol. 58 (glass only); fix or add a ceramics source; keep low.

Other changes:
- electronics-assembly / Benzene (medium to low): only surveillance counts and benzene below 10% of
  the limit in 5 of 10 plants (D3 notes say 2); the "how" (benzene in cleaning solvents, thinners,
  glues) is not stated in any source. Reword or drop.
- electronics-assembly / Dichloromethane (medium to low): above the limit in one of ten plants, not
  "some"; use as board-cleaning solvent not stated. Fix en and zh.
- textile-worker / Formaldehyde: finishing confirmed; "sewing" and "finished fabric in garment work"
  only from a CAREX sector headcount; drop sewing.
- printer / Mineral oils: mist at presses confirmed (0.3-3 mg/m3 modern, 5-21 mg/m3 in 1947-62), but
  nothing shows these are untreated or mildly treated oils; add that caveat or drop.
- glass-ceramics-worker / Asbestos: the source says production workers were probably not the most
  exposed (construction and maintenance workers were); soften wording or move to
  considered_not_included.
- shoe-leather-worker iarc_note (Boot and shoe, Group 1): content matches Vol. 100C but the group
  is not shown in any source opened; cite the Suppl. 7 entry.
- Citation fixes with no change of verdict: textile T1 and glass T1 cite the industry description
  instead of the evaluation sections (Vol. 48 s.4.5; Vol. 58 s.4.4); printing-processes locator
  (Vol. 65 s.5.5); arsenic locator in glass (Vol. 100C 1.5.2); several Vol. 106 / Nie 2025 quotes
  are about other industries (footwear 29%, veneer panels) and should be replaced by the
  job-specific table rows; D3 electronics note cites PMC13738068 which is not in the sources list.

## Checks that passed
- Chinese text matches English in all 28 links and both iarc_notes (the same overstatements carry
  into both languages where noted above).
- All sector prevalence figures and `_about` WES numbers (87.0, 81.2, 35.2, 10.0, 30.7, 54.9, 78.7,
  48.1%) match the WES overview. Furniture wood dust 59% (WOODEX, level sector) confirmed.
- Furniture and cabinet-making (Group 1), Printing processes (2B), Textile manufacture (2B), Art
  glass/containers/pressed ware (2A), chimney sweeps (lung cancer, sufficient) all confirmed
  against the monograph evaluation text.

## Cleaner
No links; nothing to verify. The CAREX Canada asbestos figure behind the dropped entry is real
(19,000 janitors, caretakers and building superintendents) and CAREX Canada counts as a T2
source under schemas.md, so the drop is a coordinator decision, not a source failure.

## Unreachable
None.
