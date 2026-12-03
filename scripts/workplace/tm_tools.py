#!/usr/bin/env python3
"""Tools for the French, Spanish and Russian text of the Work and cancer section.

The pages in these languages take their text from i18n/workplace/<lang>.json (interface strings, by key)
and research/workplace/translations/<lang>.json (data text, keyed by the exact English text). A build with
WORK_TM_EXPORT=<dir> lists what is missing in <dir>/units.json. These commands turn that list into batches
for a translator, check what comes back, and file it.

  python3 scripts/workplace/tm_tools.py split  <units.json> <dir> [--glossary g.json] [--chars 7000]
        writes <dir>/in/b001.json ... (lists of {"id", "en", "where"}) and, for every unit whose English text
        is a name in the glossary, <dir>/pre-<lang>.json; the same batches serve all three languages
  python3 scripts/workplace/tm_tools.py check  <dir> <lang>
        compares <dir>/<lang>/b001.json ... ({"id": "translation"}) with the batches: every id answered,
        placeholders, tags, numbers and addresses kept; prints the problems
  python3 scripts/workplace/tm_tools.py merge  <units.json> <dir> <lang> [--names]
        files the checked translations into the two files the build reads; --names for a batch of official
        names, where a text may stay the same as the English
  python3 scripts/workplace/tm_tools.py audit  <lang>
        checks the two files as they stand in the repository, after corrections made by hand
  python3 scripts/workplace/tm_tools.py review <units.json> <dir> <lang> [parts]
        writes <dir>/review/<lang>-1.json ... for a second reader: every sentence put together by the pages,
        all text on rules, rights and recognition, and every fifth protective measure, as {"id", "en", "tr"}
  python3 scripts/workplace/tm_tools.py reviewall <dir> <lang> [units.json]
        writes <dir>/review2/<lang>-1.json ...: every text of the language as it stands in the repository, for
        a reviser; units.json, if given, adds the page that uses each text
  python3 scripts/workplace/tm_tools.py apply  <accepted.json> <lang>
        files corrections accepted after a review ({"id": "new translation"}); each is tested first
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LANGS = ("fr", "es", "ru")
ORDER = {"ui": 0, "sentence": 1, "data": 2}


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def dump(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(obj, ensure_ascii=False, indent=1) + "\n")


def group_of(u):
    """Units that belong together travel together: by kind, then by the page that first asked for the text."""
    where = u.get("where", "")
    page = re.sub(r"^(zh|fr|es|ru)/", "", where.split(" ")[0])
    return (ORDER.get(u["kind"], 3), page, u.get("key", ""))


def split(units_path, out, glossary=None, chars=7000):
    units = load(units_path)
    gl = load(glossary) if glossary else {}
    names = {}
    for part in ("agents", "cancers", "terms"):
        names.update(gl.get(part, {}))
    pre = {l: {} for l in LANGS}
    todo, seen = [], set()
    for u in units:
        if u["id"] in seen:                 # two interface keys with the same English text: translated once
            continue
        seen.add(u["id"])
        hit = names.get(u["en"])
        if hit and u["kind"] != "ui" and all(hit.get(l) for l in LANGS):
            for l in LANGS:
                pre[l][u["id"]] = hit[l]
        else:
            todo.append(u)
    todo.sort(key=group_of)
    batches, cur, size = [], [], 0
    for u in todo:
        n = len(u["en"]) + 40
        if cur and size + n > chars:
            batches.append(cur)
            cur, size = [], 0
        cur.append({k: u[k] for k in ("id", "en", "where") if k in u})
        size += n
    if cur:
        batches.append(cur)
    for old in glob.glob(os.path.join(out, "in", "b*.json")):
        os.remove(old)
    for i, b in enumerate(batches, 1):
        dump(os.path.join(out, "in", "b%03d.json" % i), b)
    for l in LANGS:
        dump(os.path.join(out, "pre-%s.json" % l), pre[l])
    print("units %d; from the glossary %d; to translate %d in %d batches (%d characters)" % (
        len(units), len(pre["fr"]), len(todo), len(batches), sum(len(u["en"]) for u in todo)))


PLACEHOLDER = re.compile(r"\{[a-z_0-9]+\}")
TAG = re.compile(r"</?[a-zA-Z][^>]*>")
URL = re.compile(r"https?://[^\s\"<>）)]+")
CYR = re.compile(r"[А-Яа-яЁё]")


CHROME6 = re.compile(r"(?i)(chromium|chrome|cromo|хром)(-| |\u00a0)(6|VI)\b")
THOUSANDS = {"fr": "\u202f", "es": "\u00a0", "ru": "\u00a0"}      # as Site.num() writes them


def digits(s):
    """The numbers of a text. "Chromium-6" is a name: its translations may write it without the 6."""
    return sorted(re.findall(r"\d+", CHROME6.sub(r"\1", TAG.sub(" ", s))))


def tidy(en, tr, lang):
    """House style that a script can settle: the thousands separator of the language for every number the
    English writes with a comma, and for French the no-break space before ? ! : ; and inside « », and ’."""
    for m in re.finditer(r"(?<![\d.])(?<!\d,)\d{1,3}(?:,\d{3})+(?!\d|,\d)", en):
        groups = m.group(0).split(",")
        loose = r"(?<![\d.,])" + r"[ \u00a0\u202f.,]?".join(groups) + r"(?![\d])"
        tr = re.sub(loose, THOUSANDS[lang].join(groups), tr)
    if lang == "fr":
        parts = re.split(r"(<[^>]*>|https?://[^\s\"<>）)]+|&[a-z]+;|&#\d+;)", tr)
        for i in range(0, len(parts), 2):
            t = parts[i].replace("'", "\u2019")
            t = re.sub(r"[ \u00a0\u202f]+([?!;])", "\u202f\\1", t)
            t = re.sub(r"[ \u00a0\u202f]+:(?=\s|$)", "\u00a0:", t)
            t = re.sub(r"«[ \u00a0\u202f]*", "«\u00a0", t)
            t = re.sub(r"[ \u00a0\u202f]*»", "\u00a0»", t)
            parts[i] = t
        tr = "".join(parts)
    return tr


def problems(en, tr, lang):
    out = []
    if not isinstance(tr, str) or not tr.strip():
        return ["empty"]
    if sorted(PLACEHOLDER.findall(en)) != sorted(PLACEHOLDER.findall(tr)):
        out.append("placeholders differ")
    if sorted(TAG.findall(en)) != sorted(TAG.findall(tr)):
        out.append("tags differ")
    if sorted(URL.findall(en)) != sorted(URL.findall(tr)):
        out.append("addresses differ")
    if digits(en) != digits(tr):
        out.append("numbers differ: %s / %s" % (" ".join(digits(en)), " ".join(digits(tr))))
    if len(en) > 40 and not 0.45 < len(tr) / len(en) < 2.6:
        out.append("length %d against %d" % (len(tr), len(en)))
    if (en.startswith(" ") != tr.startswith(" ")) or (en.endswith(" ") != tr.endswith(" ")):
        out.append("leading or trailing space differs")
    words = len(re.findall(r"[A-Za-z]{3,}", TAG.sub(" ", URL.sub(" ", en))))
    if words >= 4 and tr.strip() == en.strip():
        out.append("same as the English")
    if lang == "ru" and words >= 4 and not CYR.search(tr):
        out.append("no Cyrillic letters")
    if lang != "ru" and CYR.search(tr) and not CYR.search(en):
        out.append("Cyrillic letters")
    if re.search(r"[一-鿿]", tr) and not re.search(r"[一-鿿]", en):
        out.append("Chinese characters")
    return out


def answers(out, lang):
    """All translations of a language: the glossary names, then the batches."""
    got = {}
    pre = os.path.join(out, "pre-%s.json" % lang)
    if os.path.exists(pre):
        got.update(load(pre))
    for f in sorted(glob.glob(os.path.join(out, lang, "b*.json"))):
        got.update(load(f))
    fix = os.path.join(out, lang, "fixes.json")         # corrections after review, by id; they win
    if os.path.exists(fix):
        got.update(load(fix))
    en = {}
    for f in glob.glob(os.path.join(out, "in", "b*.json")):
        en.update({u["id"]: u["en"] for u in load(f)})
    return {k: (tidy(en[k], v, lang) if k in en and isinstance(v, str) else v) for k, v in got.items()}


def check(out, lang, quiet=False):
    got = answers(out, lang)
    bad, missing = [], 0
    for f in sorted(glob.glob(os.path.join(out, "in", "b*.json"))):
        name = os.path.basename(f)
        for u in load(f):
            if u["id"] not in got:
                missing += 1
                if not os.path.exists(os.path.join(out, lang, name)):
                    continue                    # the whole batch is not there yet
                bad.append((name, u["id"], "not answered", u["en"][:70]))
                continue
            for p in problems(u["en"], got[u["id"]], lang):
                bad.append((name, u["id"], p, u["en"][:70]))
    if not quiet:
        for b in bad:
            print("%s %s  %s  | %s" % b)
        print("%s: %d translations, %d not yet translated, %d problems" % (lang, len(got), missing, len(bad)))
    return bad, missing


NAME_ONLY = ("same as the English", "no Cyrillic letters")


def merge(units_path, out, lang, names=False):
    """names: the batch holds official names, which may stay as they are in the English."""
    units = load(units_path)
    got = answers(out, lang)
    bad, _missing = check(out, lang, quiet=True)
    skip = {b[1] for b in bad if not (names and b[2] in NAME_ONLY)}
    ui_path = os.path.join(ROOT, "i18n", "workplace", lang + ".json")
    tm_path = os.path.join(ROOT, "research", "workplace", "translations", lang + ".json")
    ui = load(ui_path) if os.path.exists(ui_path) else {}
    tm = load(tm_path) if os.path.exists(tm_path) else {}
    n = 0
    for u in units:
        tr = got.get(u["id"])
        if tr is None or u["id"] in skip:
            continue
        if u["kind"] == "ui":
            ui[u["key"]] = tr
        else:
            tm[u["en"]] = tr
        n += 1
    dump(ui_path, ui)
    dump(tm_path, dict(sorted(tm.items())))
    print("%s: %d filed (%d interface strings, %d texts in the memory); %d left out for problems" % (lang, n, len(ui), len(tm), len(skip)))


def audit(lang):
    """The two files the build reads, as they stand: every translation against its English."""
    en_ui = load(os.path.join(ROOT, "i18n", "workplace", "en.json"))
    ui = load(os.path.join(ROOT, "i18n", "workplace", lang + ".json"))
    tm = load(os.path.join(ROOT, "research", "workplace", "translations", lang + ".json"))
    bad = []
    for k, tr in ui.items():
        bad += [("string " + k, p) for p in problems(en_ui.get(k, ""), tr, lang)]
    for en, tr in tm.items():
        bad += [(en[:70], p) for p in problems(en, tr, lang) if p not in NAME_ONLY]
    for b in bad:
        print("%s  | %s" % (b[1], b[0]))
    print("%s: %d interface strings (%d of %d keys), %d texts in the memory, %d problems" % (
        lang, len(ui), len(set(ui) & set(en_ui)), len(en_ui), len(tm), len(bad)))
    return bad


LEGAL = ("rules", "pat_route", "route_steps", "rec_cell", "rights", "recognition")
LEGAL_KEYS = ("retaliation", "v2_duty", "rights", "rec_", "recognition", "jur_", "pat_", "rf2_p", "hazard", "mt_notice", "v2_note")
MEASURES = ("meas_list", "by_task", "top3_text")


def review(units_path, out, lang, parts=2):
    got = answers(out, lang)
    picked, k = [], 0
    for u in load(units_path):
        fn = u.get("where", "").split(" ")[-1]
        take = u["kind"] == "sentence" or fn in LEGAL or (u["kind"] == "ui" and u.get("key", "").startswith(LEGAL_KEYS))
        if not take and fn in MEASURES:
            k += 1
            take = k % 5 == 0
        if take and u["id"] in got:
            picked.append({"id": u["id"], "en": u["en"], "tr": got[u["id"]]})
    size = -(-len(picked) // parts)
    for i in range(parts):
        dump(os.path.join(out, "review", "%s-%d.json" % (lang, i + 1)), picked[i * size:(i + 1) * size])
    print("%s: %d texts for a second reader, in %d files (%d characters)" % (lang, len(picked), parts, sum(len(x["en"]) + len(x["tr"]) for x in picked)))


def text_id(en):
    import hashlib
    return "tm:" + hashlib.sha1(en.encode("utf-8")).hexdigest()[:12]


def committed(lang):
    """Every text of a language as the build reads it: {id: (English, translation, kind, key)}."""
    en_ui = load(os.path.join(ROOT, "i18n", "workplace", "en.json"))
    ui = load(os.path.join(ROOT, "i18n", "workplace", lang + ".json"))
    tm = load(os.path.join(ROOT, "research", "workplace", "translations", lang + ".json"))
    out = {"ui:" + k: (en_ui[k], v, "ui", k) for k, v in ui.items() if k in en_ui}
    out.update({text_id(en): (en, tr, "tm", en) for en, tr in tm.items()})
    return out


def reviewall(out, lang, units_path=None, chars=110000):
    """All committed text of a language for a reviser, in files of about `chars` characters, one text per line."""
    where = {}
    for u in (load(units_path) if units_path else []):
        where.setdefault("ui:" + u["key"] if u["kind"] == "ui" else text_id(u["en"]), u.get("where", ""))
    rows = [{"id": i, "where": where.get(i, ""), "en": en, "tr": tr}
            for i, (en, tr, _kind, _key) in committed(lang).items() if en.strip() != tr.strip()]
    rows.sort(key=lambda r: (0 if r["id"].startswith("ui:") else 1, re.sub(r"^(zh|fr|es|ru)/", "", r["where"].split(" ")[0]), r["id"]))
    parts, size = [[]], 0
    for r in rows:
        n = len(r["en"]) + len(r["tr"])
        if size + n > chars and parts[-1]:
            parts.append([])
            size = 0
        parts[-1].append(r)
        size += n
    os.makedirs(os.path.join(out, "review2"), exist_ok=True)
    for i, p in enumerate(parts):
        with open(os.path.join(out, "review2", "%s-%d.json" % (lang, i + 1)), "w", encoding="utf-8") as fh:
            fh.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in p) + "\n]\n")
    print("%s: %d texts for a reviser in %d files (%d characters)" % (lang, len(rows), len(parts), sum(len(r["en"]) + len(r["tr"]) for r in rows)))


def apply_fixes(path, lang, write=True):
    """Corrections accepted after review ({id: new translation}) go into the two files the build reads."""
    have = committed(lang)
    ui_path = os.path.join(ROOT, "i18n", "workplace", lang + ".json")
    tm_path = os.path.join(ROOT, "research", "workplace", "translations", lang + ".json")
    ui, tm = load(ui_path), load(tm_path)
    n, bad = 0, []
    for i, new in load(path).items():
        if i not in have:
            bad.append((i, "no such text"))
            continue
        en, old, kind, key = have[i]
        new = tidy(en, new, lang)
        p = problems(en, new, lang)
        if p:
            bad.append((i, "; ".join(p)))
            continue
        if new != old:
            (ui if kind == "ui" else tm)[key] = new
            n += 1
    for b in bad:
        print("%s  | %s" % b)
    if write and n:
        dump(ui_path, ui)
        dump(tm_path, dict(sorted(tm.items())))
    print("%s: %d corrections %s, %d refused" % (lang, n, "filed" if write else "would be filed", len(bad)))
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) in (3, 4) and a[0] == "reviewall":
        reviewall(a[1], a[2], a[3] if len(a) == 4 else None)
        sys.exit(0)
    if len(a) == 3 and a[0] == "apply":
        sys.exit(1 if apply_fixes(a[1], a[2]) else 0)
    if len(a) >= 3 and a[0] == "split":
        opt = dict(zip(a[3::2], a[4::2]))
        split(a[1], a[2], opt.get("--glossary"), int(opt.get("--chars", 7000)))
    elif len(a) == 3 and a[0] == "check":
        sys.exit(1 if check(a[1], a[2])[0] else 0)
    elif len(a) in (4, 5) and a[0] == "merge" and a[4:] in ([], ["--names"]):
        merge(a[1], a[2], a[3], names=len(a) == 5)
    elif len(a) == 2 and a[0] == "audit":
        sys.exit(1 if audit(a[1]) else 0)
    elif len(a) in (4, 5) and a[0] == "review":
        review(a[1], a[2], a[3], int(a[4]) if len(a) == 5 else 2)
    else:
        sys.exit(__doc__)
