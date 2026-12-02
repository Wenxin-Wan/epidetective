# V2 blind re-derivation: manufacturing batch

Jobs: furniture-woodworker, shoe-leather-worker, textile-worker, electronics-assembly, printer, chimney-sweep, cleaner, glass-ceramics-worker. Each derivation was saved before the matching D3 file was opened. Sources were IARC PDFs (Vols. 48, 58, 65, 87, 98, 100C, 100F, 106, 110) and CAREX Canada profiles. Vol. 106 was read from a copy outside the usual download URL; its link in the V2 files is the monographs.iarc.who.int path, not opened under that URL.

## Result
D3 is conservative and I found no link in D3 that V2 would drop outright. The one exception is shoe-leather TCE (T3, low), which I could not support; V1 should check the cited study. Differences are mostly agents V2 would add and tier/type labels.

| Job | V2 derived | In both | Missing in D3 | Extra in D3 | Type/tier notes |
|---|---|---|---|---|---|
| furniture-woodworker | 5 | 2 | Benzene, Dichloromethane (stripping); Painter borderline | 0 | Wood dust: T1 iarc_occupation vs D3 T2 |
| shoe-leather-worker | 5 | 3 | Dichloromethane (historical) | TCE (T3) unverified | Leather dust: T1 vs D3 T2 |
| textile-worker | 5 | 5 | 0 | 0 | Type labels only |
| electronics-assembly | 6 | 4 | Lead (soldering); Cadmium optional | 0 | Benzene, DCM: T2 vs D3 T3 |
| printer | 9 | 5 | Tetrachloroethylene, Lead (past), Benzene and Chromium(VI) optional | 0 | Type labels |
| chimney-sweep | 2 | 1 | Arsenic (no change recommended) | 0 | Agrees |
| cleaner | 1 | 0 | Asbestos (CAREX Canada janitors; owner decision) | 0 | None |
| glass-ceramics-worker | 7 | 6 | Formaldehyde (minor; no change) | 0 | Asbestos kept: Vol. 58 supports it |

## Recommended changes
1. Re-tier or re-type Wood dust (furniture-woodworker) and Leather dust (shoe-leather-worker) as T1 iarc_occupation, or document why the occupation evaluation stays in iarc_notes only.
2. Add Benzene (furniture, low) and Lead soldering (electronics, low), both from IARC monograph tables D3 had not read or had discounted.
3. Add Tetrachloroethylene and Lead (past) for printers, and Dichloromethane for furniture stripping and footwear, as low-confidence task links.
4. Electronics Benzene and Dichloromethane: T3 is acceptable but T2 is arguable (Vol. 100F Table 1.4, Vol. 110).
5. Shoe-leather Trichloroethylene (T3, low): V1 to confirm or drop.

## Unreachable or not done
- Night shift work for cleaners, textile, electronics, printing: no job-specific prevalence source found; not derived. A search surfaced French Insee data (cleaners among night workers) via Eurofound but I did not open it.
- Chimney sweep asbestos and solar radiation: no source found.
- Prevalence, period and Chinese text were not part of V2 and were not checked.
