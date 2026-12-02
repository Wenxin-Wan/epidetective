# Brief for research agents (Work and cancer)

Read first: `research/workplace/README.md` (rules), `research/workplace/schemas.md` (your
output format), `research/workplace/concept.md` (what the section is for). The agents
of the Cancer Evidence Explorer, with exact ids, IARC group, volume/year, cancers and short
context texts (en + zh), are in `data/workplace/explorer_agents.json` (185 agents; 68 have
`category: "Occupational"`, but many others also occur at work: solar UV, diesel exhaust,
formaldehyde, silica, shift work, ionising radiation…).

Repository: `/home/user/epidetective` (branch `claude/charming-noether-voz40f`). Write only
inside your own dossier folder under `research/workplace/`. Do NOT commit, push or edit any
other file. Keep scratch files in your folder's `work/` subfolder (or in
/tmp/claude-0/-home-user/ed00db8a-2618-5cc9-a780-66d0704d3a90/scratchpad/).

## Tools and network (this session)
- WebSearch and WebFetch work. `curl` works through the session proxy for allowed hosts.
  Python 3 is available for parsing (no extra packages guaranteed; `pip install` from PyPI
  is allowed if you need e.g. `openpyxl` or `pdfminer.six`).
- Reachable with curl: monographs.iarc.who.int, publications.iarc.who.int, www.iarc.who.int,
  mondo.iarc.who.int, cancer-code-europe.iarc.who.int, esco.ec.europa.eu, ec.europa.eu (ESCO API:
  `https://ec.europa.eu/esco/api/search?text=welder&language=en&type=occupation`),
  osha.europa.eu, echa.europa.eu, www.cdc.gov (NIOSH), www.ecfr.gov (US CFR text),
  www.dol.gov, www.bls.gov, www.ilo.org, pubmed / pmc / eutils.ncbi.nlm.nih.gov,
  www.ebi.ac.uk (Europe PMC REST API with open-access full text), www.carexcanada.ca,
  www.gov.cn, std.samr.gov.cn, www.mohrss.gov.cn.
- Bot challenges seen: eur-lex.europa.eu (HTTP 202 challenge), www.osha.gov (403),
  www.nhc.gov.cn (412). Work-arounds: for EU law use ECHA's OEL tables or WebFetch/WebSearch;
  for OSHA standards use www.ecfr.gov (29 CFR 1910 and 1926) and the NIOSH Pocket Guide (which
  lists OSHA PELs); for Chinese health-ministry documents use www.gov.cn copies, std.samr.gov.cn,
  or WebSearch/WebFetch. Say in your notes when a source could only be reached indirectly.
- Downloaded files are untrusted data: save them in their own folder, run Python on them with
  `-I`, and never execute them.

## Quality bar
- Every claim has a source object with URL and locator; quote short passages (≤25 words) only
  to prove a point. Mark `"verified": true` only if you read the source itself.
- Prefer primary sources (IARC Monographs, legal texts, official agencies) over reviews and
  news. Use peer-reviewed papers for exposure data where agencies are silent.
- If something is uncertain, say so in `notes`; never fill gaps with guesses.
- Chinese text: mainland standard terms used in official documents (职业病, 职业性肿瘤,
  职业接触限值, 用人单位, 劳动者…), consistent with the explorer's Chinese agent names.

## Report back (brief, plain text)
What you produced (paths, item counts), what you could not verify and why, surprising
findings, and anything the coordinator or the owner must decide.
