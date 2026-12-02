# D5a summary: exposure limits, EU and US (2 December 2026)

Written by the coordinator from agent D5a's report (the agent's file writes were refused).

## Sources and status
- **EU, 42 rows, all `verified: true`**, read from the EU Publications Office (Cellar) legal
  texts: consolidated Directive 2004/37/EC version 02004L0037-20240408 (includes 2024/869),
  Directive (EU) 2026/2450 (no consolidated text yet; rows taken from the amending act),
  Directive 2009/148/EC as replaced by 2023/2668 (asbestos), Directive (EU) 2024/869 (lead).
  The version used is recorded in each row's `legal_source`. EUR-Lex and ECHA were not
  reachable (bot challenge / WAF).
- **US, 48 rows, all `verified: true`**: 29 CFR 1910 and 1926 on eCFR (read 2026-11-15) and
  all 647 NIOSH Pocket Guide entries. ACGIH TLVs are not recorded anywhere.

## Which explorer agents have a limit
Many of the 68 "Occupational" explorer entries are industries or occupations, so no
substance limit can exist for them.
- **EU binding limit + OSHA PEL + NIOSH REL or Ca:** asbestos, 1,3-butadiene,
  acrylonitrile, beryllium, cadmium, chromium(VI), ethylene oxide, formaldehyde, hydrazine,
  nickel compounds, crystalline silica, trichloroethylene, vinyl chloride, o-toluidine,
  N,N-dimethylformamide; also benzene, arsenic and inorganic lead (filed as Environmental in
  the explorer).
- **EU limit, no OSHA PEL:** wood dust (hardwood only), diesel engine exhaust.
- **OSHA PEL / NIOSH, no EU Annex III value:** dichloromethane, tetrachloroethylene, styrene,
  1,1,1-trichloroethane, 1,2-dichloropropane, pentachlorophenol, antimony compounds,
  sulfuric acid mist, benzyl chloride, coal-tar pitch volatiles, coke oven emissions (OSHA
  only).
- **NIOSH Ca only, no OSHA number:** 4-aminobiphenyl, 2-naphthylamine, benzidine,
  bis(chloromethyl) ether and chloromethyl methyl ether (1910.1003 regulates without a PEL).
- **EU Annex I listing only (no value):** auramine production, isopropyl alcohol manufacture
  (strong-acid process), welding fumes (new item 9, 2026). Coke production has no own Annex I
  entry (see item 2 and the 2026 PAH limit).
- **None found:** 2-mercaptobenzothiazole, 4-chloro-o-toluidine, sulfur mustard, leather
  dust, mineral oils, creosotes, shale oils, bitumens, industry and occupation entries.
- **Substance differs from the explorer agent (left unmapped, see `related_agents`):**
  cobalt, mineral oil mist, asphalt fumes, PAH mixtures. Partial matches flagged
  `explorer_match: partial`: hardwood dust → wood dust, sulfuric acid → strong-inorganic-acid
  mists, antimony compounds → trivalent antimony, benzyl chloride → α-chlorinated toluenes,
  coal-tar pitch volatiles → coal-tar pitch. Radiation is regulated under other regimes
  (Euratom 2013/59, US NRC 10 CFR 20) and not covered here.

## Notes for comparing limits (for the page captions)
- **Legal force:** EU limits are binding minimums that member states may tighten. OSHA PELs
  are enforceable but mostly date from 1971. NIOSH RELs are recommendations; "Ca" means NIOSH
  treats the agent as a potential occupational carcinogen and recommends the lowest feasible
  exposure.
- **Averaging:** EU values are 8-hour TWAs, with 15-minute STELs where set; OSHA also uses
  ceilings and Z-2 peaks; NIOSH uses up to 10-hour TWAs and short or 2-hour ceilings.
- **Fractions:** inhalable and respirable values are not interchangeable (EU silica 0.1 mg/m³
  respirable vs OSHA 0.05 mg/m³).
- **Units:** source units kept; EU mg/m³ at 20 °C and 101.3 kPa.
- **Notations:** a skin notation means the air limit does not cover uptake through the skin;
  EU sensitisation notations have no OSHA counterpart.
- **Hazard vs risk:** for most carcinogens a limit is a legal ceiling, not a no-risk level.
- **US sector exceptions:** old Z-2 values apply only where the newer standard is stayed or
  excepted.

## What changed 2024–2026
- EU: benzene 0.66 mg/m³ (from 5 April 2026), acrylonitrile 1 mg/m³ (from 5 April 2026) and
  nickel (from 18 January 2025) under 2022/431; transitional values ended for chromium(VI)
  (17 January 2025), formaldehyde (11 July 2024) and beryllium (11 July 2026); cadmium's runs
  to 11 July 2027; diesel exhaust limit applies to underground mining and tunnelling from
  21 February 2026; asbestos 0.01 f/cm³ (from 0.1; electron microscopy or 0.002 f/cm³ from
  21 December 2029); lead 0.03 mg/m³ inhalable with blood-lead limits 30 µg/100 ml until
  31 December 2028 and 15 µg/100 ml from 1 January 2029.
- EU Directive (EU) 2026/2450 (OJ 30 October 2026; in force 19 November 2026; transposition by
  20 November 2028): PAH mixtures as benzo[a]pyrene 0.00007 mg/m³ (skin; 0.00014 until
  20 November 2033 in listed sectors), cobalt 0.01 mg/m³ inhalable / 0.0025 respirable
  (sensitisation; transitional 0.02 / 0.0042 until 20 November 2032), 1,4-dioxane 7.3 mg/m³
  (STEL 73; BLV 45 mg HEAA/g creatinine), isoprene 8.5 mg/m³, welding fumes added to Annex I.
- US: no new federal carcinogen PEL found; the respirable crystalline silica standard is in
  force. State-plan and MSHA limits not checked.

## Corrections made during verification
Vinyl chloride is 2.6 mg/m³ (1 ppm), not the value first recalled from memory; N,N-
dimethylformamide does have an EU binding limit (15 mg/m³, STEL 30, skin); lead sits in
Annex III of 2004/37/EC (non-threshold reprotoxic substance).
