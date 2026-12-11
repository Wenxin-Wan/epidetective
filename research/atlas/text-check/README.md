# Exposure atlas: record of the checks (December 2026)

This folder records how the texts and figures of the exposure atlas (`/exposure-atlas/`) were checked
before the exposure profiles went live. It holds the reviewers' findings and the editor's decisions.
It holds no third-party documents: sources are named by address, and quoted only in short passages.

The checks were made with AI models: reviewers that compared each statement with the text of its
source, and an editor that read every finding and decided what to do. This lowers the number of errors.
It is not a peer review and does not replace the reading of a specialist.

## The rule

The page may only say what a source that could be opened says.

- A statement stays only if a reviewer found each of its facts in the text of a source.
- A statement that says more than its source is reworded to what the source says, or taken out.
- A statement whose only source could not be opened is taken out, not shown unchecked.
- Every reworded statement goes to a reviewer who has not seen it before. This repeats until nothing is
  open.
- Plain words for a technical term ("moulds" for fungi, "mouth" for oral cavity) are allowed and are
  marked `gloss`.
- A number is not replaced by a different number unless a source gives it.

## Explanation texts (51 agents in 44 profiles)

The texts start from the Cancer Evidence Explorer (version 1.0, built 31 October 2026).
82 source documents could be opened and read, most of them chapters of the IARC Monographs.
67 cited documents could not be opened from the build environment (mainly pages of who.int,
ntp.niehs.nih.gov, cancer.gov, eur-lex.europa.eu and cdc.gov); they are no longer listed as sources on
the page.

| Round | What was checked | Result |
|---|---|---|
| 1 | 846 statements, split into 1,668 facts | 1,218 supported, 165 partly, 161 not found, 123 advice, 1 contradicted |
| 2 | the 334 facts open after round 1 | 179 taken out, 138 narrowed to the source, 10 found on a second search, 7 kept |
| 3 | 185 statements (open or reworded), fresh reviewers | 449 facts: 341 supported, 32 gloss, 67 partly, 4 not found, 5 advice. Editor: 88 reworded, 13 dropped, 21 findings accepted with a reason |
| 4 | the 88 statements reworded in round 3 | 300 facts: 229 supported, 32 gloss, 36 partly, 1 not found, 2 advice. Editor: 25 reworded, 11 accepted |
| 5 | the 22 statements reworded in round 4 that carried a new fact | 108 facts: 96 supported, 7 gloss, 4 partly, 1 advice. Editor: 4 reworded, 9 accepted |
| 6 | the 4 statements reworded in round 5 | 29 facts: 27 supported, 2 gloss. Nothing open |

The one contradiction of round 1: IARC Monographs Volume 109 prints the lung cancer result of the ESCAPE
study as a hazard ratio of 1.18 "per 10 µg/m3" of PM2.5. The paper's abstract (PMID 23849838) says per
5 µg/m3. The atlas follows the paper.

Other checks on the profiles:

- **Lists of cancers.** For each of the 51 agents, the cancers listed as "established" and "suspected"
  were compared with IARC's list of classifications by cancer site (sufficient and limited evidence in
  humans). All agree. The tobacco profile lists the cancers of smokers only; the list also has cancers
  in the children of smokers (parental smoking), which the profile does not show.
- **European Code Against Cancer.** The recommendations shown with a profile come from the Explorer.
  Recommendation 12 was removed from the Epstein-Barr virus profile: its text names hepatitis B, HPV,
  hepatitis C, HIV and Helicobacter pylori, not Epstein-Barr virus.

## Fact cards and stories (18 cards)

69 statements and 18 summaries, from 37 sources. 31 statements had the full article on disk, 21 the
abstract only, and 17 a source that could not be opened.

- First check: 205 facts: 151 supported, 3 gloss, 19 partly, 12 not found, 2 contradicted, 18 repeat a
  statement that could not be checked.
- 18 statements were corrected (`cards-changes.json`). Examples: the Mekong ranking had left out Viet
  Nam; a note said the north-east of Thailand had not been analysed separately, and the source does
  analyse it; "banned ... mesothelioma still appears decades later" went beyond the abstract.
- Second check of the 18 corrected statements: 59 facts: 54 supported, 2 gloss, 2 partly, 1 not found.
  The two partly supported sentences were aligned with their abstracts. The fact not found (the United
  Kingdom's 1999 ban on Aristolochia) has a source that could not be opened.
- The "not found" facts in story summaries are figures computed from the atlas's own layers (for
  example the number of countries with a vaccine in the schedule). They were recomputed from the data
  files and all match.

Not checked, because the source could not be opened: see `cards-not-checked.json` (17 statements: WHO
fact sheets on schistosomiasis, hepatitis B and household air pollution, the WHO HTLV-1 page, a UNODC
report, a PAHO news release and a UK regulator's notice), and the world totals of asbestos use in the
asbestos story (US Geological Survey).

## Map data and computed figures

Scripts in `scripts/atlas/`:

- `check_layers.py` checks every layer file (country codes, years, ranges, counts) and recomputes the
  headline figures of every map (median country, highest, lowest) with the page's own rules. A browser
  test compares them with what the page prints: 40 measures, no difference.
- `build_night_work.py` rebuilds the night-work layer from Eurostat's file (`lfsa_ewpnig`).

What the checks found and what was done:

- **Asbestos use.** 79 figures were below zero: years in which a country exported more than it produced
  and imported. Such years are now left blank on the map and kept in the download. Three territories
  with no figures were removed from the layer.
- **Night work.** 19 figures differed from Eurostat's current file (France 2023, Iceland 2025, Malta
  2021 to 2025, Montenegro 2019 and 2020) and 9 were missing (Montenegro 2021, 2023 and 2025). The
  layer was rebuilt. Eurostat marks a break in the series in 2021 and has no figures for 2022 and
  2024; the map now says so.
- **Notes added to maps**: hepatitis B vaccine (0% in four countries where WHO records a partial
  introduction only), outdoor work in the sun (very steep changes in some national estimates), alcohol
  (2024 repeats 2023 in every country, so the map opens on 2023).
- The 14 layers from the WHO Global Health Observatory and the 6 from the Global Burden of Disease
  study could not be compared with their sources again from the build environment.

## Files

| File | Content |
|---|---|
| `sources.json` | every cited source: address, label, whether it could be opened |
| `round1-verdicts.json` | round 1: every statement, its facts, verdict, source and short quote |
| `round2-rewrites.json` | round 2: decision per open fact (kept, found, narrowed, cut) |
| `round3-verdicts.json` … `round6-verdicts.json` | the later rounds |
| `round3-decisions.json` … `round5-decisions.json` | the editor's decisions, with the source passage for each rewording |
| `held-back.json` | the 179 facts taken out in round 2, with the reason |
| `final-texts.json` | every statement: original wording and final wording |
| `cards-round1-verdicts.json`, `cards-round2-verdicts.json` | the two checks of the fact cards |
| `cards-changes.json` | the 18 corrected card statements: old, new, source passage |
| `cards-not-checked.json` | card statements whose source could not be opened |

Source keys in the verdict files (`103ef237aef6` and the like) are listed in `sources.json`. Quotes
from PDF sources may look broken: the files were converted from two-column pages, and a reviewer had to
copy the text exactly as it stood.
