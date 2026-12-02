# Brief D3: job × agent links (the core of "Work and cancer")

Read first, in this order: `research/workplace/BRIEF-RESEARCH.md` (rules, network, tools),
`research/workplace/schemas.md` (format "D3", with tiers and prevalence bands),
`research/workplace/panel/round1/decisions.md` (what the role panel decided; decisions 3, 4,
7, 14 and 15 matter most here).

## Inputs
- `research/workplace/d2-jobs/jobs.json`: the job profiles. Use the ids exactly. Each job
  has `notes.main_tasks` (en/zh) and preliminary agent ideas in `notes` (unsourced: treat as
  leads only).
- `data/workplace/explorer_agents.json`: the ONLY agent ids allowed in `agent` (version 1 uses
  the Cancer Evidence Explorer's agents). Copy ids exactly. Each agent has its IARC group,
  cancers (Sufficient = established, Limited = suspected) and short context texts.
- `research/workplace/d1-agents/agents_at_work.json`: where each agent occurs at work, with
  sources; many are leads, check `verified`.
- `exposure-atlas/data/sectors.json` (in the repo): EU-OSHA Workers' Exposure Survey
  (2022–23, six EU countries) and the Australian Work Exposures Study sector × agent shares.
  Useful for prevalence bands at sector level; say so in `prevalence.basis`.
- Primary sources to read: IARC Monographs (exposure sections, "1.4 Occupational exposure" or
  similar, and the evaluation of occupations), publications.iarc.who.int PDFs; CAREX Canada
  agent profiles (www.carexcanada.ca: exposed workers by occupation and industry); NIOSH
  pages (www.cdc.gov/niosh); peer-reviewed exposure studies via Europe PMC
  (www.ebi.ac.uk/europepmc/webservices/rest). For Chinese realities (benzene in shoe and
  electronics work, silica in stone, etc.) use peer-reviewed or official Chinese sources.

## What to produce for each job in your batch
`research/workplace/d3-links/<job-id>.json` with:
- `_about`, `job`, `tasks` (the job's 3–7 main tasks, en + zh, refined from D2; each with an
  `id` slug), and `items` = one D3 link object per agent, plus
- `considered_not_included`: agents you looked at but left out, each with a one-line reason
  (e.g. "no exposure data for this job", "only expert opinion", "exposure historical and
  rare"). The blind second pass will compare against this.

Rules for links:
1. `type`: `iarc_occupation` when IARC evaluated this occupation or industry itself (cite the
   volume and evaluation); `exposure_sources` when exposure data document the agent in this
   job; `task_specific` when exposure happens only in certain tasks (name them in `tasks`,
   using the task ids).
2. `tier`: T1 / T2 / T3 as defined in schemas.md. No link on expert judgement alone.
3. `prevalence`: a band only when a source gives a figure for this job or its sector;
   otherwise `not_quantified`. Never guess.
4. `period`: `current`, `mainly_past` (e.g. asbestos insulation before bans) or
   `past_and_current`. This drives the "if you worked here in the past" text.
5. `products`: generic product classes where the source names them ("hair dye",
   "engineered stone worktops", "cutting fluids"); never brands or companies.
6. `how`: one plain sentence (en) and its plain Chinese (zh, worker register: 接触, 粉尘,
   烟尘, 厂里…) on how the exposure happens in this job.
7. `confidence`: high (T1, or T2 with strong exposure data), medium, low. Low-confidence links
   are recorded but will be reviewed before publication.
8. Sources: every link has at least one source object with URL, locator and, where it
   proves the point, a short quote; `verified: true` only if you read it.

## Batch report
`research/workplace/d3-links/summary-<batch-name>.md`: per job, the number of links by type
and tier, the weakest links, agents that matter for the job but are not in the explorer (list
them with a source, for the owner), and anything you could not verify.

Do not commit. Report back briefly as BRIEF-RESEARCH.md asks.
