#!/usr/bin/env python3
"""Version 1.2: two job x agent links added after a second round of research (3 Dec 2026).

    python3 scripts/workplace/v12_links.py        (re-runnable; a second run changes nothing)

The first publication left seven pairs open (see rollout_content_fixes.py). A researcher looked for
sources that name the job; a second, independent check then tried to refute each proposed link.

  added      roofer x Solar radiation                      (measured doses and a job-exposure matrix name roofers)
             construction labourer x Lead compounds        (IARC Vol. 87 Table 73 lists labourers; US study 1994-96)
  not added  carpenter and joiner x Solar radiation        (one review table transcribing a paper that was not read)
             electrician x Silica dust                     (one abstract, no task named)
             firefighter x Solar radiation                 (IARC Vol. 132: no study of firefighters' UV exposure found)
             painter x Solar radiation                     (measured dose low; outdoor work not stated)
             electrician x Polychlorinated biphenyls       (no source names building electricians)

For each added link this script writes the link (d3-links), the reconciliation entry and the check of the
addition (verify/reconcile-<job>.json, verify/v1add-<job>.json), and puts back the protective measures that
rollout_content_fixes.py had taken out because the job had no such link at the time.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(ROOT, "research", "workplace")
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:%s%%20AND%%20SRC:MED&resultType=core&format=json"


def load(*parts):
    path = os.path.join(R, *parts)
    raw = open(path, encoding="utf-8").read()
    d = json.loads(raw)
    style = [(i, nl) for i in (1, 2, None) for nl in ("\n", "") if json.dumps(d, ensure_ascii=False, indent=i) + nl == raw]
    return path, d, (style[0] if style else (1, "\n"))


def save(path, d, style):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(d, ensure_ascii=False, indent=style[0]) + style[1])


WURTZ = {"citation": "Wurtz et al. 2025, A quantitative solar ultraviolet radiation job-exposure matrix for Europe. Ann Work Expo Health 69(4):415-428 (abstract read)",
         "url": EPMC % "40056460", "locator": "Abstract, Results",
         "quote": "Farm hands, roofers, concrete placers, and other occupations within craft and related trades were among the highest exposed", "verified": True}
GRANDAHL = {"citation": "Grandahl et al. 2018, Measurements of Solar Ultraviolet Radiation Exposure at Work and at Leisure in Danish Workers. Photochem Photobiol 94:807-814 (abstract read)",
            "url": EPMC % "29603236", "locator": "Abstract",
            "quote": "some of which are exposed at very high levels that is roofers 361.8 SED", "verified": True}
IARC100D = {"citation": "IARC Monographs Vol. 100D (2012), Solar and Ultraviolet Radiation",
            "url": "https://publications.iarc.who.int/download/mono100D-6_new.pdf", "locator": "Section 1.3.1 Natural sources (outdoor workers as a class; no trade named)",
            "quote": "the annual solar exposure dose for outdoor workers is typically around 250 times the MED", "verified": True}
IARC87 = {"citation": "IARC Monographs Vol. 87 (2006), Inorganic and organic lead compounds",
          "url": "https://publications.iarc.who.int/download/mono87-14.pdf",
          "locator": "Table 73, Lead concentrations in blood of occupationally exposed subjects: miscellaneous, p. 157, USA 1994-96",
          "quote": "Labourers M 60 38 15.5 NR 11.2 1.2–50 NR Reynolds et al. (1999)", "verified": True}
REYNOLDS = {"citation": "Reynolds et al. 1999, Prevalence of elevated blood leads and exposure to lead in construction trades in Iowa and Illinois. Am J Ind Med 36:307-316 (abstract read)",
            "url": EPMC % "10398939", "locator": "Abstract, Results",
            "quote": "Blood lead levels for painters and laborers were significantly higher than other trade groups, and levels for electricians were significantly lower", "verified": True}

LINKS = {
    "roofer": {
        "job": "roofer", "agent": "Solar radiation", "type": "exposure_sources", "tier": "T2",
        "prevalence": {"band": "not_quantified", "basis": "Measured doses and a job-exposure matrix exist for roofers, but no share of roofers exposed is given.", "source": None, "level": None},
        "period": "current",
        "tasks": [{"id": "outdoors", "en": "working at height in the sun", "zh": "高处日晒作业"}],
        "products": [],
        "how": {"en": "Roofing is work in the open, so roofers spend long hours in direct and reflected sun on skin and eyes.",
                "zh": "屋面工整天在户外作业，皮肤和眼睛长时间受到直射和屋面反射的阳光。"},
        "confidence": "medium",
        "sources": [WURTZ, GRANDAHL, IARC100D],
        "notes": "Added 3 Dec 2026. A European job-exposure matrix (2025) and Danish dosimeter measurements (2018) name roofers among the most exposed trades; only the abstracts were read. IARC Vol. 100D names no trade.",
    },
    "construction-labourer": {
        "job": "construction-labourer", "agent": "Lead compounds, inorganic", "type": "exposure_sources", "tier": "T2",
        "prevalence": {"band": "not_quantified", "basis": "US study 1994-96 (IARC Vol. 87 Table 73): mean blood lead 11.2 µg/dL in 60 labourers (range 1.2 to 50); no share of labourers exposed is given.", "source": None, "level": None},
        "period": "unknown",
        "tasks": [],
        "products": [],
        "how": {"en": "Labourers on bridge and highway renovation and on remodelling jobs can take in lead; a US study in 1994 to 1996 found their blood lead the highest of five building trades.",
                "zh": "在桥梁、公路翻修和房屋改造工地干活的普工可能接触到铅；美国1994至1996年的一项研究发现，在五个建筑工种里他们的血铅最高。"},
        "confidence": "low",
        "sources": [IARC87, REYNOLDS],
        "notes": "Added 3 Dec 2026. Blood-lead measurements from the 1990s in union members of trades chosen as high risk (Iowa and Illinois); the present-day position is not documented. The IARC table row does not say 'construction'; that comes from the study it cites.",
    },
}

V1ADD = {
    "roofer": {"verdict": "supported",
               "checks": {"occurs": "yes", "type_tier": "yes", "prevalence": "n/a", "period": "yes", "how": "yes", "zh_matches_en": "yes"},
               "sources_checked": [
                   {"url": WURTZ["url"], "opened": True, "supports": "yes", "quote": WURTZ["quote"], "locator": "Abstract, Results"},
                   {"url": GRANDAHL["url"], "opened": True, "supports": "yes", "quote": GRANDAHL["quote"], "locator": "Abstract"}],
               "issues": ["Only the abstracts were read; the full texts are behind a paywall.",
                          "The Wurtz value is modelled and the abstract gives no figure for roofers; the Grandahl abstract does not say how many roofers were measured."]},
    "construction-labourer": {"verdict": "partly_supported",
                              "checks": {"occurs": "yes", "type_tier": "yes", "prevalence": "n/a", "period": "n/a", "how": "yes", "zh_matches_en": "yes"},
                              "sources_checked": [
                                  {"url": IARC87["url"], "opened": True, "supports": "yes", "quote": IARC87["quote"], "locator": "Table 73, p. 157"},
                                  {"url": REYNOLDS["url"], "opened": True, "supports": "yes", "quote": REYNOLDS["quote"], "locator": "Abstract, Results"}],
                              "issues": ["The IARC row does not itself say construction; that comes from the Reynolds abstract (union construction trades, Iowa and Illinois).",
                                         "The trades were chosen as high risk, so the level does not stand for all construction labourers.",
                                         "IARC gives n = 60 and an arithmetic mean of 11.2 µg/dL; the abstract gives n = 80 and a geometric mean of 7.6. The full text was not read.",
                                         "Measurements are from 1994 to 1996; no present-day level was found."]},
}
V1ADD_ABOUT = ("Independent check, 3 Dec 2026, of a link added after the first publication (see scripts/workplace/v12_links.py). "
               "The checker fetched each source again and looked for the quote and for reasons to refuse the link.")

# measures taken out by rollout_content_fixes.py, back at their old places: (item index, level, position, en, zh)
SHADE = ("Provide shade (tent, shelter) for breaks and for work that can be done in it.", "为休息和能在阴凉处做的活提供遮阳（帐篷、棚子）。")
MIDDAY = ("Where possible, plan the hardest outdoor tasks outside the midday hours, when UV is strongest.", "能安排的话，把最重的户外活放在中午以外的时间，中午紫外线最强。")
CLOTHES = ("Long sleeves and trousers of tightly woven cloth, a hat with a brim all round, UV-blocking sunglasses. Sunscreen is an extra, not a replacement.",
           "穿织得紧密的长袖长裤，戴四周有帽檐的帽子和防紫外线的墨镜；防晒霜只是补充，不能代替。")
FIND_LEAD = ("The employer should find out before the job whether lead is in old paint, solder or flashing, and assess the exposure.",
             "开工前，用人单位应先弄清旧漆、焊锡、铅皮等是否含铅，并评估接触情况。")
NO_EATING = ("No eating, drinking or smoking where lead dust is. Wash before breaks. Blood lead tests should be offered.",
             "有铅尘的地方不吃东西、不喝水、不吸烟；休息前先洗手洗脸；用人单位应安排血铅检测。")
MEASURES = {
    "roofer": [(4, "engineering", 0, SHADE), (4, "administrative", 0, MIDDAY), (4, "ppe", 0, CLOTHES)],
    "construction-labourer": [(1, "administrative", 5, FIND_LEAD), (1, "administrative", 6, NO_EATING),
                              (3, "administrative", 5, FIND_LEAD), (3, "administrative", 6, NO_EATING)],
}


def main():
    done = []
    for job, link in LINKS.items():
        agent = link["agent"]
        path, d, style = load("d3-links", job + ".json")
        if not any(i["agent"] == agent for i in d["items"]):
            d["items"].append(link)
            d["considered_not_included"] = [c for c in d["considered_not_included"] if c["agent"] != agent]
            save(path, d, style)
            done.append("link %s x %s" % (job, agent))

        # the reconciliation of 2 Dec dropped both links for want of a job-level source; that entry is kept and amended
        path, d, style = load("verify", "reconcile-" + job + ".json")
        added = ["Added again 3 Dec 2026 after a second round of research found sources that name the job.",
                 "Independent check of the addition: verify/v1add-%s.json" % job]
        entry = next((i for i in d["items"] if i["agent"] == agent), None)
        if entry is None:
            d["items"].append({"agent": agent, "action": "add", "final": "pending_v1", "changes": [], "basis": added})
            save(path, d, style)
        elif entry["final"] != "pending_v1":
            entry.update(action="add", final="pending_v1")
            entry["changes"] = entry.get("changes", []) + ["back from considered_not_included (3 Dec 2026)"]
            entry["basis"] = entry.get("basis", []) + added
            save(path, d, style)

        vpath = os.path.join(R, "verify", "v1add-" + job + ".json")
        if os.path.exists(vpath):
            _p, v, vstyle = load("verify", "v1add-" + job + ".json")
        else:
            v, vstyle = {"_about": V1ADD_ABOUT, "job": job, "items": []}, (1, "\n")
        if not any(i["agent"] == agent for i in v["items"]):
            v["items"].append(dict({"job": job, "agent": agent}, **V1ADD[job]))
            save(vpath, v, vstyle)

        path, d, style = load("d4-controls", job + ".json")
        n = 0
        for idx, level, pos, (en, zh) in MEASURES[job]:
            ms = d["items"][idx]["hierarchy"][level]
            if not any(m["en"] == en for m in ms):
                ms.insert(pos, {"en": en, "zh": zh})
                n += 1
        for it in d["items"]:           # the control item of a task the new link names now lists the agent
            if it["for"].get("task") in [t["id"] for t in link["tasks"]] and agent not in it["for"]["agents"]:
                it["for"]["agents"].append(agent)
                n += 1
        if n:
            save(path, d, style)
            done.append("measures back on %s" % job)
    print("v12_links:", "; ".join(done) if done else "nothing to do")


if __name__ == "__main__":
    main()
