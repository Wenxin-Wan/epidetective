#!/usr/bin/env python3
"""Assemble the research dossiers into data/workplace/workplace.json.

Reads (everything optional except the explorer snapshot and the job profiles):
  data/workplace/explorer_agents.json          agents, IARC groups, cancers, names
  research/workplace/d2-jobs/jobs.json         job profiles
  research/workplace/d3-links/<job>.json       job x agent links (+ tasks)
  research/workplace/d4-controls/controls.json controls (absent: placeholder pages)
  research/workplace/d5-limits/limits_*.json   only rows with verified: true are kept
  research/workplace/d6-recognition/recognition_{eu,fr,us,cn}.json
  research/workplace/d7-burden/burden.json     only rows whose source was verified
  research/workplace/verify/status.json        {"<job>|<agent>": "confirmed|disputed|rejected"}
  scripts/workplace/job_sectors.json           how the hub groups the jobs

Writes data/workplace/workplace.json, which build_site.py reads. Re-runnable: the
output depends only on the inputs (and --date), so a second run on unchanged
inputs writes the same bytes.

  python3 scripts/workplace/build_workplace_data.py            # draft: every link, unconfirmed ones marked draft
  python3 scripts/workplace/build_workplace_data.py --publish  # only links the verification passes confirmed

Rejected links are dropped in both modes. Without verify/status.json every link
counts as unconfirmed (draft); with --publish and no status file nothing is
published.
"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VERSION = "1.9"

# English names as the work pages show them (the explorer's own wording differs in a few places)
EN_NAME_FIX = {
    "Larynx (voice-box) cancer": "Laryngeal (voice-box) cancer",
    "Mesothelioma (lining of lungs/abdomen)": "Mesothelioma (lining of the lungs or abdomen)",
    "Upper aerodigestive tract (mouth/throat/voice-box)": "Upper aerodigestive tract (mouth, throat and voice box)",
    'PFOA ("forever chemical")': "PFOA (\u201cforever chemical\u201d)",
    "Chromium-6": "Chromium(VI)",
}
# every blood cancer says so in its name (job pages have no group heading); merged into a name's own brackets
BLOOD_GLOSS = {"en": ("a blood cancer", " (", ")", "; "), "zh": ("\u4e00\u79cd\u8840\u6db2\u80bf\u7624", "\uff08", "\uff09", "\uff1b")}
# a plain-words name shown once on each page that lists the agent (the agent table row, the agents index)
AKA = {"Chromium(VI) compounds": {"en": "hexavalent chromium", "zh": None}}


def blood_gloss(name, lang):
    g, lp, rp, sep = BLOOD_GLOSS[lang]
    if not name or g in name:
        return name
    if name.endswith(rp):
        return name[:-len(rp)] + sep + g + rp
    return name + lp + g + rp

TASK_SLUG = re.compile(r"[^a-z0-9]+")


def jload(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def slug(text):
    return TASK_SLUG.sub("-", text.lower()).strip("-")[:48] or "task"


def bil(x):
    """A string or {en, zh} as {en, zh} (a missing side stays None)."""
    if x is None:
        return {"en": None, "zh": None}
    if isinstance(x, str):
        return {"en": x, "zh": None}
    return {"en": x.get("en"), "zh": x.get("zh")}


class Sources:
    """Deduplicated source registry. Numbers are assigned at the end, sorted, so the
    output does not depend on the order the dossiers were read in."""

    def __init__(self):
        self.by_key = {}

    def key(self, s):
        return (s.get("url") or "", s.get("citation") or s.get("title") or "", s.get("locator") or "", s.get("quote") or "")

    def add(self, s):
        if not s:
            return None
        k = self.key(s)
        if k not in self.by_key:
            self.by_key[k] = {
                "citation": s.get("citation") or s.get("title") or "",
                "url": s.get("url") or "", "locator": s.get("locator") or "",
                "quote": s.get("quote"), "verified": bool(s.get("verified"))}
        else:  # one verified copy makes the entry verified
            self.by_key[k]["verified"] = self.by_key[k]["verified"] or bool(s.get("verified"))
        return k

    def number(self, used_keys):
        """Number only the sources that something uses; return ({key: n}, [source...])."""
        order = sorted(k for k in self.by_key if k in used_keys)
        nums = {k: i + 1 for i, k in enumerate(order)}
        out = []
        for k in order:
            e = dict(self.by_key[k])
            e["n"] = nums[k]
            out.append(e)
        return nums, out


def load_jobs(R):
    d = jload(os.path.join(R, "d2-jobs", "jobs.json"))
    return d["items"] if d else []


def job_tasks(job, d3):
    """The job's tasks: from the D3 file when it has them, else D2's main_tasks."""
    if d3 and d3.get("tasks"):
        out = []
        for t in d3["tasks"]:
            en = t.get("en") or ""
            out.append({"id": t.get("id") or slug(en), "en": en, "zh": t.get("zh") or en})
        return out
    out = []
    for t in (job.get("notes") or {}).get("main_tasks", []):
        out.append({"id": slug(t["en"]), "en": t["en"], "zh": t.get("zh") or t["en"]})
    return out


def job_notes(d3, src, used):
    for x in (d3 or {}).get("iarc_notes") or []:
        used.update(k for k in (src.add(s_) for s_ in x.get("sources") or []) if k)
    return []


def job_controls(R, jid, src, used):
    """D4 for one job (None when the file is absent): top3, hierarchy items, link-outs, rights.
    Source objects are replaced by registry keys here and by numbers once all are known."""
    d = jload(os.path.join(R, "d4-controls", jid + ".json"))
    if not d:
        return None

    def k(s_):
        key = src.add(s_) if s_ else None
        if key:
            used.add(key)
        return key
    out = {"top3": [{"en": t.get("en"), "zh": t.get("zh"), "level": t.get("level"), "_k": k(t.get("source"))}
                    for t in d.get("top3") or []],
           "items": [], "rights": d.get("rights") or {}, "link_outs": [], "subst": []}
    for it in d.get("items") or []:
        out["items"].append({"for": it.get("for") or {}, "hierarchy": it.get("hierarchy") or {},
                             "_ks": [k(s_) for s_ in it.get("sources") or []]})
        for ex in it.get("substitution_examples") or []:
            out["subst"].append({"en": ex.get("en"), "zh": ex.get("zh"), "_k": k(ex.get("source"))})
        for lo in it.get("link_outs") or []:
            if lo.get("url") and lo["url"] not in [x["url"] for x in out["link_outs"]]:
                out["link_outs"].append(lo)
    for ex in d.get("substitution_examples") or []:
        out["subst"].append({"en": ex.get("en"), "zh": ex.get("zh"), "_k": k(ex.get("source"))})
    for lo in d.get("link_outs") or []:
        if lo.get("url") and lo["url"] not in [x["url"] for x in out["link_outs"]]:
            out["link_outs"].append(lo)
    return out


def limit_status(jur, item, v):
    kind = (v.get("kind") or "")
    if jur == "eu":
        return "binding"
    if jur == "us":
        return "recommended" if kind.startswith("REL") else "binding"
    return "standard"


def build_limits(R, agent_ids, src, counts):
    """{agent: {eu|us|cn: [entry]}}; only verified rows with an agent in the snapshot."""
    out = {}
    for jur in ("eu", "us", "cn"):
        d = jload(os.path.join(R, "d5-limits", "limits_%s.json" % jur))
        if not d:
            continue
        for it in d["items"]:
            a = it.get("agent")
            if not a:
                counts["limits_no_agent"] += 1
                continue
            if a not in agent_ids:
                counts["limits_unknown_agent"] += 1
                continue
            if not it.get("verified"):
                counts["limits_unverified"] += 1
                continue
            ls = it.get("legal_source") or {}
            k = src.add({"citation": ls.get("title"), "url": ls.get("url"), "locator": ls.get("row"),
                         "verified": True})
            entry = {
                "substance": it.get("substance_in_source") or it.get("substance_en"),
                "cas": it.get("cas"),
                "values": [{"kind": v.get("kind"), "value": v.get("value"), "unit": v.get("unit"),
                            "fraction": v.get("fraction"), "note": v.get("note") or "",
                            "status": limit_status(jur, it, v)} for v in it.get("values", [])],
                "notations": it.get("notations") or [],
                "legal_force": it.get("legal_force"),
                "legal_title": ls.get("title"), "legal_row": ls.get("row"), "legal_url": ls.get("url"),
                "applies_from": it.get("applies_from"), "transitional": it.get("transitional"),
                "last_checked": it.get("last_checked"), "note": it.get("notes") or "",
                "_src": k}
            if jur == "us" and it.get("niosh_npg_url"):
                entry["niosh_url"] = it["niosh_npg_url"]
            out.setdefault(a, {}).setdefault(jur, []).append(entry)
            counts["limits_kept"] += 1
    return out


def build_recognition(R, agent_ids, src, counts):
    """Per jurisdiction: summary, programmes, pathway, deadlines, help, plus a
    per-agent index of the legal list entries. Items flagged unverified are dropped."""
    rec = {}
    by_agent = {}
    for jur in ("eu", "fr", "us", "cn"):
        d = jload(os.path.join(R, "d6-recognition", "recognition_%s.json" % jur))
        if not d:
            continue
        r = {"jurisdiction": jur, "last_checked": d.get("last_checked"), "summary": bil(d.get("summary"))}
        r["programmes"] = [{"name": bil(p.get("name")), "who": bil(p.get("who")),
                            "covers": {"en": p.get("covers"), "zh": p.get("covers_zh")},
                            "url": p.get("url"), "last_checked": p.get("last_checked")}
                           for p in d.get("programmes", [])]
        r["pathway"] = [{"step": bil(p.get("step")), "link": p.get("official_link")}
                        for p in d.get("pathway", [])]
        tl = []
        for t in d.get("time_limits", []):
            s = t.get("source") or {}
            if s.get("verified") is False:
                counts["recognition_dropped"] += 1
                continue
            tl.append({"text": bil(t), "src": src.add(s)})
        r["time_limits"] = tl
        helps = []
        for h in d.get("where_to_get_help", []):
            if h.get("verified") is False:
                counts["recognition_dropped"] += 1
                continue
            helps.append({"name": h["name"], "name_en": h.get("name_en"), "url": h.get("url"), "note": h.get("note")})
        r["help"] = helps
        r["national_bodies"] = [{"name": bil(b.get("name")), "role": b.get("role") or b.get("what_it_is"),
                                 "url": b.get("url"), "country": b.get("country")}
                                for b in d.get("national_bodies", [])
                                if b.get("verified") is not False]
        if jur == "cn":
            r["realities"] = [{"text": bil(n), "src": src.add(n.get("source"))}
                              for n in d.get("worker_realities_notes", [])
                              if (n.get("source") or {}).get("verified") is not False]
            r["gbz94"] = bil(d.get("gbz94_general"))
            r["instruments"] = [{"name": i.get("name"), "number": i.get("number"), "url": i.get("url"),
                                 "in_force_from": i.get("in_force_from")}
                                for i in d.get("legal_instruments", []) if i.get("verified") is not False]
        r["listed"] = []
        for it in d.get("listed_cancers", []):
            s = it.get("source") or {}
            if s.get("verified") is False:
                counts["recognition_dropped"] += 1
                continue
            ids = [x for x in ([it.get("agent")] + list(it.get("agent_ids") or []) + list(it.get("also_agents") or []))
                   if x]
            ids = sorted({i for i in ids if i in agent_ids})
            entry = {"agents": ids, "item": it.get("list_item"), "cancer": bil(it.get("cancer")),
                     "src": src.add(s)}
            if jur == "fr":
                entry["tableau"] = it.get("tableau")
                entry["title"] = bil(it.get("title"))
                entry["url"] = it.get("inrs_url")
                entry["named"] = [{"cancer": bil(c.get("cancer")), "delay": c.get("delai_de_prise_en_charge"),
                                   "exposure": c.get("min_exposure")} for c in it.get("cancers_named", [])]
                entry["works"] = bil(it.get("liste_des_travaux_explained"))
            if jur == "cn" and it.get("gbz94_conditions"):
                g = it["gbz94_conditions"]
                entry["conditions"] = {"exposure_min": g.get("accumulated_exposure_min"),
                                       "latency_min": g.get("latency_min"), "text": g.get("text")}
            if jur == "us" and not ids:
                entry["programme_note"] = True
            r["listed"].append(entry)
            for a in ids:
                by_agent.setdefault(a, {}).setdefault(jur, []).append(len(r["listed"]) - 1)
        rec[jur] = r
    return rec, by_agent


def build_burden(R, src, counts):
    d = jload(os.path.join(R, "d7-burden", "burden.json"))
    items = []
    if d:
        for it in d["items"]:
            s = it.get("source") or {}
            if not s.get("verified"):
                counts["burden_unverified"] += 1
                continue
            items.append({"scope": it["scope"], "measure": it["measure"], "value": it["value"],
                          "year": it["year"], "covers": it.get("what_it_covers"),
                          "status": it.get("status"), "notes": it.get("notes"), "src": src.add(s)})
    # the hub's framing line: the newest verified world figure for cancer deaths, with its numbers
    framing = None
    best = -1
    for it in items:
        if it["scope"] != "World" or it["measure"] != "deaths per year" or "cancer deaths" not in it["value"]:
            continue
        m = re.match(r"^([\d,]+) .*?cancer deaths", it["value"])
        y = re.match(r"^(\d{4})", it["year"] or "")
        if m and y and int(y.group(1)) > best:
            best = int(y.group(1))
            framing = {"deaths": int(m.group(1).replace(",", "")), "year": int(y.group(1)),
                       "covers": it["covers"], "src": it["src"], "status": it["status"]}
    # EU figure for the hub: EU-OSHA's own wording, "more than 100,000" deaths a year
    framing_eu = None
    for it in items:
        m = re.match(r"^more than ([\d,]+)", it["value"])
        if it["scope"] == "EU" and it["measure"] == "deaths per year" and m:
            framing_eu = {"deaths": int(m.group(1).replace(",", "")), "covers": it["covers"], "src": it["src"],
                          "year": it["year"]}
            break
    return items, framing, framing_eu


def worker_cancers(agent, concerns):
    """The cancer sites of an agent that apply to this link: those of adult workers, or, where the
    link concerns the worker's children, the childhood sites. Every page reads this one list."""
    kids = concerns == "children"
    out = {"est": [], "sus": []}
    for c in agent.get("cancers") or []:
        if c["cancer"].startswith("Childhood") == kids:
            out["est" if c["evidence"] == "Sufficient" else "sus"].append(c["cancer"])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--publish", action="store_true", help="only links confirmed by verify/status.json")
    ap.add_argument("--research", default=os.path.join(ROOT, "research", "workplace"))
    ap.add_argument("--out", default=os.path.join(ROOT, "data", "workplace", "workplace.json"))
    ap.add_argument("--date", default=datetime.date.today().isoformat(), help="built date (YYYY-MM-DD)")
    args = ap.parse_args()
    R = args.research
    counts = {k: 0 for k in ("links_total", "links_confirmed", "links_draft", "links_disputed",
                             "links_rejected", "links_unknown_agent", "links_dropped_unconfirmed",
                             "limits_kept", "limits_unverified", "limits_no_agent", "limits_unknown_agent",
                             "recognition_dropped", "burden_unverified")}

    snap = jload(os.path.join(ROOT, "data", "workplace", "explorer_agents.json"))
    if not snap:
        sys.exit("build_workplace_data: data/workplace/explorer_agents.json is missing (run snapshot_explorer.py)")
    snap_raw = open(os.path.join(ROOT, "data", "workplace", "explorer_agents.json"), "rb").read()
    agents_by_id = {a["id"]: a for a in snap["agents"]}
    cancers_by_id = {c["id"]: c for c in snap["cancers"]}
    # prose style on the work pages ('and', not '&'; curly quotes; plain words); the snapshot itself stays as the explorer has it
    for c in cancers_by_id.values():
        c["name"]["en"] = EN_NAME_FIX.get(c["name"]["en"], c["name"]["en"].replace(" & ", " and "))
        if c.get("organ") == "Lymphoid & haematopoietic":
            for lg in BLOOD_GLOSS:
                c["name"][lg] = blood_gloss(c["name"].get(lg), lg)
    for a in agents_by_id.values():
        a["name"]["en"] = EN_NAME_FIX.get(a["name"]["en"], a["name"]["en"])

    jobs_raw = load_jobs(R)
    status = (jload(os.path.join(R, "verify", "status.json")) or {})
    # merge_verification.py writes {"_about", "counts", "status": {"<job>|<agent>": ...}}
    if isinstance(status.get("status"), dict):
        status = status["status"]
    sectors_cfg = jload(os.path.join(ROOT, "scripts", "workplace", "job_sectors.json"))["sectors"]
    sector_of = {j: s["id"] for s in sectors_cfg for j in s["jobs"]}

    # the answer sentence of a job page, where it was written by hand (otherwise a rule writes it)
    answers = {k: v for k, v in (jload(os.path.join(R, "answers.json")) or {}).items() if not k.startswith("_")}

    src = Sources()
    used = set()
    jobs, links_by_agent = [], {}
    for jr in jobs_raw:
        jid = jr["id"]
        d3 = jload(os.path.join(R, "d3-links", jid + ".json"))
        tasks = job_tasks(jr, d3)
        task_ids = {t["id"] for t in tasks}
        task_by_en = {t["en"].lower(): t["id"] for t in tasks}
        links = []
        for it in (d3 or {}).get("items", []):
            counts["links_total"] += 1
            aid = it.get("agent")
            if aid not in agents_by_id:
                counts["links_unknown_agent"] += 1   # the validator names them; they never reach the pages
                continue
            st = status.get("%s|%s" % (jid, aid))
            if st == "rejected":
                counts["links_rejected"] += 1
                continue
            if args.publish and st != "confirmed":
                counts["links_dropped_unconfirmed"] += 1
                continue
            label = "confirmed" if st == "confirmed" else ("disputed" if st == "disputed" else "draft")
            counts["links_" + label] += 1
            tks = []
            for t in it.get("tasks") or []:
                if isinstance(t, str):
                    tid = t
                else:
                    tid = (t.get("id") or task_by_en.get((t.get("en") or "").lower())
                           or slug(t.get("en") or ""))
                    if tid not in task_ids and t.get("en"):  # a task the dossier named but did not list
                        tasks.append({"id": tid, "en": t["en"], "zh": t.get("zh") or t["en"]})
                        task_ids.add(tid)
                tks.append(tid)
            prevs = it.get("prevalence") or []
            if isinstance(prevs, dict):
                prevs = [prevs]
            prev_out = []
            for pv in prevs:
                pk = src.add(pv.get("source")) if pv.get("source") else None
                if pk:
                    used.add(pk)
                prev_out.append({"level": pv.get("level"), "setting": pv.get("setting"),
                                 "band": pv.get("band") or "not_quantified", "basis": pv.get("basis"),
                                 "_src": pk})
            order = ["most", "some", "few", "not_quantified"]
            best = min((p["band"] for p in prev_out), key=lambda b: order.index(b) if b in order else 9,
                       default="not_quantified")
            ks = [src.add(s_) for s_ in (it.get("sources") or [])]
            used.update(k for k in ks if k)
            link = {"agent": aid, "type": it.get("type"), "tier": it.get("tier"), "status": label,
                    "concerns": it.get("concerns"),
                    "cancers": worker_cancers(agents_by_id[aid], it.get("concerns")),
                    "band": best, "prev": prev_out,
                    "period": it.get("period"), "tasks": tks,
                    "products": [bil(p_) for p_ in it.get("products") or []],
                    "how": bil(it.get("how")), "confidence": it.get("confidence"),
                    "_src": [k for k in ks if k]}
            links.append(link)
            links_by_agent.setdefault(aid, []).append(
                {"job": jid, "type": link["type"], "tier": link["tier"], "status": label})
        for x in job_notes(d3, src, used):
            pass
        iarc = jr.get("iarc_occupation") or {}
        notes = jr.get("notes") or {}
        job = {
            "id": jid, "name": jr["name"], "synonyms": jr.get("synonyms") or {"en": [], "zh": []},
            "sector": sector_of.get(jid, "other"),
            "isco": [{"code": c["code"], "title": c.get("title")} for c in jr.get("isco08", [])],
            "esco": [e["label"] for e in jr.get("esco", []) if e.get("label")],
            "soc": [{"code": c["code"], "title": c.get("title")} for c in jr.get("soc2018", [])],
            "cn_occ": [{"code": c["code"], "title": c.get("title"), "verified": bool(c.get("verified"))}
                       for c in jr.get("cn_occ", [])],
            "iarc_occupation": ({"agent": iarc.get("agent"), "group": iarc.get("group"),
                                 "vol": iarc.get("iarc_vol"), "year": iarc.get("iarc_year")}
                                if iarc.get("evaluated") else None),
            "agency_temp": bool(jr.get("agency_temp_relevant")),
            "product_terms": {"en": notes.get("product_terms_en") or [], "zh": notes.get("product_terms_zh") or []},
            "tasks": tasks, "links": links, "controls": job_controls(R, jid, src, used),
            "answer": answers.get(jid),
            "not_included": (d3 or {}).get("considered_not_included") or [],
            "iarc_notes": [{"evaluation": x.get("evaluation"), "group": x.get("group"),
                            "volume": x.get("volume"), "note": bil(x.get("note")),
                            "_src": [src.add(s_) for s_ in x.get("sources") or []]}
                           for x in (d3 or {}).get("iarc_notes") or []],
            "has_d3": d3 is not None,
        }
        jobs.append(job)

    limits_by_agent = build_limits(R, agents_by_id, src, counts)
    limits_by_agent = {a: v for a, v in limits_by_agent.items() if a in links_by_agent}  # linked agents only
    recognition, rec_by_agent = build_recognition(R, agents_by_id, src, counts)
    burden, framing, framing_eu = build_burden(R, src, counts)

    # sources used by limits, recognition and burden
    for ents in limits_by_agent.values():
        for lst in ents.values():
            used.update(e["_src"] for e in lst if e.get("_src"))
    for r in recognition.values():
        used.update(t["src"] for t in r["time_limits"] if t.get("src"))
        used.update(t["src"] for t in r.get("realities", []) if t.get("src"))
        used.update(e["src"] for e in r["listed"] if e.get("src"))
    used.update(b["src"] for b in burden if b.get("src"))
    # D2 profile sources are not shown (they document the job coding, not a claim on the page)
    nums, sources = src.number(used)

    def n(k):
        return nums.get(k)

    for j in jobs:
        c = j["controls"]
        if c:
            for t in c["top3"]:
                t["src"] = n(t.pop("_k")) if t.get("_k") else None
            for it in c["items"]:
                it["src"] = sorted({n(x) for x in it.pop("_ks") if n(x)})
            for x in c["subst"]:
                x["src"] = n(x.pop("_k")) if x.get("_k") else None
        for x in j["iarc_notes"]:
            x["src"] = sorted({n(k) for k in x.pop("_src") if n(k)})
        for l in j["links"]:
            l["src"] = sorted({n(k) for k in l.pop("_src") if n(k)})
            for pv in l["prev"]:
                k = pv.pop("_src")
                pv["src"] = n(k) if k else None
    for ents in limits_by_agent.values():
        for lst in ents.values():
            for e in lst:
                e["src"] = n(e.pop("_src"))
    for r in recognition.values():
        for t in r["time_limits"]:
            t["src"] = n(t["src"]) if t.get("src") else None
        for t in r.get("realities", []):
            t["src"] = n(t["src"]) if t.get("src") else None
        for e in r["listed"]:
            e["src"] = n(e["src"]) if e.get("src") else None
    for b in burden:
        b["src"] = n(b["src"]) if b.get("src") else None
    if framing:
        framing["src"] = n(framing["src"])
    if framing_eu:
        framing_eu["src"] = n(framing_eu["src"])

    # agents: only those linked to at least one job
    agents = []
    for aid in sorted(links_by_agent):
        a = agents_by_id[aid]
        cx = {"en": {k: a["context"].get(k) for k in ("what", "found_in", "who", "reduce")},
              "zh": {k: (a.get("context_zh") or {}).get(k) for k in ("what", "found_in", "who", "reduce")}}
        agents.append({
            "id": aid, "slug": a["slug"], "name": a["name"], "group": a["group"],
            "category": a.get("category"), "vol": a["iarc_vol"], "year": a["iarc_year"],
            "eval_url": a.get("evaluation_url"),
            "aka": AKA.get(aid),
            "cancers": [dict({"id": c["cancer"], "ev": "est" if c["evidence"] == "Sufficient" else "sus"},
                             **({"table_only": c["table_only"]} if c.get("table_only") else {}))
                        for c in a["cancers"]],
            "context": cx,
            "limits": limits_by_agent.get(aid, {}),
            "recognition": {jur: idx for jur, idx in rec_by_agent.get(aid, {}).items()},
            "jobs": sorted(links_by_agent[aid], key=lambda x: (x["job"], x["type"] or "")),
        })
    linked = {a["id"] for a in agents}

    # cancer site -> agents -> jobs
    cancers = []
    for cid, c in sorted(cancers_by_id.items()):
        ag = [{"id": a["id"], "ev": next(x["ev"] for x in a["cancers"] if x["id"] == cid)}
              for a in agents if any(x["id"] == cid for x in a["cancers"])]
        if not ag:
            continue
        jb = sorted({l["job"] for a in agents if any(x["id"] == cid for x in a["cancers"]) for l in a["jobs"]})
        cancers.append({"id": cid, "name": c["name"], "organ": c.get("organ_plain"),
                        "agents": ag, "jobs": jb})
    used_cancers = {c["id"] for a in agents for c in a["cancers"]}
    cancer_names = {cid: cancers_by_id[cid]["name"] for cid in sorted(used_cancers) if cid in cancers_by_id}

    out = {
        "_about": "Assembled by scripts/workplace/build_workplace_data.py from research/workplace/. "
                  "Do not edit by hand; re-run the script when the dossiers change.",
        "meta": {
            "version": VERSION, "built": args.date,
            "mode": "published" if args.publish else "draft",
            "explorer_commit": snap["meta"].get("explorer_commit"),
            "explorer_sha256": snap["meta"].get("explorer_sha256"),
            "snapshot_sha256": hashlib.sha256(snap_raw).hexdigest(),
            "controls_jobs": sum(1 for j in jobs if j["controls"]),
            "counts": {"jobs": len(jobs), "jobs_with_links": sum(1 for j in jobs if j["links"]),
                       "agents": len(agents), "links": sum(len(j["links"]) for j in jobs),
                       "sources": len(sources), **counts},
        },
        "sectors": [{"id": s["id"], "name": s["name"], "jobs": [j for j in s["jobs"]
                                                                 if any(x["id"] == j for x in jobs)]}
                    for s in sectors_cfg],
        "jobs": jobs, "agents": agents, "cancers": cancers, "cancer_names": cancer_names,
        "recognition": recognition,
        "burden": burden, "framing": framing, "framing_eu": framing_eu, "sources": sources,
    }
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1, sort_keys=False)
        fh.write("\n")
    m = out["meta"]["counts"]
    print("workplace.json (%s, %s): %d jobs (%d with links), %d agents, %d links, %d sources"
          % (out["meta"]["mode"], args.date, m["jobs"], m["jobs_with_links"], m["agents"], m["links"], m["sources"]))
    print("  links: %d confirmed, %d draft, %d disputed, %d rejected, %d unknown agent, %d dropped (unconfirmed)"
          % (m["links_confirmed"], m["links_draft"], m["links_disputed"], m["links_rejected"],
             m["links_unknown_agent"], m["links_dropped_unconfirmed"]))
    print("  limits kept %d (unverified %d, no agent %d); recognition items dropped %d; burden unverified %d"
          % (m["limits_kept"], m["limits_unverified"], m["limits_no_agent"], m["recognition_dropped"],
             m["burden_unverified"]))
    print("  D4 controls: %d of %d jobs (the others keep the placeholder)" % (out["meta"]["controls_jobs"], len(jobs)))


if __name__ == "__main__":
    main()
