#!/usr/bin/env python3
"""Editorial fixes for v1.1, 3 December 2026. Re-runnable.

Four texts still spoke about the research session ("Not checked: ...", "not verified here (... not
reachable)"). They now say plainly what this page has not checked, and one claim that rested only on
an unverified remark is removed (the 40-year retention of the French occupational health file; the
12333 hotline sentence that existed only in the Chinese text).
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(ROOT, "research", "workplace")
FIXES = {
    "d4-controls/firefighter.json": [
        (" Not checked: whether the national fire and rescue service staff are covered in the same way as other employees.",
         " This page has not checked whether staff of the national fire and rescue service are covered in the same way as other employees."),
        ("未核实：国家综合性消防救援队伍人员是否与其他劳动者同样适用上述规定。",
         "国家综合性消防救援队伍人员是否与其他劳动者同样适用上述规定，本页没有核实。"),
    ],
    "d6-recognition/recognition_cn.json": [
        (" whose labour relationship cannot be established (article number and wording not checked).",
         " whose labour relationship cannot be established (this page has not checked the article number)."),
        ("法律规定可向民政部门申请医疗救助和生活救助（条文序号、措辞待核对）。可向12333咨询或向劳动保障监察部门投诉。",
         "法律规定可向民政部门申请医疗救助和生活救助（条文序号本页没有核对）。"),
        (" Local practice on former workers varies and was not checked.",
         " Local practice on former workers varies; ask the local human resources and social security bureau."),
        ("地方做法不同，需向当地人社部门核实（未核对地方规定）。", "地方做法不同，需向当地人社部门核实。"),
    ],
    "d6-recognition/recognition_fr.json": [
        (" details (age, content) not verified here (Légifrance and code.travail.gouv.fr not reachable). The physician's note that the dossier médical en santé au travail is kept for 40 years is not verified here either.",
         " this page has not checked its details (age, content)."),
        ("细节（年龄、内容）此处未核实（Légifrance和code.travail.gouv.fr无法访问）。医生所述职业健康档案保存40年一说此处亦未核实。",
         "其细节（年龄、内容）本页没有核实。"),
    ],
}
for rel, reps in FIXES.items():
    p = os.path.join(R, rel)
    s = open(p, encoding="utf-8").read()
    n = 0
    for old, new in reps:
        if old in s:
            s = s.replace(old, new)
            n += 1
    open(p, "w", encoding="utf-8").write(s)
    print("%s: %d of %d applied" % (rel, n, len(reps)))
