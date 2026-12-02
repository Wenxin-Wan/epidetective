# D3 decisions (coordinator, 2 December 2026)

Questions raised by the D3 batches and how they are settled. Applies to all batches, the
data assembly and the pages.

1. **No proxies for IARC evaluations that are not in the explorer.** When IARC evaluated a job
   or exposure that the Cancer Evidence Explorer does not hold (e.g. straight-run bitumen in
   road paving, Group 2B, inadequate evidence in people), do not link a different explorer
   agent as a stand-in. Record it in the job file under `iarc_notes`:
   `{"evaluation": "Occupational exposures to straight-run bitumens during road paving",
   "group": "2B", "volume": "Vol. 103 (2013)", "note": {"en": "...", "zh": "..."}, "sources": [SOURCE]}`.
   The job page shows it in block A as text without cancer links. The road-paver link to
   "Bitumens (hard, mastic asphalt work)" is to be removed (mastic asphalt is a different
   exposure).
2. **Prevalence level.** Every `prevalence` object gets `"level": "job" | "sector"`. Sector
   figures (EU-OSHA WES, AWES) are shown with the sector named ("in construction, most
   workers surveyed…"), never as if they were the job's own figure.
3. **More than one setting** (e.g. carpenters in construction vs joinery manufacture): give one
   prevalence object per setting as a list, each with its setting label; the page shows both.
4. **Exposures left out on purpose in version 1:** residential-type evaluations applied to
   workers (ELF magnetic fields for electricians), workplace secondhand tobacco smoke (covered
   in the explorer as a general exposure). They go in `considered_not_included` with the reason.
5. **Exposures that concern the worker's children** (e.g. "Painter (maternal occupational
   exposure)", childhood leukaemia): keep as a link with `"concerns": "children"`; the page
   labels it "for the worker's children".
6. **Chinese sources:** where no reachable Chinese source exists, links rest on international
   sources; that is acceptable. Do not cite unreachable pages.

## Added after the energy-services batch
7. **Neighbouring jobs:** a job page does not absorb another job's IARC evaluation. Car
   mechanics who also spray-paint vehicles get a cross-reference to the painter page, not the
   painter evaluation.
8. **Low-confidence links stay in the data until verification decides.** Links resting only on
   a tick in a job-exposure table (e.g. IARC Vol. 138's matrix table for mechanics) or on
   abstracts of measurement studies are kept as `confidence: low`; V1 must confirm them from
   full text or they are dropped before publication.
9. **Jobs with no T1/T2 link** (e.g. beautician and nail technician): the page shows the
   "not evaluated" state, with the low-confidence measurement findings only if V1 confirms
   them from full text, plus general protection guidance and a pointer to related jobs.
10. **Night work for drivers:** keep at low confidence unless a job-level source (e.g. Eurostat
    night-work shares by occupation) is found.

## Added after reconciliation of construction and manufacturing
11. **A sector figure must describe the job's own setting.** The EU-OSHA WES asbestos figure for
    civil engineering (6.7%) does not describe building trades (labourers, electricians, plumbers,
    carpenters), so those bands are `not_quantified`; the CAREX Canada sources naming the trades stay.
12. **Coal-tar pitch for roofers and road pavers is T2, high confidence** (type `exposure_sources`):
    IARC evaluated coal-tar pitch as an agent; roofing and paving are the documented exposure
    circumstances behind that evaluation, not an evaluation of the occupation itself.
13. **Unverified IARC group numbers are not published.** An `iarc_notes` entry whose group number
    is not confirmed from an opened source (e.g. boot and shoe manufacture and repair) shows the
    evaluation without the group until the V1 check of additions confirms it.
14. **Laboratory technicians:** an agent is linked only when IARC or CAREX names laboratory work
    for it; EU-OSHA WES shares of exposed workers doing lab tasks are not enough on their own
    (trichloroethylene dropped on this basis).
15. **`period` may be `unknown`** when no source dates the exposure; the page shows no period badge.
