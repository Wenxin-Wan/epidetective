# Round 3 review: risk-communication and legal-wording reviewer

## 1. Who I am
Health-literacy specialist and public-health content reviewer (advice boundaries, liability, defamation, data protection). Round-1 role; this is the last check before a private preview.

## 2. Pages I checked
- Hub: `work.html` (EN desktop and phone shots, full text); `zh/work.html` (shell only, list is rendered by script, so I could not read it as static text).
- Job page: `work/painter.html` (EN full text, zh full text, desktop shot).
- Patients: `work/patients.html`, `zh/work/patients.html` (full text, desktop shot).
- Method, terms, privacy, corrections: `work/method.html`, `zh/work/method.html`.
- Print sheets: `job-welder-en.pdf`, `job-welder-zh.pdf`, `patients-en.pdf`, `clinician-en.pdf`, `clinician-zh.pdf` in the final work-shots folder.
- Checked against `research/workplace/verify/legal-wording.md`.

## 3. What works
- The "personal project, not IARC or WHO" line is at the top of every page, in the footer, in the method page, and in both languages.
- Patients page opens with "What this page is not" (no cause verdict, no compensation answer, no matching, not medical or legal advice, nothing leaves the device). This is the right place for it.
- The "IARC says... how sure the evidence is, not how likely you are" box is present on hub, job, patients and print sheets, in both languages.
- Several round-1 fixes are in: EU health surveillance is "member states arrange" (Art. 14); EU retaliation is limited to safety representatives and the Art. 8(4) case; US retaliation has the 30-day figure; China retaliation says "void" and that the 2026 amendment needs checking; "Questions you can ask" is framed as "worth asking", with representatives acting on the worker's behalf.
- No brands, manufacturers or employers found in a text search. Products are generic classes.
- Chinese pages carry no 患癌风险 percentages and no promise of 赔偿. The Chinese disclaimers mirror the English.
- Privacy: the method page says no analytics and no cookies; the jurisdiction choice is browser-only; the patients page says the list is not sent anywhere.

## 4. What fails
- **Blocker: unverified EU legal citations on the job page and welder print.** The painter EU duty text cites "Directive (EU) 2026/2450 adopted in October 2026", and the welder print cites "Directive (EU) 2026/2450 of 21 October 2026, OJ L 30.10.2026" for welding fumes. The verified legal-wording file read only the 2004 original of 2004/37 and never checked any 2026 act. Either verify it against the OJ or remove it before any print or share.
- **Blocker: "Known cause Group 1 for the worker's children"** on the painter page's "Mother working as a painter" card. IARC's text is a positive association with limited evidence for childhood leukaemia. Relabel it as limited evidence, with no "Known cause" heading, and move it out of the job's main agent list.
- **Blocker: FIVA "pays full compensation" and "compensation is not taxable"** (patients page, EN and ZH line 93/107). These are promises and tax claims. Replace with "compensates harm under its scale; it does not depend on the CPAM decision; ask FIVA about amounts and tax." The US and China amounts (e.g. $150,000, $250,000, $100,000) need the same treatment: "statutory amount, only if you qualify; not an estimate of what you will receive."
- **Should fix: French form number and "recalled" wording.** "cerfa 60-3950, S6100 ... recalled" and "15 days ... (R.461-5)" are unverified and presented to patients. Remove or verify. Give the time-limit as "ask the CPAM now" if the 3-month vs 120-day figure is unresolved.
- **Should fix: hub headline** "what in your job can cause cancer?" reads as a verdict that the job causes cancer. Suggest "Work and cancer: which agents are documented in your job?"
- **Should fix: print sheets.** The patients print says "This list stays on this device and is never sent anywhere", but a paper copy leaves the device. Add: "Once printed or saved, this list is outside this site. It contains what you chose." Also add "not legal or medical advice" to the job print sheets; the welder print has none.
- **Should fix: internal labels on public pages.** The method "Framing figures" table shows `usable_with_caveat`, `older_and_contested`, `outdated`, `derived_by_us`, `proxy_not_us`, and the source line says "my calculation". The section also says "verified items only", yet it includes outdated items. Replace labels with plain words and drop the "verified only" claim or the outdated rows.
- **Should fix: EU silica row.** The painter page shows a binding silica limit of 0.1 mg/m3 (Annex III) and a "no specific limit" Annex I row for the same agent. These contradict each other. Check and keep one.
- **Should fix: hotlines.** The painter page points to 12345 (as "not a legal right", but still in the legal paragraph); the Chinese patients page points to 12333. The verified file recommends dropping 12345 from the legal text. Use one, outside the rights text.
- **Should fix: China time limits** (employer 30 days, worker 1 year, Order 586 references) and the 国卫职健发〔2024〕39号 catalogue date are not in the legal-wording check. Mark as unverified or verify.
- **Should fix: "Lyon, France"** on every page. Combined with an IARC-linked author, this implies a placement. Drop the city.
- **Should fix: "Absence is not safety" is far down the painter page** (after the sources and the China section). Move the "missing from this page does not mean safe" line into the top summary box.
- **Should fix: "Suspected link" needs a definition on the page** (partly done on the patients page only).
- **Nice to have:** the 18.3% insurance statistic is about pneumoconiosis, not cancer; remove it. Add a "not checked after 2026 amendment" note to the Chinese duty paragraph. The corrections mailbox is a personal Gmail address; it works, but a named response time would help. Screenshot shows the sticky header overlapping the private-list form; check on the live page.

## 5. Wording changes
- "Mother working as a painter ... Known cause Group 1 for the worker's children" -> "Limited evidence (IARC): a positive association between a mother's painting work and childhood leukaemia in her child. The cause was not identified."
- "Directive (EU) 2026/2450 adopted in October 2026" -> delete, or cite the verified OJ reference.
- "FIVA pays full compensation" -> "FIVA compensates harm under its scale, whether or not the CPAM recognises the disease."
- "Compensation is not taxable" -> delete, or "ask about tax."
- "This list stays on this device and is never sent anywhere." (print) -> add "A printed or saved copy is outside this site."
- "Suspected link" -> "Suspected link: some evidence in people, not enough to be sure. It does not mean safe."
- Hub title -> "Work and cancer: which agents are documented in your job?"
- "You have the right to ask" (if still present) -> "These are questions worth asking; a safety representative or union, where there is one, can ask on your behalf."

## 6. Would I use it / share it / cite it?
Use: yes, for the patients page structure and the job-to-agent layout. Share: not yet; the unverified 2026 EU citation and the FIVA and compensation promises must be fixed first. Cite: only the method page, once the internal labels and the "verified only" claim are fixed. Once the blockers are closed, I would be comfortable sharing the English pages in a private preview. The Chinese pages need a native-speaker legal read under Chinese rules before any public use.
