# Work and cancer: research folder

Working material for the planned "Work and cancer / 工作与癌症" section of epidetective.com
(plan approved by the owner on 2 December 2026). Nothing in this folder is published as a
page. Only items that pass both verification passes move to `data/workplace/`.

## Scope of version 1
- Languages: English and Chinese.
- Regulation and recognition: European Union, United States, China.
- Roles: workers, safety representatives and unions, clinicians, patients and families.
- About 40 job profiles; agents from the Cancer Evidence Explorer
  (`data/workplace/explorer_agents.json`, made by `scripts/workplace/snapshot_explorer.py`).

## Layout
| Path | What | Made by |
|---|---|---|
| `concept.md` | Concept memo and page sketches reviewed by the role panel | coordinator |
| `schemas.md` | Output formats every dossier must follow | coordinator |
| `panel/round1/<role>.md` | Role-panel reviews of the concept | sub-agents |
| `panel/round1/decisions.md` | Synthesis and decisions for the owner | coordinator |
| `d1-agents/` | D1: IARC agents with occupational exposure | sub-agent |
| `d2-jobs/` | D2: job profiles with ISCO-08, ESCO, SOC 2018, Chinese classification | sub-agent |
| `d3-links/` | D3: job × agent links with types and references | sub-agents |
| `d4-controls/` | D4: tasks and controls, link-outs | sub-agents |
| `d5-limits/` | D5: exposure limits, EU / US / China | sub-agents |
| `d6-recognition/` | D6: recognition and pathways, EU / US / China | sub-agents |
| `d7-burden/` | D7: burden figures | sub-agent |
| `verify/` | V1 source checks, V2 blind re-derivation, `disputes.json` | sub-agents |

## Rules for everyone writing here
1. Every factual claim carries a source with a URL and a locator (page, table, section or a
   short quote). No source, no claim.
2. Mark anything not checked against the source itself as `"verified": false`.
3. Write summaries in your own words. Do not copy text from INRS, GESTIS, ACGIH or any source
   whose terms forbid reuse; link to it instead. ACGIH TLV values are never recorded.
4. Hazard, not risk: an IARC group says how sure the evidence is that something can cause
   cancer, not how large the risk is for a given person.
5. Never write that a person's cancer was caused by their work, that they are eligible for
   compensation, or what they should do medically. Describe pathways and official sources.
6. Dates: record `last_checked` (YYYY-MM-DD) for every regulatory or recognition item.
