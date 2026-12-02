# D4 decisions (coordinator, 2 December 2026)

1. **Task items may cover several agents:** `"for": {"task": "<task-id>", "agents": ["…", "…"]}`
   (the `agent` key may be null). The build accepts both forms.
2. **No unsourced items.** A measure that is common practice but has no source read is either
   backed by a source or flagged `"verified": false` with a note; items with no cancer link and
   no source (e.g. chemical peels, UV nail lamps for beauticians) are dropped.
3. **Substitution examples only with a source.** An empty list is better than an invented example.
4. **EU legal text:** read Directive 2004/37/EC and others through the EU Publications Office
   (Cellar), which works where eur-lex.europa.eu shows a bot challenge: e.g.
   `https://publications.europa.eu/resource/celex/32004L0037` (follow the 303 redirect over https),
   or the consolidated version `02004L0037-20240408`. Cite article numbers only when read.
5. **EU rights line** says the Directive applies to the carcinogens and processes it covers
   (Annex I and substances classified as carcinogens category 1A/1B), not to every IARC agent.
6. **US scope notes** like the one for benzene (retail petrol dispensing largely outside OSHA's
   benzene standard) are valuable: keep them, so no page implies a limit protects someone it
   does not cover.
7. **Low-confidence links** dropped by V1 are removed from D4 items too (the coordinator will
   prune after verification).
8. **Chinese text** is a draft for native review by the owner.
