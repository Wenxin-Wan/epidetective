#!/usr/bin/env python3
"""Static check of the built Work and cancer section: every relative link and file reference resolves,
every #anchor exists, no page of the section is noindex, Chinese pages have no long runs of English."""
import html
import os
import posixpath
import re
import sys

ROOT = sys.argv[1]
pages = ["work.html", "zh/work.html", "fr/work.html", "es/work.html", "ru/work.html"]
for lang in ("", "zh/", "fr/", "es/", "ru/"):
    for base, _, files in sorted(os.walk(os.path.join(ROOT, lang, "work"))):
        pages += sorted(os.path.relpath(os.path.join(base, f), ROOT).replace(os.sep, "/") for f in files if f.endswith(".html"))
ids, bad, eng = {}, [], []


def read(p):
    return open(os.path.join(ROOT, p), encoding="utf-8").read()


def page_ids(p):
    if p not in ids:
        ids[p] = (set(re.findall(r'\sid="([^"]+)"', read(p))) if p.endswith(".html") else set()) if os.path.isfile(os.path.join(ROOT, p)) else None
    return ids[p]


for p in pages:
    t = read(p)
    if 'content="noindex"' in t:
        bad.append("%s: noindex" % p)
    refs = [html.unescape(v) for v in re.findall(r'<a\b[^>]*?\shref="([^"]*)"', t, re.S)]
    refs += re.findall(r'<link rel="(?:stylesheet|preload)"[^>]*?href="([^"]*)"', t)
    refs += re.findall(r'<(?:script|img)\b[^>]*?\ssrc="([^"]*)"', t) + re.findall(r'data-index="([^"]*)"', t)
    for ref in refs:
        if re.match(r"^(https?:|mailto:|tel:)", ref):
            continue
        if ref.startswith("/"):
            if not os.path.exists(os.path.join(ROOT, ref.lstrip("/").split("?")[0].split("#")[0])):
                bad.append("%s -> %s" % (p, ref))
            continue
        path, _, frag = ref.partition("#")
        path = path.split("?")[0]
        target = posixpath.normpath(posixpath.join(posixpath.dirname(p), path)) if path else p
        if path.endswith("/"):
            target += "/index.html"
        if page_ids(target) is None and not os.path.exists(os.path.join(ROOT, target)):
            bad.append("%s -> %s (missing)" % (p, ref))
        elif frag and target.endswith(".html") and page_ids(target) is not None and frag not in page_ids(target):
            bad.append("%s -> %s (no anchor)" % (p, ref))
    if p.startswith("zh/work/") and not p.endswith("method.html") and os.environ.get("WORK_ENGLISH_RUNS"):
        body = t[t.index("<main"):t.index("</main>")]
        body = re.sub(r'<section class="w-sec" id="sources">.*?</section>', "", body, flags=re.S)   # source titles stay in their language
        body = re.sub(r"<(script|style|svg)\b.*?</\1>", "", body, flags=re.S)
        text = html.unescape(re.sub(r"<[^>]+>", "\n", body))
        for run in re.findall(r"[A-Za-z][A-Za-z ,'’-]{38,}", text):
            eng.append("%s: %s" % (p, run.strip()[:90]))
print("pages checked:", len(pages))
print("bad references:", len(bad))
for b in bad[:40]:
    print("  ", b)
print("English runs on Chinese job pages:", len(eng))
seen = set()
for e in eng:
    k = e.split(": ", 1)[1]
    if k not in seen:
        seen.add(k)
        print("  ", e)
    if len(seen) > 40:
        break
