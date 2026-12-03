#!/usr/bin/env python3
"""Apply a reviewed list of wording changes to the Chinese text of the Work and cancer section.

    python3 scripts/workplace/apply_text_changes.py research/workplace/zh-review-2026-12-03.json

The file is a JSON list of {"id", "zh_old", "zh_new", "type", "reason"}. An id "ui:<key>" names a
string in i18n/workplace/zh.json. Any other id is a data string: every string value in the research
files that equals zh_old exactly is replaced. Nothing is matched loosely; an item that matches
nothing is reported and left alone. Re-runnable: applied items simply match nothing the second time.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(ROOT, "research", "workplace")
UI = os.path.join(ROOT, "i18n", "workplace", "zh.json")


def research_files():
    for base, dirs, files in os.walk(R):
        dirs[:] = sorted(d for d in dirs if d not in ("work", "panel", "verify"))
        for f in sorted(files):
            if f.endswith(".json"):
                yield os.path.join(base, f)


def swap(o, table, hits):
    """Replace string values found in table; returns the new object."""
    if isinstance(o, dict):
        return {k: (v if k in ("_about", "notes") else swap(v, table, hits)) for k, v in o.items()}
    if isinstance(o, list):
        return [swap(v, table, hits) for v in o]
    if isinstance(o, str) and o in table:
        hits[o] = hits.get(o, 0) + 1
        return table[o]
    return o


def main(path):
    items = json.load(open(path, encoding="utf-8"))
    ui = json.load(open(UI, encoding="utf-8"))
    table, hits, ui_done, missed = {}, {}, 0, []
    for it in items:
        old, new = it["zh_old"], it["zh_new"]
        if not new.strip() or old == new:
            continue
        if it["id"].startswith("ui:"):
            key = it["id"][3:]
            if ui.get(key) == old:
                ui[key] = new
                ui_done += 1
            elif old in ui.get(key, "") and ui[key].count(old) == 1:
                ui[key] = ui[key].replace(old, new)
                ui_done += 1
            elif ui.get(key) != new and new not in ui.get(key, ""):
                missed.append(it["id"])
        else:
            table[old] = new
    with open(UI, "w", encoding="utf-8") as fh:
        json.dump(ui, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    changed = 0
    for f in research_files():
        raw = open(f, encoding="utf-8").read()
        d = json.loads(raw)
        before = dict(hits)
        d2 = swap(d, table, hits)
        if hits != before:
            # write the file back in the layout it had, so the diff shows wording only
            style = [(i, nl) for i in (1, 2, None) for nl in ("\n", "") if json.dumps(d, ensure_ascii=False, indent=i) + nl == raw]
            if not style:
                sys.exit("apply_text_changes: %s has a layout this script cannot keep; change it by hand" % f)
            with open(f, "w", encoding="utf-8") as fh:
                fh.write(json.dumps(d2, ensure_ascii=False, indent=style[0][0]) + style[0][1])
            changed += 1
    missed += [it["id"] for it in items if not it["id"].startswith("ui:") and it["zh_old"] not in hits and it["zh_old"] != it["zh_new"]]
    print("interface strings changed: %d; data strings changed: %d (in %d places, %d files)" % (ui_done, len(hits), sum(hits.values()), changed))
    print("matched nothing: %d %s" % (len(missed), missed[:40]))


if __name__ == "__main__":
    main(sys.argv[1])
