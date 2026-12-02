# Legal wording check: employers' duties and protection against retaliation

Checked 2026-12-02. Scope: `i18n/workplace/{en,zh}.json` (keys `retaliation_eu/us/cn`, `h_rights`, `rights_placeholder`, `q_intro`, `q1`-`q6`, `protect_employer_first`, `pat_not4`, `method_*`) and the `rights` fields (eu/us/cn) of the 42 files in `d4-controls/`. No file other than this one was changed.

## How the sources were read

| Source | Route | Read? |
|---|---|---|
| Directive 89/391/EEC (original, OJ L 183) | publications.europa.eu `celex/31989L0391`, `Accept: text/html`, `Accept-Language: en`, 303 to cellar `3c966801-...0008.01`. With `application/xhtml+xml` this CELEX returns 404, but `celex/01989L0391-20081211` (consolidated) works. | yes, Arts 5, 6, 8, 11 |
| Directive 2004/37/EC | `celex/32004L0037` with `Accept: application/xhtml+xml` and `Accept-Language: en`. The language header is required, otherwise HTTP 400. This is the original 2004 codified text, with later amendments not read. | yes, Arts 4, 5, 10, 11, 14 |
| Directive 2009/148/EC (asbestos) | same route | yes, Arts 6, 11 |
| Directive 2013/59/Euratom | same route | yes, Arts 5, 9 |
| 29 CFR Part 1977 (eCFR) | `www.ecfr.gov/api/versioner/v1/full/...?part=1977&section=...`. A request for the whole part, and some single-section requests, returned "IP blocked". I did not try to get around that and fetched section by section instead. | yes, 1977.1, .3, .5, .9, .12, .15, .18 |
| OSH Act s.5(a)(1) and s.11(c) | statute text not reached (osha.gov is blocked). I used 29 CFR 1977.1(a) and 1977.3, which restate both. | indirectly |
| 《职业病防治法》 | flk.npc.gov.cn JSON API, .docx of the 2018-12-29 version (the version flk lists as in force) | yes, Arts 4-7, 22, 23, 26, 33-36, 39, 40 |
| 《使用有毒物品作业场所劳动保护条例》 (State Council Order 352) | flk.npc.gov.cn, version amended 2024-12-06, valid from 2025-01-20 | yes |
| 《工作场所职业卫生管理规定》 (NHC Order No. 5) | www.gov.cn gazette page (curl) | yes, Arts 3, 4, 7, 10, 16, 17, 19, 20, 27, 30, 31; in force 2021-02-01 |
| 2026-11-06 NPCSC decision | not reachable. npc.gov.cn, people.com.cn and mofcom hosts are not allowed in this session. Web search results only. | no |

### Status of the 2026-11-06 amendment (not fully verified)
Web search shows that on 2026-11-06 the NPC Standing Committee adopted a "decision on amending 15 laws including the Emergency Response Law" (Presidential Order No. 90). Search snippets say it takes effect on promulgation and that the 职业病防治法 is among the 15, and one snippet mentions a rewrite of "第二十三条第一款" ("国家加强职业健康保护 ..."). None of this could be confirmed from a primary text.

- flk.npc.gov.cn does not yet list a 2026 version of the 职业病防治法. Its newest version is 2018-12-29.
- Nobody has checked whether the amendment changes Art. 39 (worker rights and the invalidity clause) or renumbers articles.
- Every 职业病防治法 article number below is the 2018 numbering. Until the 2026 decision text is read, the Chinese rights wording should name the law without an article number, or carry a "2018 text; amended 2026-11, check current text" note. Order 5 and Order 352 article numbers are verified.

## A. Retaliation and whistleblowing statements (i18n)

### A1. `retaliation_eu` (en and zh)
- Current en: "EU rules say workers must not be put at a disadvantage for raising health and safety concerns, and workers' representatives have the right to ask the employer for measures (Directive 89/391/EEC, Article 11). Check the national law."
- Current zh: 欧盟规则规定，劳动者不得因提出安全健康方面的关切而受到不利对待，劳动者代表有权要求用人单位采取措施（指令 89/391/EEC 第 11 条）。请核对所在国的法律。
- Verdict: **needs change** (overstated).
- As read, Art. 11(4) says that workers or representatives "with specific responsibility for the safety and health of workers ... may not be placed at a disadvantage because of their respective activities referred to in paragraphs 2 and 3". Those activities are participating or being consulted, and asking the employer for measures and submitting proposals. So the protection covers safety representatives and the workers designated for safety tasks, not every worker who raises a concern.
- Art. 11(3): representatives with specific responsibility have "the right to ask the employer to take appropriate measures". The "right to ask" is correct, and "have the right to ask for measures" applies to them.
- Art. 11(6): workers and/or their representatives "are entitled to appeal, in accordance with national law and/or practice, to the authority responsible for safety and health protection at work" if the measures are inadequate. This is the nearest EU-level basis for "any worker may go to the inspectorate".
- Art. 8(4): workers who leave a dangerous area in serious, imminent and unavoidable danger "may not be placed at any disadvantage". Art. 8(5): actions taken to avoid danger do not disadvantage them "unless they acted carelessly or there was negligence on their part".
- Everything is "in accordance with national laws and/or practices". The Directive sets a minimum, and the national law is what a worker can use.
- Corrected en: "Under EU law, workers' safety representatives must not be put at a disadvantage for their safety activities, and workers or their representatives may appeal to the labour inspectorate if they think the employer's measures are inadequate (Directive 89/391/EEC, Art. 11(4) and 11(6)). Workers who leave a dangerous area in serious, imminent danger are also protected (Art. 8(4)). The details depend on national law."
- Corrected zh: 依据欧盟法律，负有安全健康职责的劳动者代表不得因其安全健康方面的活动而受到不利对待；劳动者或其代表认为用人单位采取的措施不足时，可向主管的劳动安全健康部门申诉（指令 89/391/EEC 第 11 条第 4 款、第 6 款）。在严重、紧迫且无法避免的危险中离开危险区域的劳动者，同样不得受到不利对待（第 8 条第 4 款）。具体规定取决于各国法律。

### A2. `retaliation_us` (en and zh)
- Current en: "The Occupational Safety and Health Act, section 11(c), protects workers from retaliation for raising safety and health concerns. Complaints to OSHA have short deadlines."
- Current zh: 《职业安全与健康法》第 11(c) 条保护劳动者不因提出安全健康问题而遭受报复。向 OSHA 投诉的期限很短。
- Verdict: **correct in substance, needs a precision change**.
- 29 CFR 1977.3: no person shall discharge or discriminate against an employee because the employee filed a complaint "under or related to" the Act, instituted a proceeding, testified, or exercised any right afforded by the Act. 1977.9(c): good-faith complaints to the employer are protected.
- 29 CFR 1977.15(d): complaint "within 30 days after such violation occurs". It is "ordinarily presumed untimely" afterwards, with limited tolling. "Short deadlines" is vague, and 30 days is the figure.
- Limits found in the text (not in the site wording):
  - 1977.12(b): there is generally no right to walk off the job. Only a good-faith refusal where there is a real danger of death or serious injury and no reasonable alternative is protected.
  - 1977.5(c): State and local government employees are ordinarily not covered by 11(c). State-plan states may add their own rules.
- Corrected en: "In the US, section 11(c) of the Occupational Safety and Health Act prohibits an employer from retaliating against a worker for reporting safety and health concerns or filing a complaint (29 CFR 1977.3, 1977.9). A complaint of retaliation must normally be filed with the Department of Labor within 30 days (29 CFR 1977.15(d)). Government employees are generally not covered."
- Corrected zh: 在美国，《职业安全与健康法》第 11(c) 条禁止雇主因劳动者提出安全健康方面的关切或投诉而对其报复（29 CFR 1977.3、1977.9）。认为遭到报复的劳动者，一般须在 30 天内向劳工部投诉（29 CFR 1977.15(d)）。政府雇员通常不在保护范围内。

### A3. `retaliation_cn` (en and zh)
- Current en: "You can raise it with your 工会 (trade union), with the local health authority (卫健部门) or through the 12345 government service hotline. The law bars employers from cutting pay or ending the contract because a worker exercised these rights; read the current text of the Occupational Disease Prevention Law."
- Current zh: 你可以向工会反映，也可以向当地卫健部门反映，或拨打 12345 政务服务热线。法律不允许用人单位因劳动者行使这些权利而降低待遇或解除合同；请查阅现行《职业病防治法》原文。
- Verdict: **needs change** in part.
  - Correct in substance:
    - 职业病防治法 Art. 39 (2018): the paragraph after the list of seven rights reads 用人单位应当保障劳动者行使前款所列权利。因劳动者依法行使正当权利而降低其工资、福利等待遇或者解除、终止与其订立的劳动合同的，其行为无效。
    - So the law says such an act is **void (无效)**. "Bars" is acceptable but weaker. The list includes (5) the right to criticise, report (检举) and accuse (控告), and (6) refusing 违章指挥和强令进行没有职业病防护措施的作业.
  - Reporting channels:
    - Art. 40 gives the 工会 rights to ask for correction.
    - Order 5 Art. 7: 任何单位和个人均有权向卫生健康主管部门举报用人单位违反本规定的行为和职业病危害事故.
    - The 12345 hotline was **not verified**: I found no legal text for it. It is a general government service line and should be dropped from legal wording or kept as a practical tip outside the rights text.
  - Amendment status: the Art. 39 wording is the 2018 text. The 2026-11 amendment could not be read.
- Corrected en: "Under China's Law on the Prevention and Control of Occupational Diseases, workers have the right to criticise, report and file complaints about violations that endanger health, and an employer's act of cutting pay or benefits, or ending or terminating the contract, because a worker lawfully exercised such rights is void (Art. 39 of the 2018 text; the law was amended in November 2026, so check the current text). Anyone may report violations to the health authority (卫生健康主管部门) (Order No. 5, Art. 7); the trade union (工会) can also raise the matter with the employer."
- Corrected zh: 依据《职业病防治法》，劳动者有权对违反职业病防治法律、法规以及危及生命健康的行为提出批评、检举和控告；用人单位因劳动者依法行使正当权利而降低其工资、福利等待遇，或者解除、终止与其订立的劳动合同的，其行为无效（2018 年文本第三十九条；该法已于 2026 年 11 月修改，请核对现行文本）。任何单位和个人均有权向卫生健康主管部门举报（《工作场所职业卫生管理规定》第七条）；工会也可以就此与用人单位交涉。

### A4. `q_intro` (en and zh)
- Current en: "You have the right to ask. Your safety representative or union can ask for you."
- Current zh: 你有权提问。你的安全代表或工会可以替你提出。
- Verdict: **needs change**.
  - "You have the right to ask" is not a general legal statement across the three regions. In the EU the right to ask the employer for measures belongs to safety representatives (89/391 Art. 11(3)). In China, Law Art. 39(3)-(4) gives workers the right to know the hazards and demand protection. The US text has no general right to ask except as 11(c)-protected complaints.
  - "A union can ask for you" is true in the EU (representatives), and in China 工会 has the right to make proposals (Law Art. 40). It is not general in the US.
- Corrected en: "These are questions worth asking. A safety representative or union, where there is one, can ask on your behalf."
- Corrected zh: 这些问题值得问。如果有安全代表或工会，可以请他们代为提出。

### A5. `q1`-`q6` (questions to ask)
- These are questions, not legal claims. The implied duties are all supported by the texts read: SDS and information (2004/37 Art. 11, Order 5 Art. 29, Law Art. 33), measurement and results (Order 5 Art. 20, Law Art. 26), replacement (89/391 Art. 6(2)(f), 2004/37 Art. 4, Law Art. 23), controls at source (2004/37 Art. 5(5)(d)), health surveillance and records (2004/37 Art. 14; Law Arts 35-36).
- Verdict: **correct**. The respirator-fit question (q5) rests on 29 CFR 1910.134, which was not re-read here, and it is harmless as a question. No change.

### A6. `protect_employer_first`
- Current en: "Employer duties come first: changing how the work is done protects everyone, personal protective equipment is the last step."
- Verdict: **correct**. This is the hierarchy of 89/391 Art. 6(2)(c), (f), (g), and of 2004/37 Art. 5(2)-(5), where "collective protection measures and/or, where exposure cannot be avoided by other means, individual protection measures" come last (Art. 5(5)(g)).
- Cite 2004/37/EC Art. 5(5)(g) if a reference is wanted. No wording change.

### A7. `rights_placeholder`, `h_rights`, `pat_not4`, `method_*`
- `rights_placeholder` ("Draft: ... still being written and checked") makes no legal claim. Remove it when the `rights` texts are published.
- `h_rights` ("The employer's duty, and your protection when you ask") promises protection "when you ask". After the checks above that holds only conditionally (representatives and good-faith complaints). Suggested en: "The employer's duties, and protection for those who raise concerns". Suggested zh: 用人单位的责任，以及提出问题时的保护（因国家而异）.
- `pat_not4`, `method_what` and `method_terms` disclaim legal advice and are fine.
- `method_limits` says only limit values checked against the legal text are shown, which is a process claim. Not a legal statement.

## B. `rights` fields in d4-controls (42 files, 62 distinct English texts)

The verdict is by recurring statement type.

### B1. EU: "employer must ... train workers (Art. 11) and provide health surveillance (Art. 14)"
Appears in aluminium-smelter, battery-worker, coke-steel-worker and 5 others (8 files).
- Verdict: **needs change**, for two reasons.
  - Art. 14(1): "The **Member States** shall establish ... arrangements for carrying out relevant health surveillance of workers for whom the results of the assessment ... reveal a risk". It is the Member State that arranges it (Art. 14(2): before exposure and at regular intervals). The Directive does not state "the employer must provide health surveillance". The version in beautician, car-mechanic and similar files ("Member States must arrange health surveillance") is correct.
  - Art. 11(1) is training and information; it is not "train workers" in general terms, but the gist is right.
- Corrected en: "Directive 2004/37/EC applies to the carcinogens and processes it covers (classified carcinogens and the processes in its Annex I), not to every IARC agent. For those, the employer must reduce use and replace the carcinogen where technically possible (Art. 4); otherwise use a closed system where possible, or reduce exposure as low as technically possible (Art. 5); inform and train workers (Art. 11). Member States must arrange health surveillance for exposed workers (Art. 14), with the arrangements set by national law."
- Corrected zh: 欧盟第 2004/37/EC 号指令适用于其涵盖的致癌物和工艺（已分类的致癌物及附件一所列工艺），并非所有 IARC 致癌物。对这些物质，雇主在技术上可行时须减少使用并加以替代（第 4 条）；否则尽可能在封闭系统中使用，或把接触降到技术上可行的最低水平（第 5 条）；并向工人提供信息和培训（第 11 条）。成员国须为受接触的工人安排健康监护（第 14 条），具体办法依各国法律。

### B2. EU: "Directive 2004/37/EC covers carcinogens classified 1A or 1B and the processes in its Annex I ... Art. 4 requires replacement where technically possible, Art. 5 a closed system where possible, otherwise exposure as low as technically possible, and Art. 14 health surveillance"
Appears in asbestos-demolition, carpenter-joiner, construction-labourer, road-paver, stone-worker and others.
- Art. 4 and Art. 5(2)-(3) are **correct** as read. Art. 5(1) also says exposure "must be prevented" where the assessment reveals a risk, and Art. 5(4) says exposure shall not exceed the Annex III limit value.
- The Art. 14 wording needs the same change as B1: say "Member States must arrange health surveillance (Art. 14)".
- The "1A or 1B" scope comes from the amended consolidated text. The 2004 original read here says "carcinogen or mutagen", so scope was not re-verified from the consolidated text. The source dossier cites the 2024 consolidated version, which I did not re-read.
- Verdict: **correct except the health-surveillance subject**. Use the B1 wording.

### B3. EU: Art. 10 and workers not charged
Not used in the site texts, but 2004/37 Art. 10(2) says "Workers may not be charged for the cost of the measures" (washing facilities, protective clothing). It could be added to the EU duty text as a supported statement.

### B4. EU asbestos (Directive 2009/148/EC)
- Current: "exposure must be reduced to a minimum (Art. 6) and presumed asbestos identified before maintenance work (Art. 11)", and "requires identifying asbestos before work, a plan of work, training, health assessment and exposure records".
- Verdict: **correct**. Art. 6: exposure "reduced to a minimum and in any case below the limit value". Art. 11: employers "shall take ... all necessary steps to identify presumed asbestos-containing materials" before demolition or maintenance. The other items (work plan, training, health assessment, records) are from the EU-OSHA summary and the dossier flags them verified. The Art. 12 duty to determine protective measures where the limit may be exceeded is also in the text.

### B5. EU radiation (radiation-worker)
- Current: "Directive 2013/59/Euratom sets the legal frame, with an effective dose limit of 20 mSv in any single year for occupational exposure (Art. 9(2)) and optimisation of doses as low as reasonably achievable (Art. 5)."
- Verdict: **correct**. Art. 9(2) gives 20 mSv in any single year, with a possible higher authorised dose in special circumstances (up to 50 mSv in a single year, subject to a five-year average). Art. 5 sets the principles of justification, optimisation and dose limitation. Suggest adding "in special circumstances a higher value may be authorised by the authority" to avoid reading 20 mSv as absolute.

### B6. US: general duty clause, "keep the workplace free of recognised (serious) hazards (OSH Act s.5(a)(1))"
Appears in about 30 files, under various phrasings.
- Verdict: **correct**. 29 CFR 1977.1(a) restates it: employers must furnish "employment and a place of employment free from recognized hazards that are causing or likely to cause death or serious physical harm". The statute text itself was not reached. "Serious" without "death or serious physical harm" is a simplification but acceptable.
- Suggested uniform wording, en: "The employer must provide a workplace free from recognised hazards that are causing or likely to cause death or serious physical harm (OSH Act, s.5(a)(1), the 'general duty clause')". zh: 雇主须使工作场所没有已被认知的、正在或可能造成死亡或严重身体伤害的危害（《职业安全与健康法》第 5(a)(1) 条，即“一般责任条款”）。

### B7. US substance and standard citations (29 CFR 1910.xxxx, 1926.xxxx, 30 CFR 60 ...)
- Not re-verified in this task, because the task covered duty and retaliation statements and these are the substance standards' own content (limits, scope). The cited standard numbers are the real regulation numbers as far as I know. The MSHA silica compliance dates in the quarry and underground-miner files (April 2026 delay announcement) are time-sensitive and need a separate current-status check.
- Verdict: **cannot verify** here (out of scope). Not changed.

### B8. China: Order No. 5 duties (en and zh, about 25 files)
Texts: employer responsible for prevention (Arts 3, 4); training before and during work (Art. 10); protective equipment to national standard, no cash instead (Art. 16); hazard monitoring and results shown to workers (Arts 19-20); health checks before, during and on leaving, at the employer's cost (Art. 30); copy of the health-monitoring file on leaving (Art. 31); prefer replacement technologies (Art. 27); radiation work equipment and dosimeters (Art. 17).
- Verdict: **correct**. All checked against the gazette text.
  - Art. 4: 用人单位是职业病防治的责任主体, and the head of the unit is fully responsible.
  - Art. 10: pre-job and periodic training.
  - Art. 16: 不得发放钱物替代发放职业病防护用品.
  - Art. 20: severe-hazard units must have testing at least once a year by an accredited body; ordinary units at least every three years; results are 向劳动者公布. "At set intervals" is accurate.
  - Art. 30: 职业健康检查费用由用人单位承担.
  - Art. 31: leaving workers may get a free copy of the file (用人单位应当如实、无偿提供).
  - Art. 27: 优先采用 ... 逐步替代.
  - Art. 17: radiation sites need protective interlocks, alarms, monitoring instruments, and the employer must ensure personal dosimeters are worn.
- Minor: "(Art. 20) test hazard factors at set intervals" could add "by an accredited organisation". Optional.
- The sentence "上位法为《职业病防治法》（本次未读全文，不引条号）" in the aluminium-smelter zh text is now out of date, since the Law's text has been read. It can now cite the Law's articles (see B9).

### B9. China: Occupational Diseases Law article claims (chimney-sweep, cleaner, electronics-assembly and 5 others)
Current en: "The employer must use effective protective facilities and supply suitable personal protective equipment (Occupational Diseases Law, Art. 22), prefer and gradually switch to less harmful technology and materials (Art. 23), monitor workplace hazards (Art. 26), tell workers the hazards and protections in the labour contract (Art. 33), train workers (Art. 34) and pay for health examinations before, during and on leaving the job (Art. 35); workers may demand protective facilities and refuse work without protection (Art. 39)."
- Verdict against the 2018 text: **correct**.
  - Art. 22: 必须采用有效的职业病防护设施, and provide personal protective equipment.
  - Art. 23: prefer new technology and replace the severely hazardous ones.
  - Art. 26: daily monitoring, periodic testing and results published to workers.
  - Art. 33: hazards must be told to workers and written in the contract. Violation gives the worker the right to refuse such work, and the employer may not end the contract on that ground.
  - Art. 34: pre-job and periodic training.
  - Art. 35: health checks before, during and on leaving, with fees paid by the employer.
  - Art. 39(4) and (6): demand protective facilities; refuse 违章指挥和强令进行没有职业病防护措施的作业.
- Verdict against the 2026 amendment: **cannot verify**. Article numbers may have changed (one snippet suggests Art. 23 was rewritten). Keep the text, add the date: "(2018 text)", and re-check once the 2026 decision is readable.
- Wording fix: "workers may refuse work without protection" is slightly broader than Art. 39(6) (refuse forced work **without occupational-disease protection measures**, and 违章指挥). Suggested en: "workers may refuse instructions that breach safety rules or forced work without occupational-disease protection (Art. 39)". Suggested zh: 劳动者有权拒绝违章指挥和强令进行没有职业病防护措施的作业（第三十九条）。
- Art. 36 (copy of the file on leaving) exists in the Law as well and agrees with Order 5 Art. 31.

### B10. China: State Council Order 352 (chemical-plant-operator)
- Current: "For toxic substances the employer must use non-toxic substances where possible and otherwise prefer low-toxicity ones, and provide ventilation and isolation of high-toxicity work (Order 352, Arts 4, 11)."
- Verdict: **correct**. Art. 4: 应当尽可能使用无毒物品; 需要使用有毒物品的，应当优先选择使用低毒物品. Art. 11: ventilation devices; high-toxicity workplaces isolated from others; emergency exits and spill areas. Version read: amended 2024-12-06 (valid from 2025-01-20), same article numbers.
- Extra supported point: Order 352 Art. 38 also says 禁止因劳动者依法行使正当权利而降低其工资、福利等待遇或者解除、终止与其订立的劳动合同 (a prohibition rather than "void" wording). I saw it within the rights list that ends with items (5) and (6), and the article number is not confirmed in this pass.

### B11. China: "Under the Law ... the employer is the responsible party for preventing occupational disease" (asbestos-demolition, carpenter-joiner and others, 9 files)
- Current: "(Order No. 5, Art. 4 and Art. 27) ... prefer new technology and materials that replace hazardous ones".
- Verdict: **correct**. A direct law reference is also available: Law Art. 5 (employer sets up responsibility system and bears responsibility) and Art. 6 (head of unit responsible).

## C. Summary table

| Statement | Verdict |
|---|---|
| `retaliation_eu` | needs change (Art. 11(4) protects safety representatives and designated workers, not every worker) |
| `retaliation_us` | correct, add 30-day figure and note on government employees |
| `retaliation_cn` | needs change (law says the act is void (无效); drop unverified 12345 reference; note 2026 amendment) |
| `q_intro` | needs change ("right to ask" is not general) |
| `q1`-`q6` | correct |
| `protect_employer_first` | correct |
| `h_rights` | needs soft change (protection is conditional) |
| `rights_placeholder`, `pat_not4`, `method_*` | no legal claim / fine |
| rights.eu "employer must ... provide health surveillance (Art. 14)" | needs change (Member States arrange it) |
| rights.eu Arts 4, 5, 10, 11, asbestos Arts 6 and 11, Euratom Arts 5 and 9 | correct |
| rights.us general duty clause | correct |
| rights.us individual 29 CFR standards | cannot verify here (out of scope) |
| rights.cn Order 5 articles | correct |
| rights.cn Law articles 22, 23, 26, 33-35, 39 | correct for 2018 text; cannot verify post-2026 amendment |
| rights.cn Order 352 Arts 4 and 11 | correct |

## D. Safe neutral fallbacks (where a statement cannot be verified)
- en: "Many countries protect workers who raise safety concerns; ask your union or labour inspectorate."
- zh: 许多国家保护提出安全健康问题的劳动者；可向工会或劳动监察、卫生健康主管部门咨询。
- For China pending the 2026 text: en "China's occupational disease law protects workers who lawfully exercise their health-protection rights; the law was amended in November 2026, so check the current text or ask your union." zh: 《职业病防治法》保护依法行使职业卫生保护权利的劳动者；该法于 2026 年 11 月修改，请核对现行文本或咨询工会。

## E. Open items for the coordinator
1. Read the 2026-11-06 NPCSC decision (npc.gov.cn or people.com.cn hosts) to check whether Art. 39 and the numbering of Arts 22-36 changed. Those hosts are outside this session's allowed network.
2. Decide whether to keep any reference to the 12345 hotline (no legal basis found).
3. The 2004/37 Annex I and "1A or 1B" scope statements were not re-read from the amended text in this pass.
