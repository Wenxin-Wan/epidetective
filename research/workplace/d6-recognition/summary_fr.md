# D6 recognition: France (agent D6c, 2026-12-02)

Context for patients, families, representatives and clinicians. Not legal advice. File: `recognition_fr.json` (schema D6, jurisdiction `fr`, en + zh). Raw INRS pages and the build script are in `work_fr/`.

## Key facts
- **Tableaux**: 28 régime général tableaux name a cancer (4, 6, 10 ter, 15 ter, 16 bis, 20, 20 bis, 20 ter, 25, 25 ter, 30, 30 bis, 30 ter, 36 bis, 37 ter, 43 bis, 44 bis, 45, 47, 52, 52 bis, 61 bis, 70 ter, 81, 85, 99, 101, 102). Each has cancers, délai de prise en charge, minimum exposure, limitative/indicative list, explorer agent ids, régime agricole equivalent, INRS URL. [verified on INRS]
- **New or recently changed (as shown by INRS)**: 25 ter (silica lung cancer, décret 3 Nov 2026), 30 ter (larynx and ovary, 2023), 102 (prostate, pesticides, 2022), 101 (kidney, TCE, 2021); 24 Sept 2026 updates to 15 ter, 16 bis, 30, 44 bis, 47, 52 (firefighting added to some lists). Not cross-checked on Légifrance.
- **Presumption**: disease in a tableau and conditions met means presumed occupational. **CRRMP**: condition unmet, or not in a tableau; for the latter at least 25 % incapacity (R.461-8) or death; no presumption, link must be shown; opinion binds the CPAM. [L.461-1 text verified via INRS, version of 1 Jan 2017]
- **Two-year limit** runs from the medical certificate first informing of a possible link (L.461-1). Délai de prise en charge: first medical finding must fall within the tableau period after exposure ended (L.461-2).
- **After recognition**: IPP below 10 % lump sum, from 10 % lifetime rente. [INRS]
- **SPP/SMPP**: free (100 %) follow-up for retirees and inactive people exposed to asbestos, silica, CMR agents, some radiation; apply to CPAM with état des lieux or attestation d'exposition. Pre-visit with occupational physician at end of exposure or before retirement. [INRS focus juridique 2023]
- **FIVA**: anyone with an asbestos disease from exposure in France, occupational or not, and families; free, no lawyer; 10-year limit from first certificate; 6-month decision; 2 months to challenge in cour d'appel. [verified on fiva.fr]

## Not verified (please check or decide)
- **Légifrance, ameli, service-public, eurogip, anses, andeva, fnath, HAS, code.travail.gouv.fr were not reachable** (bot block or not allowlisted; service-public redirects to service-public.gouv.fr). The brief said Légifrance and ameli were reachable; they were not. Statute text comes from INRS's reproduction (1 Jan 2017).
- **CPAM decision delay**: INRS (2017) says 3 months renewable once with implicit recognition; search summaries of the 2019 reform say 120 clear days. Current rule unverified.
- **Alinéa numbers**: owner asked for L.461-1 alinéas 6 and 7; in the INRS text the rules are the 3rd and 4th paragraphs. I describe the rules without numbers.
- **25 % rate**: threshold assessed on the foreseeable rate (Cass. 2e civ. 10 Apr 2025, summary only); a late-2026 summary hints at the post-consolidation rate. Not settled.
- Mid-career visit details, 40-year retention of the occupational health file, cerfa number (60-3950 recalled), online filing: unverified and flagged.
- Tableau 85 and 102 have no explorer agent (`agent: null`).

## Decisions for the owner
1. Accept INRS-only sourcing for the statute for now, or have a reviewer check Légifrance (L.461-1, R.461-8, R.461-9/10, D.461-23, L.4624-2-1) before launch.
2. Show the 25 ter tableau as new (very recent) with a "confirm with CPAM" line.
3. A French occupational physician should review this file (panel condition).
