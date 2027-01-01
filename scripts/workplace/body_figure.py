"""The body figure of a job page: a static SVG drawn at build time, so it reads with JavaScript off and prints.

The body itself (outline, form lines, organ shapes and where a mark sits) is in body_shape.py: a person standing in
the anatomical position, with true proportions.

figure(marks, lang) -> (svg text, [(anchor, label)] in reading order)

`marks` is a list of dicts, one per place on the body:
    anchor   a key of ANCHORS
    names    the cancer names to print (short, in the page's language)
    level    "job_est"  IARC linked this cancer to the job itself, established
             "job_sus"  the same, suspected (limited evidence)
             "agent"    established for an agent found in this work
    sub      one short line under the name (where the link comes from), or ""
Labels sit in one column to the right of the body and are pushed apart so that
no two overlap; check() raises if they ever do.
"""

import unicodedata

import body_shape as _B

S = _B.S                    # scale of the drawing to the viewBox
CX, TOP = 80, 8             # where the drawing's x=0, y=0 land in the viewBox
W = 352                     # viewBox width; the label column starts at LX
LX, ELBOW = 170, 158
H_BODY = TOP + _B.SOLE * S + 6
DOT = _B.DOT                # radius of a mark: the job itself, an agent in the job
ORGANS, _TRACHEA, ANCHORS = _B.ORGANS, _B.TRACHEA, _B.ANCHORS


def _n(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


def _outline():
    """The whole silhouette as one path: the half in body_shape.py, mirrored, joined at the crotch."""
    d, stops = "M0 1", [(0, 1)]
    for s in _B.HALF:
        d += "C%s" % " ".join(_n(v) for v in s)
        stops.append((s[4], s[5]))
    ex, ey = stops[-1]
    d += "Q0 %s %s %s" % (_n(_B.CROTCH), _n(-ex), _n(ey))
    for k in range(len(_B.HALF) - 1, -1, -1):
        s, p = _B.HALF[k], stops[k]
        d += "C%s %s %s %s %s %s" % (_n(-s[2]), _n(s[3]), _n(-s[0]), _n(s[1]), _n(-p[0]), _n(p[1]))
    return d + "Z"


def _skin():
    """The body without its organs: the ears, the silhouette, then the form lines."""
    out = ['<path class="bf-skin" d="%s"/><path class="bf-skin" transform="scale(-1 1)" d="%s"/><path class="bf-skin" d="%s"/>'
           % (_B.EAR, _B.EAR, _outline())]
    for d, mirror in _B.FORM:
        p = '<path class="bf-form" d="%s"/>' % d
        out.append(p + ('<g transform="scale(-1 1)">%s</g>' % p if mirror else ""))
    return "".join(out)


# anchors that light up an organ shape
SHAPE = {"lung": "lung", "pleura": None, "liver": "liver", "stomach": "stomach", "bile": "bile", "panc": "panc",
         "kidney": "kidney", "colon": "colon", "rectum": "rectum", "bladder": "bladder", "brain": "brain",
         "thyroid": "thyroid", "eso": "eso"}

# ---- cancer site (data id) -> (anchor, short name en, short name zh); None = not drawn on an adult figure ----
SITES = {
    "Acute lymphocytic leukaemia": ("blood", "Leukaemia", "白血病"),
    "Acute myeloid leukaemia": ("blood", "Leukaemia", "白血病"),
    "Adult T-cell leukaemia/lymphoma": ("lymph", "Lymphoma", "淋巴瘤"),
    "Anus": ("anus", "Anal cancer", "肛门癌"),
    "Bile duct": ("bile", "Bile-duct cancer", "胆管癌"),
    "Bone": ("bone", "Bone cancer", "骨癌"),
    "Brain & central nervous system": ("brain", "Brain tumour", "脑肿瘤"),
    "Breast": ("breast", "Breast cancer", "乳腺癌"),
    "Childhood acute lymphoblastic leukaemia": None,
    "Childhood acute myeloid leukaemia": None,
    "Childhood leukaemia (all combined)": None,
    "Chronic lymphocytic leukaemia": ("blood", "Leukaemia", "白血病"),
    "Chronic myeloid leukaemia": ("blood", "Leukaemia", "白血病"),
    "Colon": ("colon", "Colon cancer", "结肠癌"),
    "Endothelium (Kaposi sarcoma)": ("skin", "Kaposi sarcoma", "卡波西肉瘤"),
    "Eye": ("eye", "Eye cancer", "眼癌"),
    "Hodgkin lymphoma": ("lymph", "Lymphoma", "淋巴瘤"),
    "Kidney": ("kidney", "Kidney cancer", "肾癌"),
    "Larynx": ("larynx", "Voice-box cancer", "喉癌"),
    "Leukaemia (all combined)": ("blood", "Leukaemia", "白血病"),
    "Lip": ("mouth", "Lip cancer", "唇癌"),
    "Liver": ("liver", "Liver cancer", "肝癌"),
    "Lung": ("lung", "Lung cancer", "肺癌"),
    "Lymphoma (all combined)": ("lymph", "Lymphoma", "淋巴瘤"),
    "Mesothelium (pleura, peritoneum)": ("pleura", "Mesothelioma", "间皮瘤"),
    "Multiple myeloma": ("blood", "Multiple myeloma", "多发性骨髓瘤"),
    "Myelodysplastic syndrome": ("blood", "Myelodysplastic syndrome", "骨髓增生异常综合征"),
    "NHL - positive for t(14;18)": ("lymph", "Lymphoma", "淋巴瘤"),
    "Nasal cavity & paranasal sinus": ("nose", "Nose and sinus cancer", "鼻腔及鼻窦癌"),
    "Nasopharynx": ("npx", "Nasopharyngeal cancer", "鼻咽癌"),
    "Non-Hodgkin lymphoma (all combined)": ("lymph", "Lymphoma", "淋巴瘤"),
    "Oesophagus": ("eso", "Food-pipe cancer", "食管癌"),
    "Oral cavity": ("mouth", "Mouth cancer", "口腔癌"),
    "Other acute non-lymphocytic leukaemia": ("blood", "Leukaemia", "白血病"),
    "Ovary": ("ovary", "Ovarian cancer", "卵巢癌"),
    "Pancreas": ("panc", "Pancreatic cancer", "胰腺癌"),
    "Penis": ("penis", "Penile cancer", "阴茎癌"),
    "Pharynx (all combined)": ("throat", "Throat cancer", "咽癌"),
    "Prostate": ("prostate", "Prostate cancer", "前列腺癌"),
    "Rectum": ("rectum", "Rectal cancer", "直肠癌"),
    "Salivary gland": ("saliv", "Salivary-gland cancer", "唾液腺癌"),
    "Skin (melanoma)": ("skin", "Melanoma", "黑色素瘤"),
    "Skin (non-melanoma)": ("skin", "Other skin cancer", "其他皮肤癌"),
    "Stomach": ("stomach", "Stomach cancer", "胃癌"),
    "Testis": ("testis", "Testicular cancer", "睾丸癌"),
    "Thyroid": ("thyroid", "Thyroid cancer", "甲状腺癌"),
    "Upper aerodigestive tract (combined)": ("throat", "Mouth and throat cancer", "口腔、咽喉癌"),
    "Urinary bladder": ("bladder", "Bladder cancer", "膀胱癌"),
    "Uterine cervix": ("cervix", "Cervical cancer", "宫颈癌"),
    "Vagina": ("vagina", "Vaginal cancer", "阴道癌"),
    "Vulva": ("vulva", "Vulval cancer", "外阴癌"),
}
F1, F2 = 13.5, 12.0          # font sizes of a label's two lines (viewBox units); the second line is set at 10.6 on wide
                             # screens and at the full 12 on phones (work.css), so its room and fit are reckoned at 12
RANK = {"job_est": 0, "agent": 1, "job_sus": 2}     # an established link outranks a suspected one


def _wide_width(ch):
    """Width in em of one character of a French, Spanish or Russian label, a little above what the serif (bold or regular)
    measures, by letter class: accented letters count as their base letter."""
    o = ord(ch)
    if o >= 0x2E80:
        return 1.0
    if 0x400 <= o < 0x530:
        if ch.lower() == ch:
            return 0.96 if ch in "щшюфжым" else 0.7
        return 1.1 if ch in "ЩШЮЖЫМФ" else 0.84
    if ch in "œæŒÆ":
        return 1.0
    base = unicodedata.normalize("NFD", ch)[0]
    if base == " ":
        return 0.3
    if base in "il.,:;'’|!·()[]/-":
        return 0.4
    if base in "mM":
        return 1.0 if base == "m" else 1.05
    if base in "wW":
        return 0.9 if base == "w" else 1.05
    if base.isupper():
        return 0.84
    if base.isdigit():
        return 0.56
    return 0.5 if base in "fjrst" else 0.67


def text_width(s, size, lang="en"):
    """A safe estimate of a string's width in the page's serif (wide enough, never too narrow). en and zh keep their
    first, coarse model; fr, es and ru use the letter classes of _wide_width (checked against the font in a browser)."""
    if lang not in ("en", "zh"):
        return sum(_wide_width(ch) for ch in s) * size
    w = 0.0
    for ch in s:
        o = ord(ch)
        if o >= 0x2E80:
            w += 1.0
        elif ch in "il.,:;'|!·()[] ":
            w += 0.32
        elif ch in "mwMW":
            w += 0.86
        elif ch.isupper() or ch.isdigit():
            w += 0.66
        else:
            w += 0.52
    return w * size


MIN_SCALE = 0.8             # a long label may be set this much smaller before it is replaced by a shorter one


def fits(s, lang="en", size=F1 * MIN_SCALE, room=None):
    """Does the string fit the label column at this size (by default, the smallest a label may be set in)?"""
    return text_width(s, size, lang) <= (W - 2 - LX if room is None else room)


def label_size(line, lang="en"):
    """Font size of a label's first line: F1, or smaller (down to MIN_SCALE) if the line is too wide for the column."""
    return F1 * min(1.0, (W - 2 - LX) / max(text_width(line, F1, lang), 1))


# one label for an anchor that carries several sites, when their names side by side do not fit
BROAD = {"throat": ("Mouth and throat cancer", "口腔、咽喉癌"), "mouth": ("Mouth and lip cancer", "口腔癌、唇癌")}


def fit_names(anchor, names, lang, broad=None):
    """The names of the sites at one anchor, as they fit on the label line. `broad(anchor)` is the one label of an anchor
    that carries several sites, in the page's language (default: English, or Chinese)."""
    if LX + text_width(" · ".join(names), F1, lang) <= W - 2:
        return names
    if anchor in BROAD:
        b = broad(anchor) if broad else BROAD[anchor][1 if lang == "zh" else 0]
        if fits(b, lang):
            return [b]
    for k in range(len(names) - 1, 0, -1):
        cut = names[:k] + ["+%d" % (len(names) - k)]
        if LX + text_width(" · ".join(cut), F1, lang) <= W - 2:
            return cut
    return names[:1]


def xy(anchor):
    ax, ay = ANCHORS[anchor]
    return CX + ax * S, TOP + ay * S


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def layout(marks):
    """Label boxes [(top, bottom)] for marks sorted by height on the body; grows the height if needed."""
    gap = 5
    hs = [(F1 + 4) + ((F2 + 3) if m.get("sub") else 0) for m in marks]
    tops, prev = [], 4
    for m, h in zip(marks, hs):
        y = max(xy(m["anchor"])[1] - h / 2, prev)
        tops.append(y)
        prev = y + h + gap
    height = max(H_BODY, prev - gap + 4)
    # pull the tail back up if it ran past the body while there is room above
    limit = height - 4
    for i in range(len(marks) - 1, -1, -1):
        if tops[i] + hs[i] > limit:
            tops[i] = limit - hs[i]
        limit = tops[i] - gap
    if tops and tops[0] < 2:                       # more labels than the body is tall: start at the top, grow down
        prev = 4
        for i, h in enumerate(hs):
            tops[i] = prev
            prev += h + gap
        height = prev - gap + 4
    return [(t, t + h) for t, h in zip(tops, hs)], height


def check(boxes, marks, lang="en"):
    for (a, b), (c, _d) in zip(boxes, boxes[1:]):
        if c < b - 0.01:
            raise ValueError("body figure: labels overlap (%s)" % ", ".join(m["anchor"] for m in marks))
    for m in marks:
        for line, size in ((" · ".join(m["names"]), F1 * MIN_SCALE), (m.get("sub") or "", F2)):
            if LX + text_width(line, size, lang) > W - 2:
                raise ValueError("body figure: label too wide: %r" % line)


def figure(marks, lang="en", title=""):
    marks = sorted(marks, key=lambda m: (xy(m["anchor"])[1], -xy(m["anchor"])[0]))
    boxes, height = layout(marks)
    check(boxes, marks, lang)
    lit = {}
    for m in marks:
        k = SHAPE.get(m["anchor"])
        if k and (k not in lit or RANK[m["level"]] < RANK[lit[k]]):
            lit[k] = m["level"]
    out = ['<svg class="bf" viewBox="0 0 %d %s" role="group" aria-label="%s" focusable="false">' % (W, _n(height), esc(title))]
    out.append('<g transform="translate(%d %d) scale(%s)">' % (CX, TOP, S))
    out.append(_skin())
    out.append('<path class="bf-tube" stroke-width="5" d="%s"/>' % _TRACHEA)
    for key, kind, d, mirror in ORGANS:
        cls = "bf-o" + (" bf-on bf-%s" % lit[key] if key in lit else "")
        if kind == "f":
            p = '<path class="%s" d="%s"/>' % (cls, d)
        else:                   # a tube: its wall, then its inside
            w = float(kind[1:])
            p = ('<path class="%s bf-st" style="stroke-width:%s" d="%s"/><path class="bf-si%s" style="stroke-width:%s" d="%s"/>'
                 % (cls, _n(w), d, cls[4:], _n(w - 2), d))
        out.append(p + ('<g transform="scale(-1 1)">%s</g>' % p if mirror else ""))
    out.append("</g>")
    lines, dots, labels = [], [], []
    for m, (top, bot) in zip(marks, boxes):
        mx, my = xy(m["anchor"])
        ly = top + (F1 + 4) / 2
        r = DOT[0] if m["level"] != "agent" else DOT[1]
        lines.append('<path class="bf-lead" d="M%s %sL%s %sH%s"/>' % (_n(mx), _n(my), _n(ELBOW), _n(ly), _n(LX - 5)))
        dots.append('<circle class="bf-dot bf-%s" cx="%s" cy="%s" r="%s"/>' % (m["level"], _n(mx), _n(my), _n(r)))
        line = " · ".join(m["names"])
        small = label_size(line, lang)
        t = '<text class="bf-t1%s" x="%d" y="%s"%s>%s</text>' % (" bf-b" if m["level"] == "job_est" else "", LX, _n(top + F1),
                                                              (' style="font-size:%spx"' % _n(small)) if small < F1 else "", esc(line))
        if m.get("sub"):
            t += '<text class="bf-t2" x="%d" y="%s">%s</text>' % (LX, _n(top + F1 + 3 + F2), esc(m["sub"]))
        labels.append('<a class="bf-l bf-%s" href="#in-this-work" data-site="%s">%s</a>' % (m["level"], m["anchor"], t))
    out += lines + dots + labels
    out.append("</svg>")
    return "".join(out), [(m["anchor"], " · ".join(m["names"])) for m in marks]
