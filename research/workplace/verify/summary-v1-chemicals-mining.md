# V1 source check: chemicals-mining batch

Verifier V1-chemicals-mining, 2 December 2026. Eight job files, 59 links, 1 `iarc_notes` entry (coal dust). Every cited source was re-downloaded and opened independently; quotes were machine-matched against extracted text and the WES tables read by hand. No D3 file was edited.

## Verdict counts
| Verdict | Links |
|---|---|
| supported | 44 |
| partly_supported | 15 |
| not_supported | 0 |
| source_unreachable | 0 (one publisher full text unreachable, see below) |

| Job | Links | supported | partly_supported |
|---|---|---|---|
| rubber-worker | 10 | 6 | 4 |
| chemical-plant-operator | 16 | 14 | 2 |
| plastics-composites-worker | 6 | 4 | 2 |
| dye-pigment-worker | 10 | 10 | 0 |
| lab-technician | 5 | 3 | 2 |
| underground-miner | 6 | 6 | 0 |
| coal-miner | 3 | 0 | 3 |
| quarry-worker | 3 | 1 | 2 |

`iarc_notes` (coal dust, Group 3, Vol 68, 1997): confirmed in the IARC List of Classifications; Chinese note matches.

Quote check: all IARC quotes in the D3 files are verbatim or differ only by page breaks and layout. WES quotes are composites of table rows; the numbers all match.

## Recommend dropping or changing (low-confidence links, decision 8)
Drop, unless the owner accepts a clearly labelled historical-only entry:
- rubber-worker, 4-aminobiphenyl: IARC says only "used in the past as a rubber antioxidant" and "No exposure measurements are available". Not T2.
- chemical-plant-operator, benzidine: cited CAREX table lists no chemical manufacturing (textiles, education, research, medical only); no quote in D3. Occurrence is documented only in 100F-7 Section 2 (US benzidine manufacturers), which is not cited.
- rubber-worker, trichloroethylene and 1,1,1-trichloroethane: only named as solvents quantified in Dutch plants (late 1980s); no values, no task link; the "glued or cleaned" how is not in the source. If kept: downgrade to T3 and reword.
- plastics-composites-worker, acrylonitrile: source covers polymer production, not moulding or lay-up. Belongs on chemical-plant-operator only.
- coal-miner, radon: abstract only (Brazilian single mine); full text unreachable. Drop, or reword to one mine.
- lab-technician, 4-chloro-o-toluidine: one IARC sentence ("research laboratories ... biological stain or colorimetry"), no period or data. Keep at low with period unknown, or drop.
- lab-technician, benzene: Table 1.3 does list "Laboratory technicians" under Refinery (CONCAWE, 1993-98) but the numbers cannot be read from the text extraction. Keep only if worded as refinery laboratory technicians, 1990s.

Change (keep link, fix text):
- chemical-plant-operator, dichloromethane: period should be mainly_past (data are 1980s-90s).
- rubber-worker, 2-MBT: say the link rests on an IARC Working Group judgement.
- plastics-composites-worker, dichloromethane: source is plastics and synthetic fibre manufacture (1980s-90s), not moulding; keep low, mainly_past.
- coal-miner, silica: drop "10,072 new silicosis cases among coal workers"; the paper's Table 1 figure is national silicosis, not coal workers.
- coal-miner, diesel: supported only by an Australian method study (2015) that sampled diesel particulate in nine underground coal mines; reword or drop (no Chinese data).
- quarry-worker, diesel: IARC does not mention quarries; the link stands on the WES sector figure. Quarry asbestos: "Some rock contains asbestos" is not in the source; reword to the WES sector tick or drop.

## Other findings
- Mining sector figures (97.1% RCS, 97.5% DEE, 13.1% arsenic, 8.6% asbestos) are correctly copied. The WES group "metal ores or other mining and quarrying" has n=158 = 39 metal ore + 119 other mining and quarrying, so about three quarters are quarrying workers. The underground-miner page must show the sector label and not imply underground work. The figures suit quarry-worker better.
- Minor locator fixes: rubber benzene second source is Section 2 intro and 2.2.3, not 1.4. Vol 48 (textile) is a scanned PDF with OCR typos; the dye-worker evidence (1970s US and UK) argues for mainly_past.
- dye-pigment-worker auramine "how" says dye intermediates; IARC names other process chemicals and only lists benzidine/naphthylamines as co-located chemicals.
- All Chinese `how` texts match the English.

## Unreachable
- Radon in a Brazilian underground coal mine (Radiat Environ Biophys 2006, doi 10.1007/s00411-006-0046-3): publisher and DOI blocked by the proxy; abstract read via Europe PMC.
- PMC pages sit behind a bot challenge; PMC4487601 was read through NCBI efetch, PMC6266950 through the PMC page text.
- Not independently checked: Chinese-source figures quoted inside IARC volumes beyond those listed above; the o-toluidine plant measurement of 25-28.6 mg/m3 in the chemical-plant note.
