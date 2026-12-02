# D6 recognition: EU and US (agent D6a, updated 2026-12-02)

Context for patients and families. Not legal advice. Files: `recognition_eu.json`, `recognition_us.json`.

## Key facts
**EU**
- Recognition and compensation are national. The EU publishes only a non-binding Recommendation: the European schedule of occupational diseases. Recommendation (EU) 2022/2337 was replaced by Recommendation (EU) 2025/2609 (adopted 18 Dec 2025, OJ 22 Dec 2025). [text read in full via Cellar]
- Annex I: 109 diseases Member States should recognise (EU-OSHA); Annex II: suspected diseases for notification.
- Cancers named in the text: asbestos mesothelioma (301.22), lung cancer (308), bronchial cancer complicating asbestosis (302), larynx (311, moved from Annex II in 2025), ovary (312, new); colon, rectum, stomach (Annex II 2.309-2.311, new). Also cancers of the upper respiratory tract from wood dust (305.01), skin cancers from soot, tar, bitumen, pitch, anthracene, mineral oils (201), and Annex II 2.303 broncho-pulmonary cancers from the same group.
- Agent-only entries (cancer sites not named): arsenic, beryllium, cadmium, chromium, nickel, formaldehyde, benzene, aromatic amines, ionising radiation (508); Annex II: silicium oxide (2.160), PAHs (2.170). Not named at all: vinyl chloride (maybe within class 117), diesel exhaust, welding fumes, UV, night work.
- Member States are invited to report measures on the asbestos diseases by 31 Dec 2026 (EU-OSHA).
- Directory of national bodies (DE, IT, ES, NL, BE, PL, SE; France link only to FIVA and INRS).

**US**
- No single system: state workers' compensation for most claims (long latency and state time limits are the hurdles); federal programmes for special groups.
- RECA (DOJ page updated 1 Dec 2026): reauthorised by Pub. L. 119-21 (4 July 2025); four categories (downwinders, onsite participants, uranium workers 1942-1990, Manhattan Project waste); $100,000 lump sum (Manhattan waste $50,000 / $25,000); no causation proof; claims by 31 Dec 2027; revised regulations expected in 2026. [verified]
- VA PACT Act: burn-pit presumptive cancers (brain, GI, head, neck, kidney, lymphoma, melanoma, pancreatic, reproductive, respiratory); radiation cleanup locations. [verified on va.gov]
- EEOICPA Part B $150,000 (22 specified cancers for SEC members), Part E up to $250,000. [verified, DOL brochure]
- WTC Health Program cancer categories with minimum latency. [verified, CDC]
- Firefighter presumptions: state laws; IAFF counts about 15 broad states (snippet, not verified).

## What changed 2024-2026
- RECA lapsed June 2024; reauthorised and expanded July 2025 (more areas, uranium workers to 1990, new Manhattan waste category, $100,000 payments).
- EU asbestos update, Dec 2025 (above), also fixing two typos (302, 2.108).
- France FIVA: online portal "FIVA Demandeur" from 25 June 2026 (fiva.fr). Belgium AFA new site asbestfonds.be, Feb 2026 (search result).

## Could not verify
- National bodies: only fiva.fr and inrs.fr opened. Other hosts are outside the session allowlist (HTTP 000) or blocked (ameli.fr and etui.org returned 403, eurogip.fr unreachable); their URLs are marked verified:false. Replaced guesses with URLs seen in search results (DGUV BK page, lavoro.gov.it fondo vittime amianto, Rijksoverheid IAS page, gov.pl GIS page, Forsakringskassan page). The IAS site ias.nl is unconfirmed; asbestslachtoffers.nl is suggested by a contact entry. Deadlines per country not collected.
- The Commission's 2009 diagnostic "information notices" (which diseases each agent entry covers).
- Full list of 22 EEOICPA specified cancers; state workers' comp time limits; LHWCA limits; firefighter state counts; a working DOL URL for the state agency list.
- `covers` is English only (schema string); `covers_zh` added for RECA and VA, null for other programmes.
