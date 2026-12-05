#!/usr/bin/env python3
"""Harmonise the 50 protection files (research/workplace/d4-controls/<job>.json) before publication.

1. Every rights.eu gets one verified sentence on the current consolidated Directive 2004/37/EC
   (amendments to 2024, plus Directive (EU) 2026/2450), with asbestos (2009/148/EC) and ionising
   radiation (2013/59/Euratom) variants where the job has those links. Wording follows
   research/workplace/verify/legal-wording.md and d5-limits/summary_eu_us.md.
2. Citations of the Chinese occupational disease law are labelled as the 2018 text (a 2026
   amendment could not be read).
3. Item agent lists are pruned to the job's confirmed links (research/workplace/verify/status.json
   and the current d3-links file); items left with no agent are dropped unless they never had
   agents (general guidance, e.g. for cleaners).
Writes research/workplace/d4-controls/summary-harmonize.md. Re-runnable.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(ROOT, "research", "workplace")
D4 = os.path.join(R, "d4-controls")

EU_SOURCES = [
    {"citation": "Directive 2004/37/EC, consolidated text 02004L0037-20240408 (EU Publications Office)",
     "url": "https://publications.europa.eu/resource/celex/02004L0037-20240408",
     "locator": "Arts 4, 5, 10, 11, 14; Annex I", "quote": None, "verified": True},
    {"citation": "Directive (EU) 2026/2450 amending Directive 2004/37/EC (OJ 30 October 2026)",
     "url": "https://publications.europa.eu/resource/celex/32026L2450",
     "locator": "Annex I item 9 (welding fumes)", "quote": None, "verified": True},
]
ASB_SOURCE = {"citation": "Directive 2009/148/EC on asbestos at work, as amended by Directive (EU) 2023/2668",
              "url": "https://publications.europa.eu/resource/celex/32009L0148",
              "locator": "Arts 6 and 11", "quote": None, "verified": True}
RAD_SOURCE = {"citation": "Council Directive 2013/59/Euratom (basic safety standards)",
              "url": "https://publications.europa.eu/resource/celex/32013L0059",
              "locator": "Arts 5 and 9(2)", "quote": None, "verified": True}

EU_EN = ("In the EU, Directive 2004/37/EC (consolidated text, including the amendments to 2024 and "
         "Directive (EU) 2026/2450 adopted in October 2026) requires employers to replace a carcinogen "
         "where technically possible (Art. 4), otherwise to use a closed system or keep exposure as low "
         "as technically possible (Art. 5), and to provide hygiene measures and protective equipment "
         "(Art. 10) and information and training (Art. 11); member states arrange health surveillance "
         "(Art. 14). It applies to the carcinogens and processes it covers: substances classified as "
         "carcinogens (category 1A or 1B) and the processes in its Annex I, which since 2017 include work "
         "generating respirable crystalline silica dust, skin contact with used engine oils, diesel engine "
         "exhaust and, since 2026, welding fumes. It does not cover every agent IARC classifies.")
EU_ZH = ("在欧盟，第2004/37/EC号指令（合并文本，含截至2024年的修订及2026年10月通过的第 (EU) 2026/2450 号指令）"
         "要求雇主在技术上可行时替代致癌物（第4条），否则采用密闭系统或把接触降到技术上可行的最低水平（第5条），"
         "并提供卫生措施和防护装备（第10条）以及信息和培训（第11条）；健康监护由各成员国安排（第14条）。"
         "该指令适用于其涵盖的致癌物和工艺：被列为1A或1B类致癌物的物质，以及附件一所列工艺；自2017年起，"
         "附件一陆续纳入产生可吸入结晶二氧化硅粉尘的作业、皮肤接触废机油、柴油发动机尾气，以及2026年起的焊接烟尘。"
         "它并不涵盖IARC分类的所有因素。")
ASB_EN = (" Asbestos work also falls under Directive 2009/148/EC (as amended by 2023/2668): exposure must be "
          "reduced to a minimum (Art. 6) and asbestos must be identified before demolition or maintenance (Art. 11).")
ASB_ZH = ("石棉作业另受第2009/148/EC号指令（经第 (EU) 2023/2668 号指令修订）约束：接触须降到最低（第6条），"
          "拆除或维修前须查明是否存在石棉（第11条）。")
RAD_EN = (" Ionising radiation falls under Directive 2013/59/Euratom: doses must be kept as low as reasonably "
          "achievable (Art. 5), and the dose limit for workers is 20 mSv in a single year (Art. 9(2); a higher "
          "value can be authorised in special circumstances).")
RAD_ZH = ("电离辐射另受第2013/59/Euratom号指令约束：剂量须保持在可合理达到的最低水平（第5条），"
          "工作人员剂量限值为每年20毫希沃特（第9(2)条；特殊情况下可批准更高数值）。")

IONISING = re.compile(r"X- and gamma|Radon|Plutonium|Uranium|Thorium|Radium|Radioiodine|Iodine-131|"
                      r"Phosphorus-32|Fission|Neutron|ionizing|ionising", re.I)

CN_ZH = re.compile(r"(《(?:中华人民共和国)?职业病防治法》)(?!（2018)")
CN_EN = re.compile(r"((?:PRC |China's )?(?:Law (?:of the People's Republic of China )?on (?:the )?Prevention "
                   r"and Control of Occupational Diseases|Occupational Disease(?:s)? (?:Prevention and Control )?Law))"
                   r"(?! \(2018)")


def label_cn(obj):
    """Label every citation of the Chinese law as the 2018 text, recursively."""
    if isinstance(obj, str):
        s = CN_ZH.sub(r"\1（2018年修正文本）", obj)
        return CN_EN.sub(r"\1 (2018 text)", s)
    if isinstance(obj, list):
        return [label_cn(x) for x in obj]
    if isinstance(obj, dict):
        return {k: label_cn(v) for k, v in obj.items()}
    return obj


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def main():
    status = load(os.path.join(R, "verify", "status.json"))["status"]
    lines = ["# D4 harmonisation (scripts/workplace/harmonize_d4.py)", "",
             "| Job | agents pruned | items dropped | EU variants |", "|---|---|---|---|"]
    for name in sorted(os.listdir(D4)):
        if not name.endswith(".json"):
            continue
        job = name[:-5]
        path = os.path.join(D4, name)
        d4 = load(path)
        d3_path = os.path.join(R, "d3-links", name)
        d3 = load(d3_path) if os.path.exists(d3_path) else {"items": []}
        confirmed = {it["agent"] for it in d3.get("items", [])
                     if status.get("%s|%s" % (job, it["agent"])) == "confirmed"}

        pruned = dropped = 0
        kept = []
        for it in d4.get("items", []):
            fr = it.get("for") or {}
            before = list(fr.get("agents") or ([] if not fr.get("agent") else [fr["agent"]]))
            after = [a for a in before if a in confirmed]
            pruned += len(before) - len(after)
            if before and not after:
                dropped += 1
                continue
            if "agents" in fr:
                fr["agents"] = after
            if fr.get("agent") and fr["agent"] not in confirmed:
                fr["agent"] = None
            kept.append(it)
        d4["items"] = kept

        variants = []
        en, zh, sources = EU_EN, EU_ZH, list(EU_SOURCES)
        if any(a.startswith("Asbestos") for a in confirmed):
            en, zh = en + ASB_EN, zh + ASB_ZH
            sources.append(ASB_SOURCE)
            variants.append("asbestos")
        if any(IONISING.search(a) for a in confirmed):
            en, zh = en + RAD_EN, zh + RAD_ZH
            sources.append(RAD_SOURCE)
            variants.append("radiation")
        rights = d4.setdefault("rights", {})
        rights["eu"] = {"en": en, "zh": zh, "sources": sources, "verified": True,
                        "harmonized": "scripts/workplace/harmonize_d4.py"}
        d4 = label_cn(d4)

        with open(path, "w", encoding="utf-8") as fh:
            json.dump(d4, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
        lines.append("| %s | %d | %d | %s |" % (job, pruned, dropped, ", ".join(variants) or "-"))

    with open(os.path.join(D4, "summary-harmonize.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines[-52:]))


if __name__ == "__main__":
    main()
