# Panel round 1: synthesis and decisions

Nine role-played reviews of `concept.md` (2 December 2026): occupational epidemiologist,
occupational hygienist, occupational physicians (France, China), union safety rep, workers
reading English (hairdresser, welder-mechanic, agency worker), Chinese workers (furniture
spray painter, electronics assembler), patients and families, risk-communication and legal
reviewer. These are simulations; real-user tests remain a go-live gate.

Status of each decision: **adopted** (coordinator, applies from now), or **owner** (needs
the owner's answer).

## Where the panel agreed (adopted)
1. **The patient checklist must never pair a person's jobs with their cancer.** Raised as
   high risk by five reviewers. New design: "Prepare a list of your past jobs for your
   doctor". The visitor records jobs, years, tasks, products handled and protection used;
   the printout lists, for each job, the agents linked *in general* to that job. No cancer
   input, no overlap, no ranking, no score. Privacy line next to the print button: "This
   list stays on this device. Nothing is saved, sent or counted. If you print or share it,
   it contains what you wrote." The cancer-site → agents → jobs table stays general
   reference (clinician card and cancer-site pages).
2. **Suspected links are shown to everyone, never hidden,** visually distinct, defined in
   place: "Suspected link: some evidence in people, not enough to be sure. It does not mean
   safe." Labels stay those of the Cancer Evidence Explorer (Established / Suspected link;
   zh 已确认关联 / 疑似关联) with the plain definition beside them.
3. **Job pages are split by how the link is documented**, not one mixed list:
   (A) *IARC evaluated this work itself* (e.g. painter, hairdresser);
   (B) *Agents documented in this work* (exposure data: IARC exposure sections, CAREX, JEMs,
   exposure surveys), each with a prevalence band where a source gives one ("most",
   "some", "few" workers) or "not quantified";
   (C) *Only in certain tasks*, attached to the task.
   Within a block, order by strength of evidence (Group 1, 2A, 2B; established before
   suspected) with a "common in this job" tag where data support it.
4. **Tasks are the unit for exposure and protection** (hygienist): each job page lists its
   main tasks; agents and controls hang on tasks; the job page is the roll-up.
5. **Lead with action:** right after the summary, a short "What protects you" box (top three
   measures, employer duties first); the full table follows. "Change how the work is done"
   instead of "organise the work". Masks: "an ordinary dust mask does not stop vapours or
   fine dust; respirators need fitting and training".
6. **Two hazard boxes.** Job, agent and rep pages: "IARC says these agents can cause cancer
   in people. That tells you how sure the evidence is, not how likely you are to get cancer,
   which depends on how much, how long and how long ago. Because harm is possible, exposure
   should be kept as low as it can be." Patient pages add: "Many people exposed never
   develop cancer. This page cannot tell you whether work caused anyone's cancer; a doctor
   who knows your full history can discuss that." (The safety rep's point: the reassuring
   sentence must not sit on the sheet put on a management table.)
7. **Absence is not safety:** every job page says "the job title alone does not tell your
   exposure" and "an agent or job missing here may simply not have been studied"; jobs and
   agents not evaluated say so explicitly.
8. **Limits:** one jurisdiction at a time (no side-by-side comparison); each value with
   averaging time, fraction, legal status (binding / recommended), year, source and
   last-checked date; caption on every table: "A limit is a legal maximum, not a safe level.
   For cancer-causing agents, exposure should be kept as low as possible." Empty cell: "No
   specific limit; the general duty to prevent or reduce exposure still applies." US note:
   many OSHA limits date from 1971; NIOSH values are recommendations. No ACGIH values.
9. **Jurisdiction:** explicit switch EU / US / China (+ "elsewhere": pointer to the national
   authority and the ILO), remembered only in the browser. Chinese pages preselect China;
   English pages ask on first use. Labels always say which jurisdiction a value belongs to.
10. **Recognition lists per agent:** for each agent, whether it is on the legal list in each
    jurisdiction (China: 《职业病分类和目录》 occupational tumours; EU: the European schedule
    recommendation, non-binding; US: no federal list, programmes for specific groups). The
    Chinese physician rated the "Group 1 = I can claim" misreading as the highest risk.
11. **China pathway written for real conditions:** 职业病诊断 → 工伤认定 → 劳动能力鉴定;
    what usually blocks recognition (no labour contract, subcontracting chains, employer
    gone, no monitoring records, long latency); evidence worth keeping (pay records,
    WeChat transfers, work badge, coworkers' contacts, photos); time limits with the
    official text; free help (12333, 12320, 12348, 工会, 法律援助). Honest that it is hard; no
    personal advice; never suggests the site helps with disputes.
12. **Deadlines:** give the official number where one national rule exists (e.g. China's
    one-year 工伤认定 window for the worker), with the link and "deadlines can be short, ask
    now"; where rules vary (US states, EU member states) say so.
13. **Safety reps:** the job sheet prints with a citation block (title, version, date, URL),
    the employer's legal duties in plain terms per jurisdiction with the legal reference
    (quoting law, not giving advice), and "Questions to ask" framed with "you have the right
    to ask; your safety rep or union can ask for you" plus anti-retaliation pointers. Chinese
    version adds 工会 and the local health authority (卫健部门) / 12345 as routes.
14. **Products:** name generic product classes tied to tasks and backed by an IARC or
    regulator source ("hair dye", "engineered stone worktops", "diesel exhaust", 天那水 as a
    solvent mixture with care), never brands, manufacturers or employers; "some products of
    this type contain…"; for mixtures, "check the safety data sheet (SDS / 安全技术说明书)".
15. **Method page = credibility:** publish the link-rating protocol: documentation tier on
    every row (T1 IARC evaluated the occupation; T2 IARC exposure data or authoritative
    exposure assessment such as CAREX/JEMs/national surveys; T3 measurement literature; T4
    expert judgement, avoided at launch), coding (ISCO-08 4-digit + industry where it
    matters; ESCO as vocabulary; lossy SOC / Chinese crosswalks flagged), period caveat
    ("exposures in past decades were often higher"), versioned data, change log, how to
    cite, named human reviewers, DOI after launch.
16. **Legal and provenance layer:** "Personal project, not an IARC or WHO product; views are
    the author's own" near the top of the hub and on every printout; terms of use, privacy
    statement (no analytics, checklist browser-only), corrections and takedown contact; no
    logos. Distress and helpline signposting on patient pages.
17. **Chinese pages mobile- and WeChat-first:** light pages, large text, no login,
    screenshot-friendly summary card at the top of each job page; colloquial 工种 and
    product words in search (油漆工, 喷漆, 打磨, 电焊, 焊锡, 天那水, 香蕉水, 洗板水, 白电油,
    夜班…). Wording: 接触 for exposure in worker text; 用人单位 formal / 厂里、老板 in plain
    text; 职业性肿瘤 (legal list) vs 与工作有关的癌症 (broader); IARC classes as
    对人类致癌（1类）/ 很可能致癌（2A类）/ 可能致癌（2B类）, aligned with the explorer's existing
    Chinese labels; avoid the label 农民工 in page text, 患癌风险 as a number, 毒/剧毒 as a
    blanket word, "TLV", promises of 赔偿.
18. **Clinician card:** one self-contained A4 page: three questions, the cancer-site → agents
    → typical jobs table, latency ranges by cancer site with sources, referral line ("refer
    to an occupational disease consultation"), and "not screening advice".
19. **Coverage additions for D2:** metalworking beyond welding (machinist, grinder,
    maintenance: metalworking fluids, mineral oils), furniture spraying and sanding,
    electronics assembly, shoe and bag gluing (benzene), textiles; a short note for agency
    and temporary workers (who is responsible; keep your own record).

## For the owner
- **France within the EU block?** The French occupational physician asked for French
  detail (tableaux, CRRMP, deadlines, post-exposure follow-up, FIVA) because recognition in
  the EU is national. The scope chosen was EU-level. Recommendation: add France as the first
  national detail inside the EU block (the owner works in Lyon; other member states get the
  directory link). Germany and the UK (raised by an agency worker) stay for later.
- **Human reviewers before launch:** at least one occupational physician or hygienist to
  review the French/EU, US and Chinese content they know, and native review of all Chinese
  text (owner or a named reviewer). Their names would appear on the method page.
- **IARC clearance:** written confirmation on outside activity and use of IARC content, as
  in the plan; the legal reviewer recommends it before launch.

## Out of scope for version 1 (noted)
French, Spanish and other languages (asked by the safety rep and the hairdresser); the UK;
audio or video explainers; numeric risk estimates (asked by the welder; contrary to the
hazard framing).
