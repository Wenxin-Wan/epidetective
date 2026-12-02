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
