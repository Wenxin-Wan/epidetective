#!/usr/bin/env python3
"""Snapshot the Cancer Evidence Explorer's agents for the Work and cancer section.

The explorer (tools.epidetective.com/cancer) is one hand-maintained index.html in
its own repository. The workplace pages link to its entries and must use exactly
the same agent ids, IARC groups and cancer links, so this script copies the
fields they need into data/workplace/explorer_agents.json, with the explorer's
commit and a hash of the file. CI and the validator read only this snapshot.

Usage (from the repository root):
    python3 scripts/workplace/snapshot_explorer.py [path/to/cancer-evidence-explorer/index.html]

The default path is the sibling checkout ../cancer-evidence-explorer/index.html.
"""
import datetime
import hashlib
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEFAULT_SRC = os.path.join(os.path.dirname(ROOT), "cancer-evidence-explorer", "index.html")
OUT = os.path.join(ROOT, "data", "workplace", "explorer_agents.json")


def fail(msg):
    sys.exit("snapshot_explorer: " + msg)


def embedded(text, marker):
    """The JSON value that follows `marker` (e.g. 'const DATA') and its '='."""
    i = text.find(marker)
    if i < 0:
        fail("no %r in the explorer page" % marker)
    j = text.find("=", i) + 1
    value, _ = json.JSONDecoder().raw_decode(text[j:].lstrip())
    return value


def git_commit(path):
    try:
        out = subprocess.run(["git", "-C", os.path.dirname(path), "rev-parse", "HEAD"],
                             capture_output=True, text=True, check=True)
        return out.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def e_vol(data, aid):
    return next((e.get("iarc_vol") for e in data["exposures"] if e["id"] == aid), None) or "?"


def pick(d, keys):
    return {k: d[k] for k in keys if d.get(k) not in (None, "", [])}


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SRC
    if not os.path.exists(src):
        fail("explorer page not found: %s" % src)
    raw = open(src, "rb").read()
    data = embedded(raw.decode("utf-8"), "const DATA")

    cancers = {}
    for c in data["cancers"]:
        cancers[c["id"]] = {
            "id": c["id"],
            "name": {"en": c["name"], "zh": (c.get("name_i18n") or {}).get("zh")},
            "organ": c.get("organ"),
            "organ_plain": c.get("organ_plain"),
        }

    links = {}
    for l in data["links"]:
        row = {"cancer": l["cancer"], "evidence": l["evidence"]}
        if l.get("unverified"):          # in IARC's table by cancer site, but not named in the evaluation text of this volume
            row["table_only"] = l.get("unverified_volume") or e_vol(data, l["exposure"])
        links.setdefault(l["exposure"], []).append(row)

    agents = []
    for e in data["exposures"]:
        ctx = e.get("context") or {}
        ctx_zh = ((e.get("context_i18n") or {}).get("zh")) or {}
        ev = e.get("evaluation") or {}
        agents.append({
            "id": e["id"],
            "slug": e["slug"],
            "name": {"en": e["name"], "zh": (e.get("name_i18n") or {}).get("zh")},
            "category": e.get("category"),
            "group": e.get("group"),
            "group_label": e.get("group_label"),
            "iarc_vol": e.get("iarc_vol"),
            "iarc_year": e.get("iarc_year"),
            "evaluation_url": ev.get("url") if isinstance(ev, dict) else None,
            "context": pick(ctx, ["what", "found_in", "who", "route", "when", "reduce",
                                  "dose_work", "dose_unit", "code"]),
            "context_zh": pick(ctx_zh, ["what", "found_in", "who", "reduce"]),
            "cancers": sorted(links.get(e["id"], []), key=lambda x: (x["evidence"] != "Sufficient", x["cancer"])),
        })

    snap = {
        "_about": "Copied from the Cancer Evidence Explorer by scripts/workplace/snapshot_explorer.py. "
                  "Do not edit by hand; re-run the script after the explorer changes.",
        "meta": {
            "explorer_commit": git_commit(src),
            "explorer_sha256": hashlib.sha256(raw).hexdigest(),
            "explorer_built": data["meta"].get("built"),
            "list_date": data["meta"].get("list_date"),
            "snapshot_date": datetime.date.today().isoformat(),
            "counts": {"agents": len(agents), "cancers": len(cancers), "links": len(data["links"])},
        },
        "cancers": sorted(cancers.values(), key=lambda c: c["id"]),
        "agents": agents,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(snap, fh, ensure_ascii=False, indent=1, sort_keys=False)
        fh.write("\n")
    print("wrote %s: %d agents, %d cancers, %d links (explorer %s)" % (
        os.path.relpath(OUT, ROOT), len(agents), len(cancers), len(data["links"]),
        (snap["meta"]["explorer_commit"] or "?")[:7]))


if __name__ == "__main__":
    main()
