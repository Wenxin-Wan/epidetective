# Work and cancer / 工作与癌症: concept memo for the role panel (round 1)

Status: draft for review, 2 December 2026. Nothing here is built yet. The job and agent
examples below are illustrative and still to be verified.

## 1. Why
About 100,000 people die each year in the EU from cancers caused by work (EU-OSHA). Most of
these cancers are never recognised as occupational: France recognises under 2,000 a year,
well under 1% of the estimated cases. People search by job ("hairdresser cancer",
"理发师 致癌"), not by chemical name, and no free tool links a job, in plain words, to the
cancer-causing agents in that work, IARC's evidence, the legal limits, what protects
people, and the route to recognition.

EpiDetective is a personal, non-commercial project by a cancer epidemiologist. It already
explains IARC's evidence for 185 agents and 68 cancer types in the Cancer Evidence
Explorer. The new section turns that evidence around: it starts from the work people do.

## 2. Who it is for (version 1)
- **Workers**, current and former, including people with little schooling or poor English.
- **Safety representatives and unions**, who need a citable sheet to raise exposure with an employer.
- **Clinicians** (occupational physicians, GPs, oncologists) who have two minutes to ask about work.
- **Patients and families** asking "could my work have caused this?"

Languages: English and Chinese. Rules and recognition: European Union, United States, China.

## 3. What it will not do
- Estimate anyone's personal risk or say what caused a person's cancer.
- Say whether someone is eligible for compensation, or give legal or medical advice.
- Store or send anyone's work history: anything personal stays in the visitor's own browser.
- Replace official lists, exposure records or occupational health services: it links to them.

## 4. Pages
1. **Hub** "What's in your work?": a search box (jobs, tasks, products: "welder",
   "cutting stone", "hair dye", "电焊", "夜班"); browse by job (A–Z and by sector), by agent,
   by cancer site; four doors: *I work / worked here*, *I'm a safety rep*, *I'm a clinician*,
   *I or someone close has cancer*.
2. **Job page** (about 40 at launch). Example sketch, *Welder*:
   - Plain summary: "Welding produces fumes and ultraviolet light. IARC classes welding fumes
     and the UV from welding as known causes of cancer (Group 1)."
   - **What in this work can cause cancer**: one row per agent: name, IARC label (Known /
     Probable / Possible cause), which cancers (established / suspected), how the exposure
     happens in this job ("welding stainless steel releases chromium VI and nickel"), and the
     strength of the job link: *IARC evaluated this job itself* / *commonly present in this
     work* / *only in certain tasks*.
   - **What protects you**: in order of what works best: remove or replace the agent; extract
     the fumes at source; organise the work; protective equipment last. Each point short;
     links to official guidance (EU-OSHA, NIOSH/OSHA, Chinese national guidance).
   - **Limits where you work**: a small switch *EU / US / China* showing the legal exposure
     limit for each agent where one exists, with its source and last-checked date.
   - **If you worked here in the past**: cancers often appear 10 to 40 years after exposure;
     what to tell a doctor; link to the patient pathway.
   - **Questions to ask your employer** (for workers and reps): "Which products we use
     contain carcinogens?", "Has exposure been measured?", "Can it be replaced?", "Is there
     extraction at source?", "Are exposures recorded?"
   - **Sources**: IARC volume and year for every agent, plus the exposure sources for every
     job–agent link.
   - **Print**: the page prints as a one-page A4 sheet (the safety rep's sheet).
3. **Agent-at-work page** (e.g. *Crystalline silica*): which jobs and tasks, which cancers,
   limits by jurisdiction, what protects, link to the full evidence in the Cancer Evidence
   Explorer.
4. **Cancer-site lookup**: e.g. *bladder* → agents with established or suspected links →
   jobs where they occur.
5. **Clinician card** (printable): three questions to ask (current job; longest-held jobs;
   dust, fumes, chemicals, radiation or night work?), a table *cancer site → agents → typical
   jobs*, and what to do next (refer to an occupational disease consultation, record the work
   history, recognition routes by jurisdiction).
6. **"Could my work have caused my cancer?"** (patients and families): five steps:
   (1) list every job you have had, including short and part-time work, and what you handled;
   (2) check them here (a private checklist in the browser: pick your past jobs and see the
   agents IARC links to those jobs and to your type of cancer; nothing is stored or sent);
   (3) take the printed list to your doctor and ask for an occupational disease consultation;
   (4) how recognition works where you live (EU, US, China), with official links and a
   warning that time limits apply; (5) who can help (unions, patient associations, official
   advice services). It never says "your work caused your cancer" or "you are eligible".
7. **Methods and sources**: how jobs were coded (ISCO-08, ESCO, US SOC, Chinese occupational
   classification), how links were rated and checked (two independent passes), versions,
   change log, downloadable data.

## 5. Wording principles
- **Hazard box on every page** (draft): "IARC, the WHO's cancer agency, has judged that these
  agents can cause cancer in people. That says how sure the evidence is, not how likely you
  are to get cancer. Your own risk depends on how much you were exposed, for how long and how
  long ago, and on other things such as smoking. Many people who worked with these agents
  never get cancer, and some cancers have no known cause."
- **Labels**: *Established link* (sufficient evidence in people) and *Suspected link*
  (limited evidence), as in the Cancer Evidence Explorer. "Suspected" means uncertain, not
  safe.
- Short sentences, everyday words, the job's own vocabulary ("fumes", "dust", "hair dye");
  chemical names explained once.
- Never blame the worker; prevention is the employer's legal duty in all three jurisdictions.

## 6. Open questions for the panel
1. On a job page, order agents by strength of evidence, or by how common the exposure is in
   that job?
2. Show *suspected* (limited-evidence) agents to everyone, or behind a "show all" toggle?
3. Three jurisdictions: is a switch enough, or should the page guess from the language
   (zh → China) and let people change it?
4. The private checklist for patients: useful, or intrusive and frightening?
5. Should job pages name everyday products (e.g. "engineered stone worktops")?
6. What would make you trust it, cite it, or hand it to someone?
7. For Chinese readers: which words do people actually use (职业病, 职业性肿瘤, 致癌物…), and
   what is realistic about recognition (职业病诊断, 工伤认定) for migrant workers (农民工)?
