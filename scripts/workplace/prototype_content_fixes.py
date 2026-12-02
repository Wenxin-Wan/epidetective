#!/usr/bin/env python3
"""Editorial pass on the three prototype jobs (painter, hairdresser, electronics assembly), 2 December 2026.

The protection files were built from a library of measures per agent, so a job can carry measures
that belong to another trade (cement advice under painting, because both involve chromium-6).
This script removes those, lines up the task names of electronics assembly, and adds measures for
soldering from a source read today. Each change is recorded in the file's "notes". Re-runnable.

The same pass is still owed for the other 47 jobs.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(ROOT, "research", "workplace")
STAMP = "Editorial pass 2026-12-02 (prototype): "


def load(*p):
    path = os.path.join(R, *p)
    return path, json.load(open(path, encoding="utf-8"))


def save(path, d):
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(path, "a", encoding="utf-8").write("\n")


def note(d, text):
    if text not in (d.get("notes") or ""):
        d["notes"] = ((d.get("notes") or "").rstrip() + " " + STAMP + text).strip()


def drop(d, task, starts):
    """Remove from one task (or from every task, task=None) the measures whose English text starts with one of `starts`."""
    n = 0
    for it in d["items"]:
        if task and it["for"].get("task") != task:
            continue
        for level, ms in it["hierarchy"].items():
            keep = [m for m in ms or [] if not any(m["en"].startswith(s) for s in starts)]
            n += len(ms or []) - len(keep)
            it["hierarchy"][level] = keep
    return n


# ---------- painter ----------
path, d = load("d4-controls", "painter.json")
n = drop(d, None, ["Use cement with low soluble chromium", "Wash off wet cement or mortar"])
n += drop(d, None, ["Choose boards, glues and varnishes with low formaldehyde"])
n += drop(d, None, ["Provide shade (tent, shelter)", "Where possible, plan the hardest outdoor tasks", "Long sleeves and trousers of tightly woven cloth"])
n += drop(d, "sanding-stripping", ["Cut, grind, drill and chip with water fed to the tool"])
note(d, "removed measures that do not belong to painting: cement measures (carried over with chromium-6), "
        "the formaldehyde emission measure (no formaldehyde link on this job), sun measures (no solar radiation link on this job; "
        "open question whether exterior painters should carry that link), and the cutting and grinding measure under sanding "
        "(the sander measure covers it).")
save(path, d)
print("painter: %d measures removed" % n)

# ---------- hairdresser ----------
path, d = load("d4-controls", "hairdresser.json")
for it in d["items"]:
    for m in it["hierarchy"].get("ppe") or []:
        if m["en"].startswith("Gloves; if respirators are used"):
            m["en"] = "Gloves. If a respirator is used, it must be an organic-vapour type, fitted to you, with training. A dust mask does not stop vapours."
            m["zh"] = "戴手套。如果要用呼吸防护用品，须是防有机蒸气的类型，做过适合性检验并经过培训。普通防尘口罩挡不住蒸气。"
note(d, "one PPE sentence that said the same thing twice was shortened; no change of meaning.")
save(path, d)
print("hairdresser: wording")

# ---------- electronics assembly ----------
# 1. the arsenic link and the arsenic measures name the same work in two ways: one task
path, d = load("d3-links", "electronics-assembly.json")
for t in d["tasks"]:
    if t["id"] == "wafer-wet":
        t["en"], t["zh"] = "making semiconductor wafers and chips", "半导体晶圆、芯片制造"
for it in d["items"]:
    if it["agent"].startswith("Arsenic"):
        it["tasks"] = [{"id": "wafer-wet", "en": "making semiconductor wafers and chips", "zh": "半导体晶圆、芯片制造"}]
save(path, d)

path, d = load("d4-controls", "electronics-assembly.json")
LEAD = {"citation": "US eCFR, 29 CFR 1910.1025 Lead (read 2 December 2026)",
        "url": "https://www.ecfr.gov/current/title-29/section-1910.1025",
        "locator": "(d)(2) initial determination; (e)(1) engineering and work practice controls; (i)(1) and (i)(4)(iii) hygiene; (j)(1)(iii) and (j)(2)(i) medical surveillance and blood lead",
        "quote": "wash their hands and face prior to eating, drinking, smoking or applying cosmetics",
        "verified": True}
if not any(it["for"].get("task") == "solder" for it in d["items"]):
    d["items"].insert(0, {
        "for": {"agent": None, "agents": ["Lead compounds, inorganic"], "task": "solder"},
        "hierarchy": {
            "eliminate_substitute": [],
            "engineering": [{
                "en": "Lead fume and dust should be controlled at the source, for example by local exhaust at the soldering station, before anyone relies on a respirator.",
                "zh": "铅烟、铅尘应先从源头控制，例如在焊锡工位装局部排风；不能一上来就靠呼吸防护用品。"}],
            "administrative": [
                {"en": "No eating, drinking or smoking where lead solder is used. Wash your hands and face before you eat, drink or smoke.",
                 "zh": "用含铅焊料的地方不吃东西、不喝水、不吸烟。吃饭、喝水、吸烟前先洗手洗脸。"},
                {"en": "Your employer should find out how much lead is in the air where lead solder is used and, where the level calls for it, offer blood lead tests at no cost to you.",
                 "zh": "用含铅焊料的地方，用人单位应查明空气中的铅有多少；达到规定水平的，应免费为劳动者检测血铅。"}],
            "ppe": []},
        "sources": [LEAD], "verified": True,
        "notes": "Added in the editorial pass of 2 December 2026: the job page listed soldering with lead and gave no measure. "
                 "Wording is ours; the duties are those of the US general-industry lead standard. No source was read for lead-free solder as a substitute, so none is given."})
    d["sources"].append(LEAD)
note(d, "measures for soldering added from 29 CFR 1910.1025 (read today); the arsenic task is now named 'making semiconductor wafers and chips' in both files.")
save(path, d)
print("electronics-assembly: soldering item, task names")
