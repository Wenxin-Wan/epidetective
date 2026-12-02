# Brief: build the "Work and cancer" section (version 1, en + zh)

You build the section in the main site repository `/home/user/epidetective` (branch
`claude/charming-noether-voz40f`). Do NOT commit, push or publish; the coordinator does that
after review. Read first: `/root/.claude/plans/logical-inventing-reddy.md` (the approved
plan), `research/workplace/panel/round1/decisions.md` (the design decisions: follow them),
`research/workplace/schemas.md` (research data formats), `README.md` and `build_site.py`
(how the site is built: study `main()`, the posts loop for nested pages, `url()`,
`abs_url()`, `tool_link()`, `write_sitemap()`, `fill()`, `render_work()`), and
`templates/work.html`, `templates/post.html`, `site.css`.

## Ground rules
- The site is a personal, non-commercial project by a cancer epidemiologist. No external
  requests (no CDNs, fonts are self-hosted), no analytics, no cookies.
- Build stays deterministic and keeps its existing checks (5-language key parity of
  `i18n/*.json`). Do not change any existing page's content except: the menu entry, the
  home-page card, and the hub notice described below.
- The research data are drafts that are still being verified. Everything you build stays
  behind `WORKPLACE_PUBLISHED = False`: every workplace page carries
  `<meta name="robots" content="noindex">`, and none is added to `sitemap.xml`. When the flag
  is True, pages lose noindex and enter the sitemap with en/zh alternates.
- Every script lives in the repo under `scripts/workplace/` (an earlier pipeline was lost
  when a scratch folder was wiped).

## 1. Data assembly: `scripts/workplace/build_workplace_data.py`
Reads the research dossiers and writes `data/workplace/workplace.json` (committed, read by
`build_site.py`). Inputs:
- `data/workplace/explorer_agents.json` (agents, IARC groups, cancers with evidence, names
  en/zh, context texts; source of truth for evidence).
- `research/workplace/d2-jobs/jobs.json` (job profiles: names, synonyms, codes, tasks in
  `notes.main_tasks`, sector, product terms).
- `research/workplace/d3-links/<job>.json` (job × agent links: type, tier, prevalence, period,
  tasks, products, how en/zh, sources). Some files will arrive while you work; use what exists.
- `research/workplace/d4-controls/controls.json` (may not exist yet: handle absence; show a
  draft placeholder, never invent protection advice).
- `research/workplace/d5-limits/limits_{eu,us,cn}.json` (only rows with `verified: true` may be
  shown; others count as "not yet checked").
- `research/workplace/d6-recognition/recognition_{eu,fr,us,cn}.json`.
- `research/workplace/d7-burden/burden.json` (only verified items).
- `research/workplace/verify/status.json` (optional, from the verification passes: per link
  `{"<job>|<agent>": "confirmed|disputed|rejected"}`). With `--publish`, include only links
  whose status is `confirmed`; without it include all and mark unconfirmed ones `draft`.
Output: one JSON with `meta` (version, built date, explorer snapshot hash, counts), `jobs`,
`agents` (only those linked to at least one job, enriched with limits and recognition per
jurisdiction), `cancers` (site → agents → jobs reverse index), `recognition`, `burden`,
`sources` (deduplicated, numbered). Keep it reasonably small (no raw source dumps).

## 2. Validator: `scripts/workplace/validate_workplace.py`
Fails (exit 1) on: unknown agent ids (vs the snapshot), invalid ISCO codes (4 digits), links
without a source, unused or duplicate sources, missing en or zh text in published items,
regulatory items older than 12 months (`last_checked`), pages unreachable from the hub,
duplicate slugs. Prints a short report.

## 3. Strings
- Workplace UI strings in `i18n/workplace/en.json` and `i18n/workplace/zh.json`, parity
  enforced between the two by the build (same style as the main check).
- In the main `i18n/{en,zh,fr,es,ru}.json` add only: the menu label (`nav_work`: en "Work and
  cancer", zh "工作与癌症", plus fr/es/ru translations), and for fr/es/ru the hub notice
  ("The job lookup is available in English and Chinese" in each language, linking to the en
  and zh hubs). Run `scripts/generate_pages_yml.py` if keys are added (see README).
- Chinese wording rules: decision 17 of decisions.md (接触 not 暴露 in worker text; 用人单位
  formal / 厂里 plain; IARC classes as 对人类致癌（1类）/ 很可能致癌（2A类）/ 可能致癌（2B类）, aligned
  with the explorer's Chinese labels: check `data/workplace/explorer_agents.json` and the
  explorer for the exact terms; evidence labels 已确认关联 / 疑似关联; never 农民工 in page text).

## 4. Pages (en and zh only; slugs identical in both)
Model the loop on the posts loop in `main()` (nested folder, `../` prefixes). URLs:
- Hub: `work.html` (en) and `zh/work.html`: new template `templates/work-hub.html`; fr/es/ru
  keep `templates/work.html` with the notice added at the top.
- Job pages: `work/<job-id>.html`; agent pages: `work/agent/<slug>.html` (explorer slug);
  `work/cancers.html` (cancer site → agents → jobs, general reference); `work/clinician.html`;
  `work/patients.html`; `work/method.html` (method, sources, versions, change log, terms of
  use, privacy statement, corrections contact, how to cite, data download).
- Language switcher on workplace pages: en ↔ zh only, plus a quiet link to the other
  languages' hub.

### Hub (`work-hub.html`)
H1 "Work and cancer" / "工作与癌症"; one-line purpose; "Personal project, not an IARC or WHO
product" line; a search box (type-ahead, works on jobs, synonyms, tasks, product words and
agent names, en + zh; Chinese matches by substring); four role doors (I work / worked in
this job · I'm a safety rep · I'm a clinician · I or someone close has cancer, including
someone who has died); browse jobs by sector; browse by agent (reuse the existing
68-agent sector tables via `render_work()`); one framing line with a verified burden figure
and its source; the short hazard box.

### Job page (`work-job.html`), in this order (decisions 3–8, 13, 15)
1. H1 job name; synonyms; screenshot-friendly summary card (job, number of agents per block,
   top three protective measures).
2. Hazard box, job version (decision 6, first text).
3. "What protects you": top three measures, employer duties first (from D4; draft
   placeholder until D4 exists).
4. Block A "IARC evaluated this work itself" (links of type `iarc_occupation`).
5. Block B "Agents documented in this work" (`exposure_sources`): per row: agent (link to
   agent page), IARC label with group, cancers split established / suspected with the
   inline definition of "suspected" (decision 2), how the exposure happens, prevalence band
   ("most / some / few workers" or "not quantified"), period badge (current / mainly past),
   documentation tier badge (T1/T2/T3 with a short tooltip), source numbers.
6. Block C "Only in certain tasks" (`task_specific`), grouped by task.
7. Main tasks of the job (each with its agents).
8. Limits: jurisdiction switch EU / US / China / elsewhere (radio group; choice remembered
   in localStorage only; zh pages preselect China; en pages ask on first use; without JS all
   three sections are visible). One jurisdiction at a time, never side by side. Each value
   with averaging, fraction, legal status (binding / recommended), year, source, last checked.
   Caption on every table: decision 8. Empty: "No specific limit; the general duty to prevent
   or reduce exposure still applies." US note about 1971 PELs and NIOSH recommendations.
9. Recognition where you work: per agent, whether it is on the legal list (China catalogue
   items; France tableaux numbers; EU schedule entries; US programmes where relevant), with
   "IARC classification is not the legal test" and a link to the patients page.
10. "If you worked here in the past": latency in plain words, what to tell a doctor, link to
    the patients page.
11. "Questions you can ask": decision 13 framing (right to ask; your safety rep or union can
    ask for you; anti-retaliation pointers per jurisdiction; zh adds 工会, 卫健部门, 12345).
12. "Absence is not safety" lines (decision 7).
13. Sources (numbered, with IARC volume and year) and a citation block (title, version,
    date, URL).
Print (`@media print`): one A4 sheet with header (title, version, date, URL, personal-project
line), hazard box, agents table, protection, limits for the selected jurisdiction,
questions, short sources; no navigation.

### Agent page (`work-agent.html`)
Name (en/zh), IARC label and cancers (from the snapshot), jobs where it occurs (with link
type and tier), tasks, limits by jurisdiction (same switch), recognition listing per
jurisdiction, link to the full entry in the Cancer Evidence Explorer via
`tool_link("cancer", "exposure", id, lang)`.

### Cancers page, clinician card, patients page, method page
- `cancers.html`: cancer site → agents (established / suspected) → jobs; general reference.
- `clinician.html`: one A4 card (decision 18): three questions; the cancer-site table;
  latency as a general statement until a sourced latency table exists (leave a data hook);
  referral line; "not screening advice".
- `patients.html` (decisions 1, 6, 11, 12, 16): title "Could my work and my cancer be
  linked? Prepare a list for your doctor"; "what this page is not" at the top; five steps;
  the private list tool: visitor adds jobs (pick from the dataset or free text), years,
  tasks, products, protection; the printout lists, per job, the agents linked in general to
  that job. No cancer input, no matching, no ranking, no score. Privacy line next to the
  print button (decision 1 text). localStorage only, clear button, nothing in the URL, no
  network calls. Then the pathway by jurisdiction (EU general + France detail, US, China, from
  the recognition files: steps, deadlines with official links, "deadlines can be short, ask
  now", help and helplines) and distress signposting.
- `method.html`: decision 15 and 16 content.

## 5. Front end
- `assets/workplace/work.css` (or additions to `site.css` under a clear section) using the
  site's tokens; mobile-first; zh pages with larger base text; visible focus; print styles.
- `assets/workplace/work.js`: vanilla, no dependencies; progressive enhancement (all content
  readable without JS). Search index `assets/workplace/search-{en,zh}.json` generated by the
  build.
- JSON-LD: job pages as WebPage about a schema.org `Occupation` (with ISCO-08 code as
  `occupationalCategory`); agent pages as WebPage.

## 6. Menu and home page
Add "Work and cancer" to the main menu (header and footer menus in every template) pointing
to the language's `work.html`, and a card in the home page's tools section (en/zh link to the
new hub; fr/es/ru to their hub with the notice). Do not otherwise change the home page.

## 7. Checks (run all, report results)
- `python3 scripts/workplace/build_workplace_data.py`, `python3 scripts/workplace/validate_workplace.py`,
  `python3 build_site.py` (must pass), and a second build that produces identical files.
- `git status` / `git diff --stat`: outside the new files, only the menu, home card, hub
  notice, i18n keys, `.pages.yml`/CMS meta and regenerated pages may change; the sitemap must
  not gain workplace URLs while unpublished.
- Playwright (installed: `require('playwright')`, `chromium.launch()`; never run
  `playwright install`; serve the repo with `python3 -m http.server 8793 --bind 127.0.0.1`):
  en and zh, 1440×900 and 390×844: hub, two job pages with the most data, one agent page,
  cancers, clinician, patients (add two jobs to the private list and print preview), method.
  No console errors, no horizontal overflow, no request to any other host, noindex present.
  Save screenshots to `/tmp/claude-0/-home-user/ed00db8a-2618-5cc9-a780-66d0704d3a90/scratchpad/work-shots/`
  as `<page>-<lang>-<desk|phone>.png`; also `page.pdf()` A4 of one job page and the clinician
  card (report page counts). Look at the screenshots and refine at least twice.
- Stop your server when done.

## Report back (brief)
What you built (files), decisions where this brief left room, what is placeholder because data
is missing, check results, screenshot paths, and anything the coordinator must decide.
