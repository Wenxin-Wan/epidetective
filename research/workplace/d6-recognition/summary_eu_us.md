# D6 recognition: EU and US (agent D6a, 2026-12-02)

Context for patients and families. Not legal advice. Files: `recognition_eu.json`, `recognition_us.json`.

## Key facts
**EU**
- Recognition and compensation are national. The EU only publishes a Recommendation (not binding): the European schedule of occupational diseases, Recommendation (EU) 2022/2337, replaced on 18 Dec 2025 by Recommendation (EU) 2025/2609 (published 22 Dec 2025). [verified on EU-OSHA page]
- Annex I: 109 diseases Member States "should" introduce into national law. Annex II: suspected diseases for notification, which may later move to Annex I. [verified, EU-OSHA]
- Cancers verified in the schedule: asbestos-related lung cancer and mesothelioma (Annex I), laryngeal cancer (moved Annex II to I in 2025), ovarian cancer (Annex I, 2025), colon, rectal and stomach cancer caused by asbestos (Annex II, 2025). [EU-OSHA]
- Member States are invited to report measures on these asbestos diseases by 31 Dec 2026. [EU-OSHA]
- Directory of national bodies for FR, DE, IT, ES, NL (x2), BE, PL, SE, with asbestos funds (FIVA, Fedris/AFA, IAS) in the JSON.

**US**
- No single system: state workers' compensation for most claims (latency and state time limits are the main hurdles); federal programmes for specific groups.
- EEOICPA (DOL): Part B $150,000 for radiation cancer or 22 specified cancers for Special Exposure Cohort members; Part E up to $250,000. [verified, DOL brochure]
- WTC Health Program: cancer categories and minimum latency. [verified, CDC page]
- RECA (DOJ): lapsed June 2024, reauthorised and expanded by Pub. L. 119-21 (4 July 2025); filing until 31 Dec 2027, fund to 31 Dec 2028; payments $25,000-$100,000. [search summaries; DOL page confirms an "Extension and Expansion" notice]
- Firefighter presumptions: state laws; IAFF counts about 15 states with broad presumptions (Oct 2026 Oregon memo), older counts 33-42 use wider definitions.
- VA PACT Act presumptives: includes brain, kidney, lymphoma, melanoma, pancreatic, respiratory and reproductive cancers (burn pit list); live list must be checked.

## What changed 2024-2026
- Jun 2024: RECA expired. Jul 2025: reauthorised and expanded (more downwind areas, uranium workers to 1990, new $100,000 top payment). A 2026 bill for further expansion is only proposed.
- Dec 2025: EU asbestos update (above); Commission replaced 2022/2337 (it also corrected typos).
- 2022 EU update added COVID-19 (not a cancer item).
- EEOICPA: new SEC class (Savannah River Site 1991-1993) noted on DOL page; procedure manual v10.1.

## Could not verify
- EUR-Lex, EUROGIP, Commission, DOJ, VA, IAFF and eCFR pages could not be opened (bot challenge or proxy block). EU-level facts rest on EU-OSHA; RECA, VA and firefighter items rest on search summaries (`verified:false`).
- Full Annex I cancer list of the 2022/2025 text was not read. Entries for benzene, vinyl chloride, arsenic, chromium, nickel, aromatic amines, wood and leather dust, tars/pitch, ionising radiation are recalled from the schedule and flagged unverified. Whether diesel exhaust, formaldehyde, silica or night work are listed is unknown.
- Conflict: one snippet placed colon/rectal/stomach in Annex I; EU-OSHA and the official recital say Annex II. EU-OSHA used.
- National directory URLs (all 10) were not opened; IAS URL especially uncertain. National deadlines not collected.
- Full list of 22 EEOICPA specified cancers; exact RECA eligibility areas; state workers' compensation time limits; LHWCA deadlines; VA full list; a working DOL URL for the state agency list.
- `covers` is English only in the JSON (schema has a plain string); `covers_zh` provided for US only where translated, otherwise null.
