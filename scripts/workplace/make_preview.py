#!/usr/bin/env python3
"""Pack a private preview of chosen "Work and cancer" pages from the real build output.

    python3 scripts/workplace/make_preview.py <out-dir>

Run `python3 build_site.py` first. The preview never goes into the repo: <out-dir> is a scratch folder.

What it writes
  <out-dir>/bundle/...     the chosen pages and the files they load, at the site's own paths
  <out-dir>/bundle/index.html   page.html inside a bare skeleton, for looking at the bundle on a local server
  <out-dir>/page.html      the English hub without <html>/<head>/<body>, the form an Artifact page takes
  <out-dir>/manifest.json  the list of bundle files to publish beside page.html

What it changes in the copies (the build output itself is not touched)
  - A link to a page that is not in the bundle loses its href and gets data-np (styled as greyed text),
    so nothing in the preview leads nowhere. Links to pages that are live on the site point to the site.
  - mailto: links become plain text. Links to other sites open in a new tab.
  - A slim banner says what the preview holds. The print button is hidden (a preview frame cannot print).
  - The search list keeps the jobs only (agent pages are not in the bundle).
  - One expression in the copy of work.js, so the hub filter still finds rows whose link was made inert.

It fails if any link, file reference or #anchor in the bundle does not resolve.
"""
import html
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIVE = "https://epidetective.com/"
JOBS = ["painter", "hairdresser", "electronics-assembly"]
PAGES = ["work.html"] + ["work/%s.html" % j for j in JOBS] + ["zh/work.html"] + ["zh/work/%s.html" % j for j in JOBS]
ASSETS = ["site.css", "assets/workplace/work.css", "assets/workplace/work.js"]
NAMES = {"en": {"painter": "Painter", "hairdresser": "Hairdresser", "electronics-assembly": "Electronics assembly"},
         "zh": {"painter": "油漆工", "hairdresser": "理发师", "electronics-assembly": "电子厂装配"}}
BANNER = {
    "en": ("Preview, not live.", "Pages in it:", "Grey links are not included.", "Hide", "Not in this preview"),
    "zh": ("预览版，尚未上线。", "可打开：", "灰色链接不在本预览内。", "收起", "不在本预览内"),
}
CSS = """
.pv-bar{background:#22241F;color:#F1F0EA;font:500 13px/1.45 system-ui,-apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;padding:7px max(16px,env(safe-area-inset-right,0px)) 7px max(16px,env(safe-area-inset-left,0px));display:flex;gap:6px 12px;flex-wrap:wrap;align-items:baseline;justify-content:center}
.pv-bar b{font-weight:700}
@media (max-width:600px){.pv-bar{font-size:12px;justify-content:flex-start}}
.pv-bar a{color:#F1F0EA;text-decoration:underline;text-underline-offset:2px}
.pv-bar button{font:inherit;color:#F1F0EA;background:none;border:1px solid rgba(241,240,234,.45);border-radius:4px;padding:0 7px;cursor:pointer}
a[data-np]{cursor:default;text-decoration:none!important}
a[data-np],a[data-np] .ix-n{color:#8a8a80!important}
a[data-np]:hover{background:none!important}
.j2-print{display:none!important}
@media print{.pv-bar{display:none}}
"""

A_TAG = re.compile(r"<a\b([^>]*)>", re.S)
HREF = re.compile(r'\shref="([^"]*)"')


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def live_paths():
    """Files on the main branch, which is what the live site serves."""
    out = subprocess.run(["git", "-C", ROOT, "ls-tree", "-r", "--name-only", "origin/main"],
                         capture_output=True, text=True, check=True).stdout
    return set(out.split("\n"))


def resolve(page, ref):
    """Bundle path a relative reference points to, and its #fragment."""
    ref, _, frag = ref.partition("#")
    if not ref:
        return page, frag
    path = posixpath.normpath(posixpath.join(posixpath.dirname(page), ref))
    if ref.endswith("/"):
        path += "/index.html"
    return path, frag


def is_work(path):
    return bool(re.match(r"^([a-z]{2}/)?work(\.html$|/)", path))


def rewrite_links(page, text, live, counts):
    lang = "zh" if page.startswith("zh/") else "en"
    tip = BANNER[lang][4]

    def one(m):
        attrs = m.group(1)
        h = HREF.search(attrs)
        if not h:
            return m.group(0)
        ref = html.unescape(h.group(1))
        if ref.startswith("#"):
            return m.group(0)
        if ref.startswith(LIVE) and is_work(ref[len(LIVE):]):
            # the page's own address on the site, where it is not published yet
            counts["not in preview"] += 1
            return '<a%s data-np="%s" title="%s" aria-disabled="true">' % (HREF.sub("", attrs, 1), html.escape(h.group(1)), tip)
        if ref.startswith(("http://", "https://")):
            counts["other sites"] += 1
            return m.group(0) if "target=" in attrs else '<a%s target="_blank" rel="noopener">' % attrs
        if ref.startswith("mailto:"):
            counts["mail"] += 1
            return "<a%s>" % HREF.sub("", attrs, 1)
        if ref.startswith("/"):
            raise SystemExit("%s: root-relative link %r" % (page, ref))
        path, frag = resolve(page, ref)
        if path in PAGES:
            counts["in preview"] += 1
            return m.group(0)
        if not is_work(path) and path in live:
            counts["live site"] += 1
            url = LIVE + path + ("#" + frag if frag else "")
            return '<a%s target="_blank" rel="noopener">' % HREF.sub(lambda _: ' href="%s"' % html.escape(url), attrs, 1)
        counts["not in preview"] += 1
        return '<a%s data-np="%s" title="%s" aria-disabled="true">' % (HREF.sub("", attrs, 1), html.escape(h.group(1)), tip)

    return A_TAG.sub(one, text)


def banner(page):
    lang = "zh" if page.startswith("zh/") else "en"
    b = BANNER[lang]
    pre = posixpath.relpath(".", posixpath.dirname(page) or ".")
    here = "zh/" if lang == "zh" else ""

    def link(target, label):
        if target == page:
            return "<b>%s</b>" % label
        return '<a href="%s">%s</a>' % (posixpath.normpath(posixpath.join(pre, target)), label)

    other = page[3:] if lang == "zh" else "zh/" + page
    items = [link("%swork/%s.html" % (here, j), NAMES[lang][j]) for j in JOBS]
    items += [link(here + "work.html", "职业索引" if lang == "zh" else "Job index"), link(other, "English" if lang == "zh" else "中文")]
    sep = "" if lang == "zh" else " "
    return ('<div class="pv-bar" role="note"><span><b>%s</b>%s%s %s%s%s</span>'
            '<button type="button" onclick="this.parentNode.remove()">%s</button></div>'
            % (b[0], sep, b[1], " · ".join(items), "。" if lang == "zh" else ".", sep + b[2], b[3]))


def process(page, live, counts):
    text = read(page)
    # favicons sit at the site root, which a preview does not have
    text = re.sub(r'<link rel="(?:icon|alternate icon|apple-touch-icon)"[^>]*>\n?', "", text)
    text = rewrite_links(page, text, live, counts)
    text = text.replace("</head>", "<style>%s</style>\n</head>" % CSS, 1)
    text, n = re.subn(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + banner(page), text, count=1)
    if n != 1:
        raise SystemExit("%s: no <body>" % page)
    if '<meta name="robots" content="noindex">' not in text:
        text = text.replace("</head>", '<meta name="robots" content="noindex">\n</head>', 1)
    return text


def refs_in(page, text):
    """Every reference a browser would follow from this page: (kind, value)."""
    out = [("a", html.unescape(v)) for v in re.findall(r'<a\b[^>]*?\shref="([^"]*)"', text, re.S)]
    out += [("file", v) for v in re.findall(r'<link rel="(?:stylesheet|preload)"[^>]*?href="([^"]*)"', text)]
    out += [("file", v) for v in re.findall(r'<(?:script|img|source)\b[^>]*?\ssrc="([^"]*)"', text)]
    out += [("file", v) for v in re.findall(r'data-index="([^"]*)"', text)]
    return out


def check(bundle, files):
    ids = {}
    for p in files:
        if p.endswith(".html"):
            ids[p] = set(re.findall(r'\sid="([^"]+)"', open(os.path.join(bundle, p), encoding="utf-8").read()))
    bad = []
    for p in sorted(ids):
        text = open(os.path.join(bundle, p), encoding="utf-8").read()
        for kind, ref in refs_in(p, text):
            if ref.startswith(("http://", "https://")):
                if kind == "file":
                    bad.append("%s loads a file from another site: %s" % (p, ref))
                continue
            if ref.startswith(("mailto:", "/", "javascript:")):
                bad.append("%s: %s" % (p, ref))
                continue
            path, frag = resolve(p, ref)
            if path not in files:
                bad.append("%s -> %s (not in the bundle)" % (p, ref))
            elif frag and path in ids and frag not in ids[path]:
                bad.append("%s -> %s (no such anchor)" % (p, ref))
    for p in files:
        if p.endswith(".css"):
            for ref in re.findall(r"url\(([^)]+)\)", open(os.path.join(bundle, p), encoding="utf-8").read()):
                ref = ref.strip("'\"")
                if ref.startswith("data:"):
                    continue
                if resolve(p, ref)[0] not in files:
                    bad.append("%s -> url(%s)" % (p, ref))
    return bad


def artifact_page(hub):
    """The hub without the document skeleton: the Artifact viewer adds its own."""
    head, body = hub.split("</head>", 1)
    cls = re.search(r'<body class="([^"]*)"', body).group(1)
    inner = body[body.index(">", body.index("<body")) + 1:body.rindex("</body>")]
    links = re.findall(r'<link rel="stylesheet"[^>]*>', head)
    styles = re.findall(r"<style>.*?</style>", head, re.S)
    scripts = re.findall(r'<script src="[^"]*"[^>]*></script>', head)
    lang = re.search(r'<html lang="([^"]*)"', head).group(1)
    return "\n".join(
        ["<title>Work and Cancer Prototype</title>"] + links + styles
        + ['<script>document.documentElement.lang=%s;document.body.className=%s;</script>' % (json.dumps(lang), json.dumps(cls))]
        + [inner.strip()] + scripts) + "\n"


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    out = os.path.abspath(sys.argv[1])
    if out == ROOT or out.startswith(ROOT + os.sep):
        raise SystemExit("The preview must not be written inside the repository.")
    bundle = os.path.join(out, "bundle")
    if os.path.isdir(bundle):
        shutil.rmtree(bundle)
    os.makedirs(bundle)
    live = live_paths()
    counts = {"in preview": 0, "live site": 0, "other sites": 0, "mail": 0, "not in preview": 0}
    files = []

    def put(path, data):
        dest = os.path.join(bundle, path)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as f:
            f.write(data if isinstance(data, bytes) else data.encode("utf-8"))
        files.append(path)

    pages = {p: process(p, live, counts) for p in PAGES}
    for p, text in pages.items():
        put(p, text)
    for p in ASSETS:
        text = read(p)
        if p.endswith("work.js"):
            old = 'byHref[$("a", li).getAttribute("href")] = li;'
            if text.count(old) != 1:
                raise SystemExit("work.js: the hub filter line has changed; update make_preview.py")
            text = text.replace(old, 'byHref[$("a", li).getAttribute("href") || $("a", li).getAttribute("data-np")] = li;')
        put(p, text)
        if p.endswith(".css"):
            for ref in sorted(set(re.findall(r"url\(([^)]+)\)", text))):
                ref = ref.strip("'\"")
                if not ref.startswith("data:"):
                    path = resolve(p, ref)[0]
                    if path not in files:
                        put(path, open(os.path.join(ROOT, path), "rb").read())
    for lang in ("en", "zh"):
        p = "assets/workplace/search-%s.json" % lang
        jobs = [e for e in json.loads(read(p)) if e.get("t") == "job"]
        put(p, json.dumps(jobs, ensure_ascii=False, separators=(",", ":")))

    bad = check(bundle, set(files))
    if bad:
        raise SystemExit("Dead references in the preview:\n  " + "\n  ".join(bad))

    with open(os.path.join(out, "page.html"), "w", encoding="utf-8") as f:
        f.write(artifact_page(pages["work.html"]))
    with open(os.path.join(out, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump([{"path": p} for p in sorted(files)], f, indent=1)
    # for a local look: the Artifact form of the hub inside a bare skeleton like the viewer's
    with open(os.path.join(bundle, "index.html"), "w", encoding="utf-8") as f:
        f.write('<!doctype html>\n<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
                '<style>body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style></head><body>\n'
                + artifact_page(pages["work.html"]) + "</body></html>\n")

    size = sum(os.path.getsize(os.path.join(bundle, p)) for p in files)
    print("preview: %d pages, %d files, %.0f KB" % (len(PAGES), len(files), size / 1024))
    print("links: " + ", ".join("%d %s" % (v, k) for k, v in counts.items()))
    print("dead references: 0")


if __name__ == "__main__":
    main()
