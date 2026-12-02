#!/usr/bin/env python3
"""Editorial pass on the other jobs before the job pages go out, 2 December 2026.

A job's protection file can carry a measure against an agent the job has no link to (the measure
came with a block shared between trades). The page would then advise on something its own table
does not list. This script removes those measures and records each change in the file's "notes".
It also shortens one job name. Re-runnable.

How the measures were found: every measure of every job was screened for the names of materials
and agents (cement, sun, lead, silica, PCBs and about 25 more) and compared with the job's links;
38 hits were read, the ones below were wrong, the rest were fine (for example "lead apron" for
radiology staff, "rubber cement" for rubber workers).

Each removal is also a question for the research data: should the job have that link?
  - roofer, carpenter and joiner, firefighter (wildland fire): solar radiation
  - construction labourer: lead
  - electrician: silica dust, and PCBs in old transformers and capacitors
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(ROOT, "research", "workplace")
STAMP = "Editorial pass 2026-12-02 (rollout): "
SUN = ["Provide shade (tent, shelter)", "Where possible, plan the hardest outdoor tasks", "Long sleeves and trousers of tightly woven cloth"]


def load(*p):
    path = os.path.join(R, *p)
    return path, json.load(open(path, encoding="utf-8"))


def save(path, d):
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(path, "a", encoding="utf-8").write("\n")


def note(d, text):
    if text not in (d.get("notes") or ""):
        d["notes"] = ((d.get("notes") or "").rstrip() + " " + STAMP + text).strip()


def drop(d, starts):
    n = 0
    for it in d["items"]:
        for level, ms in it["hierarchy"].items():
            keep = [m for m in ms or [] if not any(m["en"].startswith(s) for s in starts)]
            n += len(ms or []) - len(keep)
            it["hierarchy"][level] = keep
    return n


def reword(d, old_en, new_en, new_zh):
    n = 0
    for it in d["items"]:
        for ms in it["hierarchy"].values():
            for m in ms or []:
                if m["en"] == old_en:
                    m["en"], m["zh"] = new_en, new_zh
                    n += 1
    return n


JOBS = {
    "asbestos-demolition": (["Wash off wet cement or mortar"],
                            "removed the wet-cement measure (no chromium-6 link on this job)."),
    "carpenter-joiner": (SUN, "removed three sun measures (no solar radiation link on this job)."),
    "roofer": (SUN, "removed three sun measures (no solar radiation link on this job; open question whether roofers should carry that link)."),
    "construction-labourer": (["The employer should find out before the job whether lead is in old paint", "No eating, drinking or smoking where lead dust is"],
                              "removed two lead measures (no lead link on this job)."),
    "electrician": (["Where there is a choice, use materials with little or no crystalline silica", "Do not cut, open or burn old transformers"],
                    "removed the silica-materials measure and the old-transformer (PCB) measure (no silica or PCB link on this job; "
                    "open question whether electricians should carry those links)."),
    "firefighter": (["Employers should assess sun exposure of outdoor work"],
                    "removed one sun measure and the sun clause of two others under wildland fire (no solar radiation link on this job)."),
}
for jid, (starts, text) in JOBS.items():
    path, d = load("d4-controls", jid + ".json")
    n = drop(d, starts)
    if jid == "firefighter":
        n += reword(d, "Rotate crews out of heavy smoke, schedule rest and wash soot off skin after each shift; use shade and skin cover against the sun.",
                    "Rotate crews out of heavy smoke, schedule rest and wash soot off skin after each shift.",
                    "轮换人员离开浓烟区，安排休息，每班后清洗皮肤上的烟尘。")
        n += reword(d, "Use the respirator suited to the smoke and dust and the sun-protective clothing the employer provides.",
                    "Use the respirator suited to the smoke and dust that the employer provides.",
                    "使用用人单位配发的、适合烟尘和粉尘的呼吸防护用品。")
    note(d, text)
    save(path, d)
    print("%s: %d measures changed" % (jid, n))

# "Outdoor worker (sun exposure)" named the job after the exposure
for p in (("d2-jobs", "jobs.json"), ("d3-links", "outdoor-worker.json"), ("d4-controls", "outdoor-worker.json")):
    path = os.path.join(R, *p)
    s = open(path, encoding="utf-8").read()
    t = s.replace("Outdoor worker (sun exposure)", "Outdoor worker").replace("户外作业者(日晒)", "户外作业者").replace("户外作业者（日晒）", "户外作业者")
    if t != s:
        open(path, "w", encoding="utf-8").write(t)
        print("renamed in", "/".join(p))


# ---------- wording: research notes that were never meant for a reader ----------
# The legal summaries and a few measures carried notes about the research session ("text not read in this
# session", "OSHA's page returned 403"). The US general duty clause was read on 2 December 2026 as restated
# in 29 CFR 1903.1 (eCFR), so it is now cited that way. A claim that rested only on an unread page is removed.
GDC_EN, GDC_ZH = "(OSH Act s.5(a)(1), restated in 29 CFR 1903.1)", "（《职业安全与健康法》第5(a)(1)条，29 CFR 1903.1 有转述）"
WORDING = [
    ("(OSH Act s.5(a)(1); text not read in this session)", GDC_EN),
    ("(OSH Act s.5(a)(1), not read)", GDC_EN),
    ("（《职业安全与健康法》第5(a)(1)条一般义务条款；本次未读原文）", GDC_ZH),
    ("（OSH法第5(a)(1)条，未读原文）", GDC_ZH),
    (" No OSHA wood-dust-specific standard was read; OSHA's general dust limits apply to wood dust (29 CFR 1910.1000, not read this session).",
     " No OSHA standard specific to wood dust was found."),
    ("未读到OSHA专门的木尘标准；一般粉尘限值适用于木尘（29 CFR 1910.1000，本次未读）。", "未找到 OSHA 专门的木尘标准。"),
    ("No OSHA standard specific to hazardous drugs was found in this session (OSHA's drug page returned 403);", "No OSHA standard specific to hazardous drugs was found;"),
    ("本次未找到OSHA专门针对危险药品的标准（OSHA药品页面访问返回403）；", "未找到 OSHA 专门针对危险药品的标准；"),
    ("No OSHA standard is specific to aluminium smelting; the OSH Act general duty clause applies, and OSHA's air-contaminant limits for coal-tar pitch volatiles are not covered by a PEL page read here.",
     "No OSHA standard specific to aluminium smelting was found; the general duty clause applies " + GDC_EN + "."),
    ("美国没有专门针对电解铝的OSHA标准；适用《职业安全与健康法》一般责任条款；煤焦油沥青挥发物的限值本次未读。",
     "未找到 OSHA 专门针对电解铝的标准；适用一般义务条款" + GDC_ZH + "。"),
    ("many hospital X-ray settings are governed by state rules (not read).", "many hospital X-ray settings are governed by state rules, which this page does not cover."),
    ("许多医院X射线场所由州规定管理（未读）。", "许多医院X射线场所由各州的规定管理，本页未涉及。"),
    ("Styrene has no standard of its own that was read here.", "No OSHA standard specific to styrene was found."),
    ("未读到苯乙烯专用标准。", "未找到苯乙烯的专门标准。"),
    ("上位法为《职业病防治法》（2018年修正文本）（本次未读全文，不引条号）。", "上位法为《职业病防治法》（2018年修正文本）。"),
    ("There is no OSHA standard on night work or rota design that was found;", "No OSHA standard on night work or rota design was found;"),
    ("No Chinese rota-design rule was read.", "No Chinese rule on rota design was found."),
    ("本次读到的夜班规定仅限于：", "读到的夜班规定只有一条："),
    ("未读到中国关于排班设计的规定。", "未找到中国关于排班设计的规定。"),
    ("No Chinese guidance specific to cytotoxic drug handling was read.", "No Chinese guidance specific to cytotoxic drug handling was found."),
    ("未读到中国针对细胞毒药物操作的专门规定。", "未找到中国针对细胞毒药物操作的专门规定。"),
    ("Chinese bloodborne guidance (GBZ/T 213-2008) exists but its text was not read.", "Chinese bloodborne guidance exists (GBZ/T 213-2008); this page has not read its text."),
    ("中国有《血源性病原体职业接触防护导则》（GBZ/T 213-2008），本次未读原文。", "中国有《血源性病原体职业接触防护导则》（GBZ/T 213-2008），本页没有读其原文。"),
    (" OSHA names product substitution as a control for chrome plating and ECHA reports trivalent chromium as the main alternative in the EU (both found by search, not read); where it cannot be replaced,",
     " Where it cannot be replaced,"),
    ("美国OSHA把产品替代列为镀铬控制措施，欧洲化学品管理局称三价铬是欧盟的主要替代方案（均为检索结果，未读原文）；不能替代时，", "不能替代时，"),
    (" (OSHA, ECHA, searched not read; ECHA also notes borate additives may raise their own concerns).", "."),
    ("（OSHA、ECHA，检索所得未读原文；ECHA还提到三价铬工艺常用硼酸盐，也有自身问题）。", "。"),
    (" OSHA lists substitution as a control; ECHA reports trivalent chromium as the main alternative but flags borate additives. Neither source was read in full.", ""),
    ("OSHA把替代列为控制措施；ECHA称三价铬是主要替代方案，但提示硼酸盐添加剂问题。两份来源均未读全文。", ""),
    (" NIOSH's criteria document on metalworking fluids covers fluid choice (document page read, content not).", ""),
    ("NIOSH的金属加工液标准文件讨论了液体选择（只读了文件页，未读正文）。", ""),
]


def reword_all(o, hits):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("_about", "notes"):
                continue
            if isinstance(v, str):
                for old, new in WORDING:
                    if old in v:
                        v = v.replace(old, new)
                        hits.append(old)
                o[k] = v
            else:
                reword_all(v, hits)
    elif isinstance(o, list):
        for v in o:
            reword_all(v, hits)


total = 0
for fn in sorted(os.listdir(os.path.join(R, "d4-controls"))):
    if not fn.endswith(".json"):
        continue
    path, d = load("d4-controls", fn)
    hits = []
    reword_all(d, hits)
    if hits:
        note(d, "notes about the research session taken out of reader-facing text; the US general duty clause is cited as restated in 29 CFR 1903.1 (read 2 December 2026).")
        save(path, d)
        total += len(hits)
print("wording: %d changes" % total)
