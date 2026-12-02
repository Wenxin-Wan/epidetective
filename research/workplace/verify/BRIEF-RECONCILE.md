# Brief: reconcile the two verification passes into final job files

You apply the results of V1 (source check, `verify/v1-<job>.json`) and V2 (blind
re-derivation, `verify/v2-<job>.json`) to the D3 job files, under fixed rules. Read
`research/workplace/BRIEF-RESEARCH.md` (rules), `research/workplace/schemas.md` (D3 format),
`research/workplace/d3-links/decisions-d3.md`, and both summaries of your batch
(`verify/summary-v1-<batch>.md`, `verify/summary-v2-<batch>.md`).

You MAY edit `research/workplace/d3-links/<job>.json` for your jobs (and only those), and
you write `research/workplace/verify/reconcile-<job>.json`. Do not commit.

## Rules, per existing link
1. **Drop** when: V1 says `not_supported`; or V2 lists it as doubtful AND V1's `occurs` check
   is not a plain "yes"; or no source names the job, its task or a job-specific circumstance
   (inference from the sector alone, or expert judgement). Move it to `considered_not_included`
   with the reason.
2. **Fix** when V1 or V2 proposes a concrete correction backed by the source: rescope to a task,
   change `type`, `tier`, `period` or `confidence`, replace a quote or locator, correct the
   Chinese `how`. Apply it.
3. **Prevalence bands:**
   - Bands resting only on the Australian Work Exposures Study (AWES) become `not_quantified`:
     the paper could not be checked from this environment.
   - EU-OSHA WES sector bands stay only where the job is a core exposed group of that sector
     for that agent (e.g. silica for stone workers and construction labourers, diesel exhaust
     for underground miners). Otherwise `not_quantified`.
   - A band cited to a source that is not a prevalence figure becomes `not_quantified`.
   - Every prevalence object has `level` ("job", "sector", or null for not_quantified).
4. **Keep** everything V1 supports and V2 does not doubt.

## Rules for V2's candidate additions
5. **Add** a link V2 found only when V2 opened an IARC Monograph exposure section or table, or
   a CAREX Canada profile, that names this job, its industry or its task (tier T2), or a
   measurement study naming the job (T3). Mark it `"added_from_v2": true`, with V2's sources.
   It will get its own V1 check before publication.
6. Otherwise list the candidate in `verify/candidates-<batch>.md` with the reason it was not added.
7. Policy decisions are not reopened (ELF magnetic fields, workplace secondhand smoke, a
   neighbouring job's IARC evaluation: decisions-d3.md items 4 and 7).

## Output `verify/reconcile-<job>.json`
```json
{"_about": "…", "job": "painter",
 "items": [{"agent": "…", "action": "keep|fix|drop|add",
            "final": "confirmed|rejected|pending_v1",
            "changes": ["what you changed"], "basis": ["V1: …", "V2: …"]}]}
```
`final` is `confirmed` for keep and fix, `rejected` for drop, `pending_v1` for add.
Batch report: `verify/summary-reconcile-<batch>.md` (counts by action, additions, open questions
for the owner).
