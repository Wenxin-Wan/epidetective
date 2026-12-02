# V2 summary: batch health-outdoor (blind re-derivation)

Jobs: firefighter, night-shift-nurse, radiology-staff, oncology-pharmacy-staff, healthcare-bloodborne,
farmer-pesticide, outdoor-worker, forestry-sawmill. Derivations were saved before d3-links were opened.
Files: `verify/v2-<job>.json`. D3 files untouched; nothing committed.

## Method limits
Sources came from PubMed abstracts and PMC full text (NCBI efetch, Europe PMC). IARC volume PDFs, CAREX Canada
profiles, EU-OSHA WES and the Vol 132/Vol 53 texts could not be opened for the derivation (IARC Vol 53 is a
scan; Vol 132 page has no evaluation text; CAREX solar page seen via search summary only, marked opened:false).
My tiers are therefore often T3 where D3 uses T2 (IARC/EU-OSHA exposure chapters). Tier gaps below are mostly
source-depth gaps, not disagreements. Not derived (no source found): firefighter asbestos/1,3-butadiene/silica/night
shift/solar; radiology P-32/radium; oncology drugs other than cyclophosphamide; farmer DDT/lindane/atrazine/alachlor/
arsenic/benzene.

## Counts
| job | my agents | D3 agents | agree | D3 extra (doubtful) | missing in D3 |
|---|---|---|---|---|---|
| firefighter | 5 | 10 | 5 | 5 | 0 |
| night-shift-nurse | 4 | 6 | 4 | 2 (1 would accept) | 0 |
| radiology-staff | 2 | 2 | 2 | 0 | 0 |
| oncology-pharmacy-staff | 1 | 7 | 1 | 6 | 0 |
| healthcare-bloodborne | 3 | 3 | 3 | 0 | 0 |
| farmer-pesticide | 6 | 13 | 6 | 7 | 0 |
| outdoor-worker | 1 | 2 | 1 | 1 | 0 |
| forestry-sawmill | 3 | 7 | 2 | 5 | 1 (Benzene, chainsaw) |

## Recommend dropping or changing
- oncology-pharmacy-staff: Melphalan, Chlorambucil, Busulfan, Etoposide, Thiotepa, Treosulfan. Support is an IARC Vol 124
  sentence naming drugs nurses handled in night-shift cohorts plus the NIOSH hazardous-drug list; neither measures exposure.
  Drop, or move to a note, unless a measurement study is added (T3 rule).
- night-shift-nurse: X- and gamma-radiation (D3 low confidence, no nurse-level source): drop or limit to named tasks.
- firefighter: Solar radiation (D3 low confidence): drop. Asbestos, silica, night shift, 1,3-butadiene: V1 must confirm
  against IARC Vol 132 Section 1.
- farmer-pesticide: Benzene (low confidence yet band "most") and Arsenic (low, legacy): drop or lower band. Solar and diesel
  "most" bands are sector-level (AWES), label as sector.
- outdoor-worker: Glyphosate (no outdoor-worker source); the solar "most" band is built from agriculture/construction sector
  figures marked verified:false.
- forestry-sawmill: Mineral oils (low confidence) drop; Arsenic "few" needs a figure.
- forestry-sawmill: ADD Benzene (chainsaw exhaust, Neri 2016, PMID 27614911, T3 task_specific, current).
- forestry-sawmill: diesel exhaust is not in D3 and is not supported (chipper study: no measurable BTEX, very low PAH).

## Type/tier notes
Night shift work: I coded iarc_occupation T1 (nurse cohorts), D3 exposure_sources T2: a modelling choice for the coordinator.
HBV/HCV in nurses: exposure_sources (WHO model across HCWs) rather than task_specific.

## Unreachable
www.ncbi.nlm.nih.gov (WebFetch) not allowed; PMC/eutils via curl worked. IARC Vol 53 text and Vol 132 evaluation text not readable.
