#!/usr/bin/env python3
"""Combine the two verification passes into a publish status for every job x agent link.

Reads (relative to the repository root):
  research/workplace/d3-links/<job>.json   the links (author pass, D3)
  research/workplace/verify/v1-<job>.json  V1: independent source check of each link
  research/workplace/verify/v2-<job>.json  V2: blind re-derivation and diff against D3

Writes:
  research/workplace/verify/status.json    {"<job>|<agent>": "confirmed|disputed|rejected|unchecked"}
  research/workplace/verify/disputes.json  every link that is not confirmed, and every agent V2
                                           found that D3 lacks, with the reasons, for review

Rules (plan Phase 1 step 8; panel decision 15):
  confirmed  V1 says supported (or partly supported with no "no" on occurs or type/tier),
             and V2 does not list the link as doubtful or disagree on its type or tier.
  rejected   V1 says not_supported.
  disputed   anything else that was checked (partly supported with a "no", V2 doubts it,
             type/tier disagreement, a source that could not be opened).
  unchecked  V1 or V2 output missing for the job.
Only confirmed links are published (build_workplace_data.py --publish).

Usage: python3 scripts/workplace/merge_verification.py
"""
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(ROOT, "research", "workplace")


def load(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        return None
    except json.JSONDecodeError as e:
        sys.exit("merge_verification: %s is not valid JSON: %s" % (os.path.relpath(path, ROOT), e))


def items(doc):
    if doc is None:
        return []
    return doc.get("items", []) if isinstance(doc, dict) else doc


def main():
    status, disputes = {}, []
    counts = {"confirmed": 0, "disputed": 0, "rejected": 0, "unchecked": 0}
    for path in sorted(glob.glob(os.path.join(R, "d3-links", "*.json"))):
        d3 = load(path)
        if not isinstance(d3, dict) or "job" not in d3:
            continue
        # the file name is the canonical job id (some files store "job" as {"id", "name"})
        job = os.path.splitext(os.path.basename(path))[0]
        v1 = load(os.path.join(R, "verify", "v1-%s.json" % job))
        v2 = load(os.path.join(R, "verify", "v2-%s.json" % job))
        # A reconciliation file (verify/reconcile-<job>.json, see BRIEF-RECONCILE.md) is the
        # final word for its job: keep/fix -> confirmed, drop -> rejected, add -> needs its own
        # V1 check (verify/v1add-<job>.json) before it counts as confirmed.
        rec = load(os.path.join(R, "verify", "reconcile-%s.json" % job))
        if isinstance(rec, dict):
            v1add = {e.get("agent"): e for e in items(load(os.path.join(R, "verify", "v1add-%s.json" % job)))
                     if isinstance(e, dict)}
            rec_by_agent = {e.get("agent"): e for e in items(rec) if isinstance(e, dict)}
            for link in items(d3):
                agent = link.get("agent")
                key = "%s|%s" % (job, agent)
                r = rec_by_agent.get(agent)
                if r is None:
                    st, reasons = "disputed", ["link not covered by the reconciliation file"]
                elif r.get("final") == "pending_v1":
                    a = v1add.get(agent)
                    verdict = (a or {}).get("verdict")
                    st = ("confirmed" if verdict in ("supported", "partly_supported") else
                          "rejected" if verdict == "not_supported" else "unchecked")
                    reasons = ["added from V2; V1 check of the addition: %s" % (verdict or "missing")]
                else:
                    st = {"confirmed": "confirmed", "rejected": "rejected"}.get(r.get("final"), "disputed")
                    reasons = r.get("basis", [])
                status[key] = st
                counts[st] += 1
                if st != "confirmed":
                    disputes.append({"job": job, "agent": agent, "status": st, "reasons": reasons})
            continue

        v1_by_agent = {e.get("agent"): e for e in items(v1) if isinstance(e, dict)}
        # V2 writes its blind derivation first and the diff afterwards; until the diff is a
        # dict the pass is not finished, so the job counts as unchecked.
        diff = v2.get("diff") if isinstance(v2, dict) else None
        if not isinstance(diff, dict):
            v2, diff = None, {}

        def by_agent(entries):
            out = {}
            for e in entries or []:
                if isinstance(e, dict):
                    out[e.get("agent")] = e
                elif isinstance(e, str):
                    out[e] = {"agent": e}
            return out
        doubtful = by_agent(diff.get("extra_in_d3"))
        typetier = by_agent(diff.get("type_or_tier"))

        for link in items(d3):
            agent = link.get("agent")
            key = "%s|%s" % (job, agent)
            reasons = []
            if v1 is None or v2 is None:
                st = "unchecked"
                reasons.append("V1 missing" if v1 is None else "V2 missing")
            else:
                e1 = v1_by_agent.get(agent)
                if e1 is None:
                    st = "disputed"
                    reasons.append("V1 has no entry for this link")
                else:
                    verdict = e1.get("verdict")
                    checks = e1.get("checks", {})
                    if verdict == "not_supported":
                        st = "rejected"
                    elif verdict == "supported" or (
                            verdict == "partly_supported"
                            and checks.get("occurs") != "no" and checks.get("type_tier") != "no"):
                        st = "confirmed"
                    else:
                        st = "disputed"
                    if verdict != "supported":
                        reasons.append("V1: %s" % verdict)
                    reasons += ["V1: %s" % i for i in e1.get("issues", [])]
                if agent in doubtful:
                    if st == "confirmed":
                        st = "disputed"
                    reasons.append("V2 doubts it: %s" % doubtful[agent].get("why_doubtful", ""))
                if agent in typetier:
                    t = typetier[agent]
                    if st == "confirmed":
                        st = "disputed"
                    reasons.append("V2 type/tier: D3 %s, V2 %s (%s)" % (t.get("d3"), t.get("v2"), t.get("why", "")))
            status[key] = st
            counts[st] += 1
            if st != "confirmed":
                disputes.append({"job": job, "agent": agent, "status": st,
                                 "d3": {"type": link.get("type"), "tier": link.get("tier"),
                                        "confidence": link.get("confidence")},
                                 "reasons": reasons})
        for miss in diff.get("missing_in_d3") or []:
            if isinstance(miss, str):
                miss = {"agent": miss}
            if not isinstance(miss, dict):
                continue
            disputes.append({"job": job, "agent": miss.get("agent"), "status": "candidate_addition",
                             "reasons": ["V2 found it, D3 lacks it: %s" % miss.get("why", "")],
                             "sources": miss.get("sources", [])})

    out = os.path.join(R, "verify")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "status.json"), "w", encoding="utf-8") as fh:
        json.dump({"_about": "Made by scripts/workplace/merge_verification.py; do not edit by hand.",
                   "counts": counts, "status": status}, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    with open(os.path.join(out, "disputes.json"), "w", encoding="utf-8") as fh:
        json.dump({"_about": "Links not confirmed by both passes, and V2's candidate additions. "
                             "Resolve by editing the D3 file (or dropping the link) and re-running "
                             "the verification for that job.",
                   "items": disputes}, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    adds = sum(1 for d in disputes if d["status"] == "candidate_addition")
    print("links: %s; candidate additions from V2: %d" % (
        ", ".join("%s %d" % kv for kv in counts.items()), adds))


if __name__ == "__main__":
    main()
