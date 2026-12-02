# Panel round 3: what was done with the findings (coordinator, 2 December 2026)

Four reviews on the built pages (technical, clinical, workers and families, risk communication
and legal), run on a cheaper model. Each "blocker" was checked against the built pages before
any change; several were false alarms.

## Fixed
1. Summary card counts showed "0 documented agents" / "0 项…", read as "nothing found": zero
   counts are hidden, and the card says "Not listed here does not mean safe".
2. Raw task codes such as "(colouring-bleaching)" showed in the protection lists: plain en/zh
   labels in `scripts/workplace/task_labels.json` (Chinese to be reviewed by the owner).
3. "Known cause Group 1 for the worker's children" (painter, maternal exposure): now
   "Limited evidence, for the worker's children".
4. FIVA "pays full compensation" and "not taxable" (en/zh): promise and tax claim removed. Every
   programme list now says amounts are those set for people who qualify, not an estimate.
5. Leftover placeholders ("see listed_cancers", "see time_limits") removed from the France and
   China texts.
6. An unverified, remembered French form number ("cerfa 60-3950, S6100") removed; the text points
   to ameli.fr.
7. US NIOSH RELs were shown as "binding" (one status per row): each value now has its own status.
8. EU citations cut off mid-identifier ("Cellar cellar:5cc9…"): identifiers stripped, titles cut
   at a word boundary.
9. EU silica showed a binding limit and "no specific limit" for the same agent: a listed-process
   row is hidden when the agent has a numeric limit.
10. Method page showed internal labels (usable_with_caveat, derived_by_us), "my calculation" and
    "verified items only": plain labels and accurate wording.
11. IARC agent evaluations (e.g. cobalt for welders) sat under "IARC evaluated this work itself":
    moved to "Other IARC evaluations that concern this work", and not counted in the summary.
12. "Suspected link" is defined on every job page; a scope line says the section covers cancer
    only, not pregnancy, fertility or effects on an unborn child.
13. Print: closed sections printed as empty headings (welder sheet). Sections open for print,
    closed detail boxes are hidden, and printouts say "not medical or legal advice". The privacy
    line says a printed or saved copy is outside the site.
14. "IARC classification is not the legal test" added to the clinician card and the cancers page.
15. The welder fume range "2-60 to 3-13 mg/m3" (unclear) removed.
16. Sources the author could not open now say so ("further reading; the author could not open
    this page") instead of showing internal notes.
17. Chinese: 职业病门诊 → 有资质的职业病诊断机构或职业病科; 农民工 removed from our own text (kept
    only inside official quotes); 用人单位 glossed once as 雇你干活的厂、公司或老板; plain words in
    brackets for the four levels of protection.
18. English patients door: "has or had cancer (including someone who has died)".
19. "A sourced latency table … is in preparation" removed; "one-page card" wording dropped
    (the clinician card prints on two A4 pages).
20. Found in the re-check: long task chips overflowed on phone agent pages; they now wrap.

## Checked and left as is (false alarms)
- Directive (EU) 2026/2450 is verified: D5 read the amending act on the EU Publications Office
  (`d5-limits/summary_eu_us.md`).
- The cobalt figure reads correctly: 36% of workers exposed to cobalt were exposed during welding,
  cutting or brazing (EU-OSHA WES quote).
- EU trichloroethylene 54.7 mg/m3 is a binding value in Annex III of Directive 2004/37/EC.
- Painter: lung, mesothelioma and bladder are the sites with sufficient evidence in IARC Vol. 100F.
- Clinician card, anal cancer row: the nurse job has a confirmed HIV-1 link (sharps), so it is
  listed for that agent.
- The EU formaldehyde emission limit for furniture (0.062 mg/m3 from 6 August 2026) is product
  advice from the D4 sources; not re-checked in this round.

## For the owner
- "Lyon, France" next to the author's name (the legal reviewer suggests dropping it).
- The 12345 hotline stays as a practical tip marked "not a legal right"; the patients page uses
  12333 for work-injury questions.
- Chinese text, including the new task labels and the choice between 用人单位 and 厂里/老板.
- French legal check: the 15-day rule (R.461-5, text as at 2017) and the 40-year retention of
  medical files.
- Native-speaker legal read of the China pathway; latency table by cancer site (later version).
