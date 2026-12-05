#!/usr/bin/env python3
"""Validate the Work and cancer data before a build. Exit 1 on any failure.

Checks, against the research dossiers (raw) and data/workplace/workplace.json:
  * every agent id used in D3 links, D5 limits and D6 recognition is in the explorer snapshot
  * ISCO-08 codes are four digits
  * every link has at least one source with a URL, and a source for a prevalence band
  * no unused or duplicate sources in workplace.json
  * published items (jobs and links shown) have both English and Chinese text
  * regulatory and recognition items were checked in the last 12 months (last_checked)
  * every page is reachable from the hub (data graph; with --html also the built pages)
  * no duplicate slugs (job ids, agent slugs, reserved page names), no job missing from a sector
  * hub framing figure present and its source verified

  python3 scripts/workplace/validate_workplace.py [--html] [--research DIR] [--today YYYY-MM-DD]

Warnings (printed, exit 0) cover the things the owner decides on: jobs with no links yet,
links on an unconfirmed status, D4 absent.
"""
import argparse
import datetime
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RESERVED = {"cancers", "clinician", "patients", "method", "agents", "agent", "index"}
MAX_AGE_DAYS = 366


def jload(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--research", default=os.path.join(ROOT, "research", "workplace"))
    ap.add_argument("--data", default=os.path.join(ROOT, "data", "workplace", "workplace.json"))
    ap.add_argument("--html", action="store_true", help="also crawl the built work pages")
    ap.add_argument("--today", default=datetime.date.today().isoformat())
    args = ap.parse_args()
    R = args.research
    today = datetime.date.fromisoformat(args.today)
    errors, warnings = [], []

    def err(msg):
        errors.append(msg)

    def warn(msg):
        warnings.append(msg)

    snap = jload(os.path.join(ROOT, "data", "workplace", "explorer_agents.json"))
    ids = {a["id"] for a in snap["agents"]}
    wp = jload(args.data)
    if not wp:
        sys.exit("validate_workplace: %s is missing (run build_workplace_data.py)" % args.data)

    # ---- agent ids and links in the raw dossiers
    n_links = 0
    for f in sorted(glob.glob(os.path.join(R, "d3-links", "*.json"))):
        d = jload(f)
        job = os.path.basename(f)[:-5]
        for it in d.get("items", []):
            n_links += 1
            tag = "d3 %s|%s" % (job, it.get("agent"))
            if it.get("agent") not in ids:
                err("%s: unknown agent id" % tag)
            if it.get("type") not in ("iarc_occupation", "exposure_sources", "task_specific"):
                err("%s: bad type %r" % (tag, it.get("type")))
            if it.get("tier") not in ("T1", "T2", "T3"):
                err("%s: bad tier %r" % (tag, it.get("tier")))
            ss = it.get("sources") or []
            if not ss or not any(s.get("url") for s in ss):
                err("%s: no source with a URL" % tag)
            prevs = it.get("prevalence") or []
            for prev in (prevs if isinstance(prevs, list) else [prevs]):
                if prev.get("band") in ("most", "some", "few") and not (prev.get("source") or {}).get("url"):
                    err("%s: prevalence band without a source" % tag)
                if prev.get("band") in ("most", "some", "few") and prev.get("level") not in ("job", "sector"):
                    err("%s: a quantified prevalence band needs level job|sector" % tag)
            how = it.get("how") or {}
            if not (how.get("en") and how.get("zh")):
                err("%s: 'how' needs en and zh" % tag)
    for jur in ("eu", "us", "cn"):
        d = jload(os.path.join(R, "d5-limits", "limits_%s.json" % jur))
        for it in (d or {}).get("items", []):
            if it.get("agent") and it["agent"] not in ids:
                err("d5 %s: unknown agent id %r" % (jur, it["agent"]))
    for jur in ("eu", "fr", "us", "cn"):
        d = jload(os.path.join(R, "d6-recognition", "recognition_%s.json" % jur))
        for it in (d or {}).get("listed_cancers", []):
            for a in [it.get("agent")] + list(it.get("agent_ids") or []) + list(it.get("also_agents") or []):
                if a and a not in ids:
                    err("d6 %s: unknown agent id %r" % (jur, a))

    # ---- jobs
    seen = set()
    sector_jobs = {j for s in wp["sectors"] for j in s["jobs"]}
    for j in wp["jobs"]:
        jid = j["id"]
        if jid in seen:
            err("duplicate job slug %r" % jid)
        seen.add(jid)
        if jid in RESERVED:
            err("job slug %r collides with a reserved page name" % jid)
        if not re.match(r"^[a-z0-9][a-z0-9-]*$", jid):
            err("job slug %r is not url-safe" % jid)
        for c in j["isco"]:
            if not re.match(r"^\d{4}$", c["code"]):
                err("job %s: ISCO-08 code %r is not four digits" % (jid, c["code"]))
        if not j["isco"]:
            err("job %s: no ISCO-08 code" % jid)
        if not (j["name"].get("en") and j["name"].get("zh")):
            err("job %s: name needs en and zh" % jid)
        if jid not in sector_jobs:
            err("job %s is in no sector of scripts/workplace/job_sectors.json" % jid)
        if not j["links"]:
            warn("job %s has no links yet (page shows the draft notice)" % jid)
        if j["iarc_occupation"] and j["links"] and not any(
                l["type"] == "iarc_occupation" for l in j["links"]):
            warn("job %s: D2 says IARC evaluated the occupation but D3 has no iarc_occupation link" % jid)
        for t in j["tasks"]:
            if not (t.get("en") and t.get("zh")):
                err("job %s: task %r needs en and zh" % (jid, t.get("id")))
        task_ids = {t["id"] for t in j["tasks"]}
        for l in j["links"]:
            tag = "%s|%s" % (jid, l["agent"])
            if l["agent"] not in ids:
                err("%s: unknown agent id" % tag)
            if not l["src"]:
                err("%s: link without a source" % tag)
            if not (l["how"].get("en") and l["how"].get("zh")):
                err("%s: missing en or zh 'how' text" % tag)
            for p in l["products"]:
                if not (p.get("en") and p.get("zh")):
                    err("%s: product needs en and zh" % tag)
            for t in l["tasks"]:
                if t not in task_ids:
                    err("%s: task id %r is not in the job's task list" % (tag, t))
            if l["type"] == "task_specific" and not l["tasks"]:
                warn("%s: task_specific link without tasks" % tag)
            if l["status"] != "confirmed":
                pass
    unconf = sum(1 for j in wp["jobs"] for l in j["links"] if l["status"] != "confirmed")
    if unconf:
        warn("%d of %d links are not confirmed by the verification passes (shown as draft)"
             % (unconf, sum(len(j["links"]) for j in wp["jobs"])))

    # ---- agents
    slugs = {}
    for a in wp["agents"]:
        if a["id"] not in ids:
            err("workplace.json agent %r not in the snapshot" % a["id"])
        if a["slug"] in slugs or a["slug"] in RESERVED:
            err("duplicate or reserved agent slug %r" % a["slug"])
        slugs[a["slug"]] = a["id"]
        if not (a["name"].get("en") and a["name"].get("zh")):
            err("agent %s: name needs en and zh" % a["id"])
    linked = {l["agent"] for j in wp["jobs"] for l in j["links"]}
    if linked != {a["id"] for a in wp["agents"]}:
        err("agents in workplace.json differ from the agents linked to jobs")

    # ---- sources: used and not duplicated
    src = wp["sources"]
    keys = [(s["url"], s["citation"], s["locator"], s.get("quote") or "") for s in src]
    if len(keys) != len(set(keys)):
        err("duplicate sources in workplace.json")
    used = set()
    for j in wp["jobs"]:
        for l in j["links"]:
            used.update(l["src"])
            used.update(p["src"] for p in l["prev"] if p.get("src"))
        for x in j["iarc_notes"]:
            used.update(x["src"])
        if j["controls"]:
            used.update(t["src"] for t in j["controls"]["top3"] if t.get("src"))
            used.update(x["src"] for x in j["controls"]["subst"] if x.get("src"))
            for it in j["controls"]["items"]:
                used.update(it["src"])
    for a in wp["agents"]:
        for lst in a["limits"].values():
            used.update(e["src"] for e in lst if e.get("src"))
    for r in wp["recognition"].values():
        used.update(t["src"] for t in r["time_limits"] if t.get("src"))
        used.update(t["src"] for t in r.get("realities", []) if t.get("src"))
        used.update(e["src"] for e in r["listed"] if e.get("src"))
    used.update(b["src"] for b in wp["burden"] if b.get("src"))
    nums = {s["n"] for s in src}
    for n in used - nums:
        err("source number %s is used but not listed" % n)
    for n in nums - used:
        err("source number %s is listed but never used" % n)
    for s in src:
        if not s["url"]:
            err("source %s has no URL" % s["n"])

    # ---- age of regulatory and recognition items
    def check_age(label, day):
        if not day:
            err("%s: no last_checked" % label)
            return
        age = (today - datetime.date.fromisoformat(day)).days
        if age > MAX_AGE_DAYS:
            err("%s: last_checked %s is %d days old (limit 12 months)" % (label, day, age))
    for a in wp["agents"]:
        for jur, lst in a["limits"].items():
            for e in lst:
                check_age("limit %s/%s" % (jur, a["id"]), e.get("last_checked"))
    for jur, r in wp["recognition"].items():
        check_age("recognition %s" % jur, r.get("last_checked"))
        for p in r["programmes"]:
            check_age("recognition %s programme" % jur, p.get("last_checked"))

    # ---- published text in both languages
    for jur, r in wp["recognition"].items():
        for p in r["pathway"]:
            if not (p["step"]["en"] and p["step"]["zh"]):
                err("recognition %s: pathway step needs en and zh" % jur)
        for t in r["time_limits"]:
            if not (t["text"]["en"] and t["text"]["zh"]):
                err("recognition %s: time limit needs en and zh" % jur)
        for p in r["programmes"]:
            if not (p["name"]["en"] and p["name"]["zh"]):
                err("recognition %s: programme name needs en and zh" % jur)
        if not (r["summary"]["en"] and r["summary"]["zh"]):
            err("recognition %s: summary needs en and zh" % jur)
    f = wp.get("framing")
    if not f:
        err("no verified framing figure (D7) for the hub")
    elif not f.get("src"):
        err("framing figure has no source")

    # ---- reachability from the hub (data graph)
    reach = {"hub"}
    sector_listed = {j for s in wp["sectors"] for j in s["jobs"]}
    for j in wp["jobs"]:
        if j["id"] in sector_listed:
            reach.add("job:" + j["id"])
    for jid in list(reach):
        pass
    for j in wp["jobs"]:
        if "job:" + j["id"] in reach:
            for l in j["links"]:
                reach.add("agent:" + l["agent"])
    for a in wp["agents"]:
        if "agent:" + a["id"] not in reach:
            err("agent page %s is not reachable from the hub" % a["slug"])
    for j in wp["jobs"]:
        if "job:" + j["id"] not in reach:
            err("job page %s is not reachable from the hub" % j["id"])

    # ---- the built pages (optional)
    if args.html:
        crawl(err, warn, wp)

    nc = wp["meta"]["controls_jobs"]
    if nc < len(wp["jobs"]):
        warn("D4 controls exist for %d of %d jobs: the others show the protection placeholder" % (nc, len(wp["jobs"])))

    counts = wp["meta"]["counts"]
    print("validate_workplace: %d jobs (%d with links), %d agents, %d links (%d raw D3 links), %d sources"
          % (counts["jobs"], counts["jobs_with_links"], counts["agents"], counts["links"], n_links, len(src)))
    for w in warnings:
        print("  warning:", w)
    for e in errors:
        print("  ERROR:", e)
    print("validate_workplace: %d error(s), %d warning(s)" % (len(errors), len(warnings)))
    sys.exit(1 if errors else 0)


def crawl(err, warn, wp):
    """Follow the links of the built en and zh hubs and check that every built page
    under work/ is reached and that no internal link is dead."""
    from html.parser import HTMLParser

    class Links(HTMLParser):
        def __init__(self):
            super().__init__()
            self.hrefs = []

        def handle_starttag(self, tag, attrs):
            if tag == "a":
                for k, v in attrs:
                    if k == "href" and v:
                        self.hrefs.append(v)

    for lang, base in (("en", ROOT), ("zh", os.path.join(ROOT, "zh"))):
        start = os.path.join(base, "work.html")
        if not os.path.exists(start):
            err("built hub missing: %s" % start)
            continue
        seen, queue = set(), [start]
        while queue:
            p = queue.pop()
            if p in seen:
                continue
            seen.add(p)
            parser = Links()
            with open(p, encoding="utf-8") as fh:
                parser.feed(fh.read())
            for h in parser.hrefs:
                if re.match(r"^(https?:|mailto:|#|javascript:|tel:)", h):
                    continue
                target = os.path.normpath(os.path.join(os.path.dirname(p), h.split("#")[0].split("?")[0]))
                if not target.startswith(ROOT) or os.path.isdir(target) or not target.endswith(".html"):
                    continue
                if not os.path.exists(target):
                    err("dead link %s in %s" % (h, os.path.relpath(p, ROOT)))
                    continue
                rel = os.path.relpath(target, ROOT)
                if os.sep + "work" + os.sep in os.sep + rel or rel.endswith("work.html"):
                    if (lang == "zh") == rel.startswith("zh" + os.sep):
                        queue.append(target)
        built = {os.path.relpath(f, base) for f in glob.glob(os.path.join(base, "work", "**", "*.html"), recursive=True)}
        reached = {os.path.relpath(s, base) for s in seen}
        for b in sorted(built - reached):
            err("%s page %s is not reachable from the hub" % (lang, b))


if __name__ == "__main__":
    main()
