#!/usr/bin/env python3
"""Version 1.3: wording fixes found while the pages were translated (3 Dec 2026).

    python3 scripts/workplace/v13_text_fixes.py        (re-runnable; a second run changes nothing)

The translators returned every text they could not understand. Each was a fault in the English or Chinese
source, visible on the live pages:

  - six lines under the China route on the patients page were Chinese in both languages, and one ended with
    a researcher's note; they now have an English text and a Chinese text
  - research shorthand shown to readers ("D3", "in this batch", "the explorer", "summed by D7 agent")
  - a task name that carried "(added by D3)"
  - the four national help lines for China had a Chinese name only; they now have an English name too
  - job names in the search list that were cut short or not understandable
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(ROOT, "research", "workplace")

COVERS_EN = [
    "Diseases listed in the Occupational Disease Classification and List; the result is an occupational disease diagnosis certificate. Basis: Articles 6, 7, 19 and 30 of the Diagnosis and Appraisal Measures.",
    "First appraisal at the level of a city divided into districts; a second appraisal at provincial level is final. Articles 34 and 35 of the Diagnosis and Appraisal Measures.",
    "A worker who “has an occupational disease” must be recognised as having a work injury (Work-Injury Insurance Regulation, Article 14(4)); the social-insurance department does not investigate again an occupational disease diagnosis certificate obtained according to law (Regulation, Article 19; Recognition Measures, Article 13).",
    "Ten disability grades (grade 1 is the most severe) and three grades of loss of self-care; the employer, the worker or a close relative applies to the work-capacity appraisal committee of the city divided into districts (Work-Injury Insurance Regulation, Articles 21 to 29).",
    "Work-injury medical care, unchanged pay and benefits during the paid treatment period, assistive devices, a lump-sum disability payment (27 months of the worker’s own pay for grade 1, down to 7 months for grade 10), a disability allowance, a lump-sum death benefit (20 times the national per-person disposable income of urban residents in the previous year), and others (Work-Injury Insurance Regulation, Articles 30 to 41). Exact amounts follow the rules of the pooling area.",
    "Employer not insured: the employer pays, by the items and standards of the Work-Injury Insurance Regulation (Article 62). No business licence, or licence revoked: that employer pays a one-off compensation not lower than the work-injury insurance benefits under the Regulation (Article 66). Employer dissolved, bankrupt or unable to supply records: the diagnosis institution asks the health department where the employer is located to investigate (Diagnosis and Appraisal Measures, Article 25); when an enterprise goes bankrupt, the work-injury benefit costs the employer owes are set aside according to law (Regulation, Article 43; item 18 of the amending decision). The Law on the Prevention and Control of Occupational Diseases also provides that patients whose employer no longer exists, or whose employment relationship cannot be confirmed, may apply to the civil affairs department for medical assistance; this page has not checked the article number or the current wording.",
]
NOTE_ZH = ("条文序号和现行措辞未能核对原文", "本页尚未核对其条文序号和现行措辞")

EXPLORER_EN = "the Cancer Evidence Explorer"
# (file, old English, new English, old Chinese, new Chinese)
TEXTS = [
    ("d4-controls/dry-cleaner.json",
     "Industrial laundering of hospital linen has no D3 cancer link in this batch; follow the general infection and chemical rules of the workplace.",
     "This page lists no cancer-causing agent for the industrial laundering of hospital linen; follow the general infection and chemical rules of the workplace.",
     "医院布草洗涤在本批次没有D3致癌关联；按所在单位的感染防控和化学品规定执行。",
     "本页没有为医院布草洗涤列出致癌因素；按所在单位的感染防控和化学品规定执行。"),
    ("d3-links/farmer-pesticide.json",
     "The explorer holds only the older class entry Chlorophenoxy herbicides (Vol. 41), so no cancer link is shown;",
     "The Cancer Evidence Explorer holds only the older class entry Chlorophenoxy herbicides (Vol. 41), so no cancer link is shown;",
     "探索器只有较早的“氯苯氧基除草剂”类条目（第41卷），故不显示癌症关联；",
     "本站的癌症证据探索器只有较早的“氯苯氧基除草剂”类条目（第41卷），故不显示癌症关联；"),
    ("d3-links/forestry-sawmill.json",
     "It is not in the explorer, so no cancer link is shown.",
     "It is not in the Cancer Evidence Explorer, so no cancer link is shown.",
     "探索器无此条目，故不显示癌症关联。",
     "本站的癌症证据探索器未收录，故不显示癌症关联。"),
    ("d3-links/machinist.json",
     "among the largest groups exposed to cobalt. Not in the explorer.",
     "among the largest groups exposed to cobalt. Cobalt is not in the Cancer Evidence Explorer, so no cancer link is shown.",
     "钴（2A类）本站未收录。",
     "钴（2A 类）未收录在本站的癌症证据探索器中，因此不显示癌症关联。"),
    ("d3-links/welder.json",
     "are exposed during welding, cutting or brazing. Not in the explorer, so no cancer link is shown.",
     "are exposed during welding, cutting or brazing. Cobalt is not in the Cancer Evidence Explorer, so no cancer link is shown.",
     "钴（2A类）本站未收录，因此不显示癌症关联。",
     "钴（2A 类）未收录在本站的癌症证据探索器中，因此不显示癌症关联。"),
    ("d3-links/radiation-worker.json",
     "nuclear fuel cycle and plutonium handling (added by D3)", "nuclear fuel cycle and plutonium handling",
     "核燃料循环与钚处理（D3补充）", "核燃料循环与钚处理"),
    ("d6-recognition/recognition_cn.json",
     "it pays the benefits itself on the Regulation's items and standards;",
     "it pays the benefits itself, by the items and standards of the Work-Injury Insurance Regulation;", None, None),
    ("d6-recognition/recognition_cn.json",
     "the employer pays on the Regulation's standards,",
     "the employer pays by the standards of the Work-Injury Insurance Regulation,", None, None),
    ("d6-recognition/recognition_cn.json",
     "the Regulation's deadlines run from", "the deadlines of the Work-Injury Insurance Regulation run from", None, None),
    ("d3-links/firefighter.json",
     "IARC concluded that the work of firefighting itself causes cancer,",
     "IARC concluded that the work of firefighting itself can cause cancer,", None, None),
    ("d4-controls/dye-pigment-worker.json",
     "the standard does not apply to mixtures below 0.1% (1%) of the listed substances (1910.1003(a)(2))",
     "the standard does not apply to mixtures that hold less than 0.1% of a listed substance, or less than 1% for some of them (1910.1003(a)(2))", None, None),
    ("d7-burden/burden.json",
     "(cancer rows of Table 1 summed by D7 agent)", "(the cancer rows of Table 1, added up for this page)", None, None),
    ("d7-burden/burden.json",
     "cancer rows summed by the D7 agent", "cancer rows added up for this page", None, None),
    ("d7-burden/burden.json",
     "1,879,890 (95% UR 1,835,140-1,924,640) deaths", "1,879,890 (95% uncertainty range 1,835,140-1,924,640) deaths", None, None),
]

# China: the four national help lines had a Chinese name only (text before the first bracket of the Chinese name)
HELP_EN = {
    "12320": "12320: national public-health service line (National Health Commission)",
    "12333": "12333: national human resources and social security service line (Ministry of Human Resources and Social Security): work-injury recognition, work-capacity appraisal, questions and complaints about benefits",
    "12348": "12348: national public legal-service line (Ministry of Justice): legal advice and legal aid",
    "12350": "12350: national line for reporting work-safety violations (Ministry of Emergency Management)",
}

# search names of jobs: (job id, old, new or None to take it out)
SYNONYMS = [
    ("dry-cleaner", "laundry and dry cleaning worke", "laundry and dry cleaning worker"),
    ("foundry-worker", "Central control caster", None),
    ("cook-chef", "food keeper", None),
    ("car-mechanic", "PCV technician", "bus and coach technician (PCV)"),
    ("quarry-worker", "blaster", "shot-firer (blaster)"),
]


def read(rel):
    path = os.path.join(R, rel)
    with open(path, encoding="utf-8") as fh:
        return path, fh.read()


def write(path, raw):
    json.loads(raw)                     # still valid JSON
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(raw)


def style_of(d, raw):
    """Indent and final newline of a JSON file, so that a rewrite changes only what it means to."""
    for i in (1, 2, None):
        for nl in ("\n", ""):
            if json.dumps(d, ensure_ascii=False, indent=i) + nl == raw:
                return i, nl
    return 1, "\n"


def dump(path, d, style):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(d, ensure_ascii=False, indent=style[0]) + style[1])


def js(s):
    """The text as it stands inside a JSON file written with ensure_ascii=False."""
    return json.dumps(s, ensure_ascii=False)[1:-1]


def main():
    done = []

    # 1. China: the six programme lines
    path, raw = read("d6-recognition/recognition_cn.json")
    d = json.loads(raw)
    style = style_of(d, raw)
    n = 0
    for p, en in zip(d["programmes"], COVERS_EN):
        if re.search(r"[一-鿿]", p.get("covers") or ""):
            p["covers_zh"] = p["covers"].replace(*NOTE_ZH)
        if p.get("covers") != en:
            p["covers"] = en
            n += 1
    for h in d.get("where_to_get_help", []):
        en = HELP_EN.get(h["name"][:5])
        if en and h.get("name_en") != en:
            h["name_en"] = en
            n += 1
    if n:
        dump(path, d, style)
        done.append("%d programme lines and help lines for China now in English and Chinese" % n)

    # 2. research shorthand in texts that readers see
    n = 0
    for rel, old_en, new_en, old_zh, new_zh in TEXTS:
        path, raw = read(rel)
        new = raw.replace(js(old_en), js(new_en))
        if old_zh:
            new = new.replace(js(old_zh), js(new_zh))
        if new != raw:
            write(path, new)
            n += 1
    if n:
        done.append("%d texts reworded" % n)

    # 3. job names in the search list
    path, raw = read("d2-jobs/jobs.json")
    d = json.loads(raw)
    style = style_of(d, raw)
    n = 0
    for job, old, new in SYNONYMS:
        it = next(i for i in d["items"] if i["id"] == job)
        names = it["synonyms"]["en"]
        if old in names:
            k = names.index(old)
            if new and new not in names:
                names[k] = new
            else:
                del names[k]
            n += 1
    if n:
        dump(path, d, style)
        done.append("%d job names in the search list" % n)

    print("v13_text_fixes:", "; ".join(done) if done else "nothing to do")


if __name__ == "__main__":
    main()
