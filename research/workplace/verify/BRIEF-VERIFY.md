# Brief: verification passes for job × agent links

Two independent passes check every D3 link before anything is published (plan, Phase 1,
step 8; panel decision 15). Read `research/workplace/BRIEF-RESEARCH.md` for rules, network
and tools. Do not edit any research file except your own outputs; do not commit.

## V1: source check (`verify/v1-<job-id>.json`)
For each link in `research/workplace/d3-links/<job-id>.json`:
1. Open every cited source yourself (IARC PDFs on publications.iarc.who.int, CAREX Canada,
   EU-OSHA, Europe PMC full text, etc.). Do not rely on search snippets.
2. Judge whether the source supports: (a) that the agent occurs in this job or its named
   tasks, (b) the link `type` and `tier`, (c) the `prevalence` figure and its level (job or
   sector), (d) the `period`, (e) the `how` sentence. Check the Chinese `how` says the same
   as the English.
3. Write one entry per link:
```json
{"job": "welder", "agent": "Welding fumes",
 "verdict": "supported|partly_supported|not_supported|source_unreachable",
 "checks": {"occurs": "yes|partly|no", "type_tier": "yes|no", "prevalence": "yes|no|n/a",
            "period": "yes|no|n/a", "how": "yes|no", "zh_matches_en": "yes|no"},
 "sources_checked": [{"url": "…", "opened": true, "supports": "yes|partly|no",
                      "quote": "≤25 words from the source", "locator": "page/section"}],
 "issues": ["short, specific problems and the correction you propose"]}
```
Also check `iarc_notes` entries the same way. File top level: `_about`, `job`, `items`.
`not_supported` needs a reason in `issues`; propose the fix (drop, downgrade tier, change
type, change prevalence) rather than editing the D3 file.

## V2: blind re-derivation (`verify/v2-<job-id>.json`)
Do NOT open `research/workplace/d3-links/` until step 3.
1. From the job profile only (`research/workplace/d2-jobs/jobs.json`: names, tasks, codes) and
   the explorer agents (`data/workplace/explorer_agents.json`), derive which explorer agents
   are documented in this job, using the tier rules in `schemas.md` (T1 IARC evaluated the
   job; T2 IARC exposure data or authoritative exposure assessments; T3 measurement studies;
   no expert judgement alone), each with type, tier and at least one source you opened.
2. Save your derivation in the file before looking at D3.
3. Then open the D3 file and compare: agents you found that D3 lacks, agents D3 has that you
   would not include, and disagreements on type or tier.
```json
{"_about": "…", "job": "welder",
 "derived": [{"agent": "…", "type": "…", "tier": "…", "sources": [SOURCE]}],
 "diff": {"missing_in_d3": [{"agent": "…", "why": "…", "sources": [SOURCE]}],
          "extra_in_d3": [{"agent": "…", "why_doubtful": "…"}],
          "type_or_tier": [{"agent": "…", "d3": "T2 exposure_sources", "v2": "T3 task_specific", "why": "…"}]}}
```

## Batch summary
`verify/summary-<pass>-<batch>.md`: counts of verdicts, the links you recommend dropping or
changing, and anything unreachable.
