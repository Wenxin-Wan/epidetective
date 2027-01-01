"""Pages of the Work and cancer section (en, zh, fr, es, ru), rendered for build_site.py.

build_site.py calls `render_all(H, wp, wstr, main_d, lang, published)` once per
language and writes what comes back; nothing here touches the disk except reading
the templates. H is a dict of the build's helpers (see build_site.py): url helpers,
tool_link, esc, plain, swatch, group_code, vol_text, fill, LOGO, constants.

Page map (the same slugs in every language; the others under /zh/, /fr/ ...):
    work.html                      hub (templates/work-hub.html)
    work/<job-id>.html             job page
    work/agent/<slug>.html         agent page
    work/cancers.html              cancer site -> agents -> jobs
    work/clinician.html            one A4 card
    work/patients.html             private list for the doctor + pathways
    work/method.html               method, sources, versions, terms, privacy, citation
Everything stays noindex until WORKPLACE_PUBLISHED is True (see build_site.py).

Text in fr, es and ru has three sources (see Site.T, Site.nm, Site.sentence): interface strings in
i18n/workplace/<lang>.json; a translation memory for data text, {English text: translation}, in
research/workplace/translations/<lang>.json; and whole sentences, which are assembled in English
and looked up finished in the same memory. Anything missing stays English and is collected as a unit
(see Site.lose), which build_site.py counts, exports (WORK_TM_EXPORT) or refuses (WORK_TM_STRICT).
"""
import json
import os
import posixpath
import re
import sys

import pages_agent
import pages_ref
import pages_v2

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TPL = os.path.join(HERE, "templates")
WLANGS = ("en", "zh", "fr", "es", "ru")
DLANGS = ("en", "zh")               # the languages the data carries text in
NATIVE = ("fr", "es", "ru")         # rendered from the English data through the translation memory
# functions that only pass a text on: a unit's "where" names the caller above them
PASS_ON = {"T", "nm", "tm", "lose", "where", "en_only", "sentence", "jname", "aname", "cname", "short", "ag_short", "row_name",
           "site_short", "site_label", "site_names", "help_name", "ag_sites", "syn", "organ_name", "prev_note", "<lambda>", "<listcomp>", "<genexpr>", "<dictcomp>"}
# What is out once WORKPLACE_PUBLISHED is True: the hub, the job pages and the method page.
# The agent pages, the cancers page, the clinician card and the patients page are not built until
# they are redone in the second design; add their kinds here then ("agent", "cancers", "clinician", "patients").
LIVE_KINDS = {"hub", "job", "method", "agent", "agents", "cancers", "clinician", "patients"}
# the change log on the method page: (version, date, string key), oldest first
CHANGES = [("1.0", "2026-12-02", "method_change_1"), ("1.1", "2026-12-03", "method_change_2"), ("1.2", "2026-12-03", "method_change_3"),
           ("1.3", "2026-12-03", "method_change_4"), ("1.4", "2026-12-03", "method_change_5"), ("1.5", "2026-12-03", "method_change_6"),
           ("1.6", "2026-12-05", "method_change_7"), ("1.7", "2026-12-16", "method_change_8"),
           ("1.8", "2027-01-01", "method_change_9"), ("1.9", "2027-01-01", "method_change_10")]
UNREAD_SRC = re.compile(r"search result|found by search|seen in search|via search|not reachable", re.I)
STATIC = ("agents", "cancers", "clinician", "patients", "method")
GROUPS = ["1", "2A", "2B"]
TYPES = ("iarc_occupation", "exposure_sources", "task_specific")
HIER = ["eliminate_substitute", "engineering", "administrative", "ppe"]


MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "fr": ["janvier", "f\u00e9vrier", "mars", "avril", "mai", "juin", "juillet", "ao\u00fbt", "septembre", "octobre", "novembre", "d\u00e9cembre"],
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
    "ru": ["\u044f\u043d\u0432\u0430\u0440\u044f", "\u0444\u0435\u0432\u0440\u0430\u043b\u044f", "\u043c\u0430\u0440\u0442\u0430", "\u0430\u043f\u0440\u0435\u043b\u044f", "\u043c\u0430\u044f", "\u0438\u044e\u043d\u044f",
           "\u0438\u044e\u043b\u044f", "\u0430\u0432\u0433\u0443\u0441\u0442\u0430", "\u0441\u0435\u043d\u0442\u044f\u0431\u0440\u044f", "\u043e\u043a\u0442\u044f\u0431\u0440\u044f", "\u043d\u043e\u044f\u0431\u0440\u044f", "\u0434\u0435\u043a\u0430\u0431\u0440\u044f"],
}


def long_date(iso, lang):
    """2026-12-03 -> '3 December 2026', '2026\u5e7412\u67083\u65e5', '3 d\u00e9cembre 2026', '3 de diciembre de 2026', '3 \u0434\u0435\u043a\u0430\u0431\u0440\u044f 2026 \u0433\u043e\u0434\u0430'."""
    y, m, d = (int(x) for x in iso.split("-"))
    if lang == "zh":
        return "%d\u5e74%d\u6708%d\u65e5" % (y, m, d)
    if lang == "es":
        return "%d de %s de %d" % (d, MONTHS["es"][m - 1], y)
    if lang == "ru":
        return "%d %s %d \u0433\u043e\u0434\u0430" % (d, MONTHS["ru"][m - 1], y)
    if lang == "fr":
        return "%s %s %d" % ("1er" if d == 1 else d, MONTHS["fr"][m - 1], y)
    return "%d %s %d" % (d, MONTHS["en"][m - 1], y)


JURS = ("eu", "us", "cn")


class Missing(Exception):
    pass


class Memory(dict):
    """The translation memory of one language ({English text: translation}); it notes which entries the pages used,
    so that the build can say which are left over from an earlier wording."""
    def __init__(self, d=()):
        super().__init__(d)
        self.used = set()

    def get(self, k, default=None):
        if k in self:
            self.used.add(k)
        return super().get(k, default)

    def __getitem__(self, k):
        self.used.add(k)
        return super().__getitem__(k)


class Site:
    def __init__(self, H, wp, wstr, main_d, lang, published, mem=None, units=None):
        self.H, self.wp, self.d, self.lang, self.published = H, wp, main_d[lang], lang, published
        self.wstr, self.main_d = wstr, main_d
        self.native = lang in NATIVE
        # fr, es and ru: the English strings, overridden by the keys their file has
        self.w = dict(wstr["en"], **wstr[lang]) if self.native else wstr[lang]
        self.mem = (mem or {}).get(lang) or {}      # English text -> translation
        self.units = units if units is not None else {}   # shared by the languages: what was asked for and not found
        self.cur = ""                                # path of the page being made, for the units' "where"
        self.esc = H["esc"]
        self.missing = set()
        self.jobs = {j["id"]: j for j in wp["jobs"]}
        self.agents = {a["id"]: a for a in wp["agents"]}
        self.cancer_names = wp["cancer_names"]
        self.src_by_n = {s["n"]: s for s in wp["sources"]}
        self.depth = 0
        self.src_used = []          # source numbers used on the current page, in order
        self.version = wp["meta"]["version"]
        self.built = wp["meta"]["built"]

    # ---------- small helpers ----------
    def T(self, key, **kw):
        if key not in self.w:
            self.missing.add(key)
            return "[" + key + "]"
        s = self.w[key]
        if self.native and key not in self.wstr[self.lang]:
            self.lose(s, "ui", key)
        for k, v in kw.items():
            s = s.replace("{" + k + "}", str(v))
        return s

    def where(self):
        f = sys._getframe(1)
        while f and f.f_code.co_name in PASS_ON:
            f = f.f_back
        return "%s %s" % (self.cur, f.f_code.co_name if f else "")

    def lose(self, en, kind, key=""):
        """Note that fr/es/ru asked for this English text (an interface string by its key) and did not find it."""
        u = self.units.setdefault((kind == "ui", key or en), {"en": en, "kind": kind, "key": key, "where": self.where(), "langs": []})
        if self.lang not in u["langs"]:
            u["langs"].append(self.lang)

    def tm(self, en, kind="data"):
        """An English text in the page's language through the translation memory; the English itself if it is not there."""
        if not self.native or not en:
            return en
        t = self.mem.get(en)
        if t:
            return t
        self.lose(en, kind)
        return en

    def in_english(self, fn, *a, **kw):
        """fn(*a, **kw) with this Site switched to English (strings, data text, names, list joins)."""
        keep = self.lang, self.d, self.w, self.native
        self.lang, self.d, self.w, self.native = "en", self.main_d["en"], self.wstr["en"], False
        try:
            return fn(*a, **kw)
        finally:
            self.lang, self.d, self.w, self.native = keep

    def sentence(self, fn, *a, **kw):
        """A sentence put together from a template and names. en and zh: fn as it is. fr, es and ru need articles,
        gender and case, so the sentence is assembled in English and the finished text looked up in the memory."""
        if not self.native:
            return fn(*a, **kw)
        return self.tm(self.in_english(fn, *a, **kw), "sentence")

    def nm(self, x):
        """A {en, zh} value in the page's language; fr, es and ru take the English text through the memory."""
        if x is None:
            return ""
        if isinstance(x, str):
            return self.tm(x)
        return x.get(self.lang) or self.tm(x.get("en") or "")

    def en_only(self, x, memory=None):
        """Text that exists in English (and zh) only, marked lang=en where it stays English. fr, es and ru translate it
        through the memory if it is data text (a {en, zh} value, or memory=True) and leave it if it is a title or a
        quotation (a string, or memory=False)."""
        if isinstance(x, dict):
            v = x.get(self.lang)
            if v:
                return self.esc(v)
            x = x.get("en") or ""
            memory = True if memory is None else memory
        if memory and self.native and x:
            if self.mem.get(x):
                return self.esc(self.mem[x])
            self.lose(x, "data")
        return ('<span lang="en">%s</span>' % self.esc(x)) if (self.lang != "en" and x) else self.esc(x)

    def scope_name(self, scope):
        """The jurisdiction of a background figure. In Chinese the data codes (EU, US, China, World, France) are written out."""
        if self.lang == "zh":
            key = {"EU": "jur_eu", "US": "jur_us", "China": "jur_cn"}.get(scope)
            if key:
                return self.T(key)
            return {"World": "\u5168\u7403", "France": "\u6cd5\u56fd"}.get(scope) or self.nm(scope)
        return self.nm(scope)

    def num(self, n):
        """A whole number with the thousands separator of the page's language."""
        return format(n, ",").replace(",", {"fr": "\u202f", "es": "\u00a0", "ru": "\u00a0"}.get(self.lang, ","))

    def colon(self):
        return {"fr": " : ", "zh": "\uff1a"}.get(self.lang, ": ")

    def paren(self, x):
        """(x) in the page's language: full-width brackets in Chinese."""
        return ("\uff08%s\uff09" if self.lang == "zh" else "(%s)") % x

    @property
    def rr(self):                       # path from this page to the language root
        return "../" * self.depth

    @property
    def sp(self):                       # path from this page to the site root
        return self.rr + ("" if self.lang == "en" else "../")

    def wurl(self, path):               # a page under work/
        return ["work/", "", "../"][self.depth] + path

    def hub(self):
        return self.rr + "work.html"

    def live(self, kind):
        """Is this kind of page built? Before publication all are; after it, the kinds in LIVE_KINDS."""
        return not self.published or kind in LIVE_KINDS

    def job_url(self, jid):
        return self.wurl(jid + ".html")

    def agent_url(self, a):
        return self.wurl("agent/" + a["slug"] + ".html")

    def other(self, lang, path):
        return self.sp + ("" if lang == "en" else lang + "/") + path

    def cname(self, cid):
        n = self.cancer_names.get(cid) or {"en": cid}
        return self.esc(self.nm(n))

    def aname(self, a):
        return self.esc(self.nm(a["name"]))

    def aka(self, a):
        """The plain-words name of an agent with a technical label (chromium(VI): hexavalent chromium), once per page."""
        k = a.get("aka") or {}
        v = k.get("zh") if self.lang == "zh" else self.tm(k.get("en"))
        return ' <span class="aka">(%s)</span>' % self.esc(v) if v else ""

    def jname(self, j):
        return self.esc(self.nm(j["name"]))

    def src(self, n):
        if n not in self.src_used:
            self.src_used.append(n)
        return n

    def unread(self, n):
        """A source the research could not open (found by search only, or the host was down): not cited on a page."""
        s = self.src_by_n[n]
        return s.get("verified") is False and bool(UNREAD_SRC.search("%s %s" % (s.get("citation") or "", s.get("locator") or "")))

    def cites(self, ns):
        out = []
        ns = [n for n in ns if not self.unread(n)]
        for n in ns:
            self.src(n)
        # numbers are local to the page: assigned in order of first use
        for n in ns:
            out.append('<a class="cite-n" href="#src-%d">%d</a>' % (self.src_used.index(n) + 1, self.src_used.index(n) + 1))
        return '<span class="cites">%s</span>' % "".join(out) if out else ""

    def group_label(self, g):
        H, d = self.H, self.d
        return '%s%s <span class="gc">%s</span>' % (H["swatch"](H["GROUP_KEY"][g].replace("lbl_", "")),
                                                    d[H["GROUP_KEY"][g]], H["group_code"](d, g))

    def group_term(self, g):
        return self.d[self.H["GROUP_KEY"][g] + "_term"]

    def agent_cancers(self, a, ev):
        names = [self.cname(c["id"]) for c in a["cancers"] if c["ev"] == ev]
        return names

    def sep(self):
        return self.H["LIST_SEP"].get(self.lang, ", ")

    def draft_box(self, j=None):
        if self.wp["meta"]["mode"] == "published":
            return ""
        return '<p class="w-draft" role="note"><b>%s</b> %s</p>' % (self.T("draft_label"), self.T("draft_text"))

    def hazard(self, kind="job"):
        return ('<aside class="hazard" role="note" aria-label="%s"><p>%s</p>%s</aside>'
                % (self.T("hazard_label"), self.T("hazard_job"),
                   ("<p>%s</p>" % self.T("hazard_patient")) if kind == "patient" else ""))

    # ---------- link ordering and blocks ----------
    def rank(self, l):
        a = self.agents[l["agent"]]
        est = any(c["ev"] == "est" for c in a["cancers"])
        band = {"most": 0, "some": 1, "few": 2}.get(l["band"], 3)
        return (GROUPS.index(a["group"]) if a["group"] in GROUPS else 9, 0 if est else 1, band, a["name"]["en"])


    def tier_badge(self, tier):
        return ('<abbr class="tier t-%s" title="%s">%s</abbr>' % (tier.lower(), self.esc(self.T("tier_" + tier.lower())), tier))


    # ---------- controls (D4: one file per job) ----------


    def top3_text(self, j):
        c = j["controls"]
        return [self.nm(t) for t in c["top3"]] if c and c["top3"] else []

    # ---------- limits ----------
    def limit_note(self, e):
        bits = [n for n in e.get("notations") or [] if n]
        return (' <span class="sub">(%s)</span>' % self.esc("; ".join(bits))) if bits else ""

    def limit_year(self, e):
        y = e.get("applies_from") or ""
        if not y:
            m = re.search(r"(19|20)\d\d", e.get("legal_title") or "")
            y = m.group(0) if m else ""
        out = self.esc(y[:4]) if y else "&ndash;"
        if e.get("transitional"):
            out += '<br><span class="sub">%s</span>' % self.esc(e["transitional"][:120])
        return out

    def limit_src(self, e):
        # drop Cellar version/identifier notes, then cut at a word boundary
        t = re.sub(r"\s*\((?:version [^()]*?, )?Cellar cellar:[^()]*\)?", "", e.get("legal_title") or "").strip()
        if len(t) > 110:
            t = t[:110].rsplit(" ", 1)[0].rstrip(",;") + "\u2026"
        t = self.esc(t)
        u = e.get("legal_url")
        return ('<a href="%s" rel="noopener">%s</a>' % (self.esc(u), t)) if u else t

    def jur_switch(self, ident="where"):
        radios = []
        for k in JURS + ("other",):
            radios.append('<label><input type="radio" name="jur" value="%s"><span>%s</span></label>' % (k, self.T("jur_" + k)))
        return ('<div class="jur-switch" id="%s" data-default="%s" hidden><fieldset><legend>%s</legend>%s</fieldset>'
                '<p class="sub jur-hint">%s</p></div>' % (ident, "cn" if self.lang == "zh" else "", self.T("jur_legend"),
                                                         "".join(radios), self.T("jur_hint")))

    def jur_other(self):
        return ('<p>%s</p><p><a href="https://www.ilo.org/" rel="noopener">ILO</a></p>' % self.T("jur_other_text"))

    # ---------- recognition ----------
    def rec_entries(self, aid, jur):
        r = self.wp["recognition"].get(jur)
        a = self.agents.get(aid)
        if not r or not a:
            return []
        return [r["listed"][i] for i in a["recognition"].get(jur, [])]

    def rec_text(self, e, jur):
        if jur == "fr":
            return "%s %s" % (self.T("fr_tableau"), self.esc(e.get("tableau") or ""))
        if jur == "cn":
            return self.esc(e.get("item") or "")
        return self.en_only(e.get("item") or "")

    def recognition_html(self, agent_ids):
        r = self.wp["recognition"]
        secs = []
        for key, jurs in (("eu", ("eu", "fr")), ("us", ("us",)), ("cn", ("cn",))):
            rows, none = [], []
            for aid in agent_ids:
                a = self.agents[aid]
                bits = []
                for jur in jurs:
                    for e in self.rec_entries(aid, jur):
                        label = {"eu": self.T("rec_eu_schedule"), "fr": self.T("rec_fr"), "cn": self.T("rec_cn_catalogue"), "us": ""}[jur]
                        bits.append("<li><span class='k'>%s</span> %s</li>" % (label, self.rec_text(e, jur)))
                if bits:
                    rows.append('<tr><th scope="row" data-label="%s"><a href="%s">%s</a></th><td data-label="%s"><ul>%s</ul></td></tr>' % (
                        self.esc(self.T("th_agent")), self.agent_url(a), self.aname(a), self.esc(self.T("th_listed")), "".join(bits)))
                else:
                    none.append('<a href="%s">%s</a>' % (self.agent_url(a), self.aname(a)))
            body = ""
            if rows:
                body += ('<div class="tbl-wrap w-tbl" role="region" tabindex="0" aria-label="%s"><table class="wtable"><thead><tr><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>%s</tbody></table></div>'
                         % (self.esc(self.T("h_recognition")), self.T("th_agent"), self.T("th_listed"), "".join(rows)))
            if key == "us":
                body += "<p>%s</p>" % self.T("rec_us_none")
            if none:
                body += '<p class="sub">%s %s</p>' % (self.T("rec_not_found"), self.sep().join(none))
            body += '<p class="sub">%s</p>' % self.T("rec_note_%s" % key)
            secs.append('<div class="jur-sec" data-jur="%s"><h3>%s</h3>%s</div>' % (key, self.T("jur_" + key), body))
        secs.append('<div class="jur-sec" data-jur="other"><h3>%s</h3>%s</div>' % (self.T("jur_other"), self.jur_other()))
        return "".join(secs)

    # ---------- sources ----------
    def sources_html(self, agent_ids=()):
        lis = []
        for i, n in enumerate(self.src_used):
            s = self.src_by_n[n]
            q = ('<br><span class="quote">&ldquo;%s&rdquo;</span>' % self.esc(s["quote"])) if s.get("quote") else ""
            if s.get("verified"):
                loc = (", <span class=\"loc\">%s</span>" % self.esc(s["locator"])) if s["locator"] else ""
            else:  # never opened (site unreachable): no locator, no quote, say so
                loc, q = '%s<span class="loc">%s</span>' % ("" if self.lang == "zh" else " ", self.paren(self.T("src_not_opened"))), ""
            lis.append('<li id="src-%d"><a href="%s" rel="noopener">%s</a>%s%s</li>' % (
                i + 1, self.esc(s["url"]), self.esc(s["citation"]), loc, q))
        iarc = []
        for aid in agent_ids:
            a = self.agents[aid]
            if a.get("eval_url"):
                iarc.append('<li><a href="%s" rel="noopener">%s</a>%s%s %s</li>' % (
                    self.esc(a["eval_url"]), self.aname(a), self.colon(), self.T("iarc_abbr"), self.esc(self.vol_year(a))))
        out = ""
        if iarc:
            out += '<h3>%s</h3><ul class="iarc-evals">%s</ul>' % (self.T("iarc_evals"), "".join(iarc))
        if lis:
            out += '<h3>%s</h3><ol class="w-sources">%s</ol>' % (self.T("sources_numbered"), "".join(lis))
        return out

    def vol_year(self, a):
        """'Vol. 100C · evaluated 2009', 'Vols 14, 100C; Suppl. 7 · evaluated 2009': the volumes listed, the supplement last, the year labelled."""
        parts = [x.strip() for x in a["vol"].split(",")]
        sup = [re.sub(r"^Sup\s*", "", x) for x in parts if x.startswith("Sup")]
        vols = [x for x in parts if not x.startswith("Sup")]
        year = a["year"]
        sepv = "\u3001" if self.lang == "zh" else ", "
        if not vols:
            return self.T("vol_sup", n=sepv.join(sup), year=year)
        if len(vols) == 1:
            return self.T("vol_1_sup" if sup else "vol_1", n=vols[0], sup=sepv.join(sup), year=year)
        if not sup:
            return self.T("vol_n", vols=sepv.join(vols), year=year)
        return self.T("vol_n_sup", vols=sepv.join(vols), sup=sepv.join(sup), year=year)

    def cite_block(self, title, path):
        url = self.H["abs_url"](self.lang, path)
        if self.lang == "zh":
            return ('<p class="cite-block" id="cite"><span class="k">%s</span>\u4e07\u6c76\u946b. %s. EpiDetective, v%s, %s. <a href="%s">%s</a></p>'
                    % (self.T("cite_label"), self.esc(title), self.version, self.built, self.esc(url), self.esc(url)))
        return ('<p class="cite-block" id="cite"><span class="k">%s</span> %s. %s, v%s, %s. <a href="%s">%s</a></p>'
                % (self.T("cite_label"), self.esc(title), self.T("cite_author"), self.version, self.built, self.esc(url), self.esc(url)))

    def printhead(self, title, path):
        url = self.H["abs_url"](self.lang, path)
        return ('<div class="print-head"><p class="ph-t">%s</p><p>%s &middot; v%s &middot; %s &middot; %s</p><p>%s %s</p></div>'
                % (self.esc(title), "EpiDetective", self.version, self.built, self.esc(url), self.T("personal_line"), self.T("pat_not4")))


# =====================================================================
# pages
# =====================================================================


def classify(self, html):
    """Column classes on table cells (by their label), so print can drop columns."""
    T = self.T
    for key, cls in (("th_how", "c-how"), ("th_common", "c-common"), ("th_period", "c-when"), ("th_sources", "c-src"),
                     ("th_year", "c-year"), ("th_source", "c-source"), ("th_checked", "c-checked")):
        lab = self.esc(T(key))
        html = html.replace('data-label="%s"' % lab, 'data-label="%s" class="%s"' % (lab, cls))
        html = html.replace('<th scope="col">%s</th>' % T(key), '<th scope="col" class="%s">%s</th>' % (cls, T(key)))
    return html


def organ_name(self, organ):
    return self.T("organ_" + re.sub(r"[^a-z]+", "_", organ.lower()).strip("_")) if ("organ_" + re.sub(r"[^a-z]+", "_", organ.lower()).strip("_")) in self.w else self.nm(organ)


def method_page(self):
    self.depth, self.src_used = 1, []
    T, esc = self.T, self.esc
    path = "work/method.html"
    m = self.wp["meta"]
    c = m["counts"]
    sec = lambda h, body, i: '<section class="w-sec" id="%s"><h2>%s</h2>%s</section>' % (i, h, body)
    tiers = "<ul>%s</ul>" % "".join("<li><b>%s</b> %s</li>" % (t.upper(), T("tier_long_" + t)) for t in ("t1", "t2", "t3"))
    stats = "<ul><li>%s</li></ul>" % T("method_counts", jobs=c["jobs"], jl=c["jobs_with_links"], agents=c["agents"], links=c["links"], sources=c["sources"])
    burden = []
    for b in self.wp["burden"]:
        burden.append('<tr><td data-label="%s">%s</td><td data-label="%s">%s</td><td data-label="%s">%s</td><td data-label="%s">%s %s</td></tr>' % (
            esc(T("th_scope")), esc(self.scope_name(b["scope"])), esc(T("th_value")), esc(self.nm(b["value"])), esc(T("th_year")), esc(self.tm(b["year"]) if re.search(r"[A-Za-z]{3}", str(b["year"])) else b["year"]),
            esc(T("th_source_status")), self.cites([b["src"]]) if b.get("src") else "",
            ('<span class="sub">%s</span>' % esc(T("bstat_" + b["status"]))) if b.get("status") and ("bstat_" + b["status"]) in self.w else ""))
    burden_t = ('<div class="tbl-wrap w-tbl" role="region" tabindex="0" aria-label="%s"><table class="wtable compact w-burden"><thead><tr><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>%s</tbody></table></div>' % (
        esc(T("method_h_burden")), T("th_scope"), T("th_value"), T("th_year"), T("th_source_status"), "".join(burden)))
    mailto = self.H["mailto_report"](self.d, self.lang)
    dl = ('<ul><li><a href="%sdata/workplace/workplace.json" download>workplace.json</a>%s%s</li></ul>' % (self.sp, "" if self.lang == "zh" else " ", self.paren(T("method_dl_note"))))
    body = "".join([
        sec(T("method_h_what"), "<p>%s</p><p>%s%s%s</p>" % (T("personal_line"), T("method_what"), "" if self.lang == "zh" else " ", T("agent_def")), "what"),
        sec(T("method_h_links"), "<p>%s</p>%s<p>%s</p>" % (T("method_links"), tiers, T("method_tier4")), "links"),
        sec(T("method_h_coding"), "<p>%s</p>" % T("method_coding"), "coding"),
        sec(T("method_h_period"), "<p>%s</p>" % T("method_period"), "period"),
        sec(T("method_h_limits"), "<p>%s</p>" % T("method_limits"), "limits"),
        sec(T("method_h_burden"), "<p>%s</p>%s" % (T("method_burden"), burden_t), "burden"),
        sec(T("method_h_versions"), "<p>%s</p>%s<h3>%s</h3><ul>%s</ul>" % (
            T("method_versions", v=self.version, d=long_date(self.built, self.lang)), stats, T("method_h_changes"),
            "".join("<li>%s</li>" % T("method_chg_fmt", v=v, d=long_date(d, self.lang), t=T(k)) for v, d, k in reversed(CHANGES))), "versions"),
        sec(T("method_h_reviewers"), "<p>%s</p>" % T("method_reviewers"), "reviewers"),
        sec(T("method_h_terms"), "<p>%s</p>" % T("method_terms"), "terms"),
        sec(T("method_h_privacy"), "<p>%s</p>" % T("method_privacy"), "privacy"),
        sec(T("method_h_corrections"), '<p>%s <a href="%s">%s</a></p>' % (T("method_corrections"), mailto, "epidetective@gmail.com"), "corrections"),
        sec(T("method_h_cite"), self.cite_block(T("method_title"), path) + "<p>%s</p>" % T("method_cite_note"), "how-to-cite"),
        sec(T("method_h_data"), dl, "data"),
        sec(T("h_sources"), self.sources_html(), "sources")])
    hero = ('<section class="tool-hero plain w-hero"><div class="wrap"><div class="crumb"><a href="%s">EpiDetective</a> &middot; <a href="%s">%s</a></div><h1>%s</h1><p class="lede">%s</p>%s</div></section>' % (
        self.rr + "index.html", self.hub(), T("nav_work"), T("method_title"), T("method_lede"), self.draft_box()))
    return {"path": path, "title": T("method_title") + self.H["TITLE_SEP"].get(self.lang, " · ") + "EpiDetective", "desc": T("method_lede"),
            "hero": hero, "body": body, "ld": None, "class": "w-method"}


Site.method_page, Site.organ_name = method_page, organ_name


# Search words a visitor types that the names and synonyms do not hold: feminine job names (fr, es), an inflected
# form (ru) and everyday short names (zh). Search only; never shown.
EXTRA_KW = {
    "fr": {"job:night-shift-nurse": ["infirmière", "infirmière de nuit", "travailleuse de nuit"],
           "job:oncology-pharmacy-staff": ["infirmière en oncologie"], "job:hairdresser": ["coiffeuse"],
           "job:beautician": ["esthéticienne", "prothésiste ongulaire"], "job:cook-chef": ["cuisinière", "cheffe"],
           "job:farmer-pesticide": ["agricultrice"], "job:lab-technician": ["technicienne de laboratoire"],
           "job:radiology-staff": ["manipulatrice en radiologie"], "job:healthcare-bloodborne": ["soignante", "aide-soignante"],
           "job:dry-cleaner": ["employée de pressing", "blanchisseuse"], "job:driver": ["conductrice", "chauffeuse"],
           "job:chemical-plant-operator": ["opératrice"], "job:outdoor-worker": ["travailleuse en extérieur"],
           "job:cleaner": ["agente de nettoyage", "femme de ménage"], "job:electrician": ["électricienne"],
           "job:welder": ["soudeuse"], "job:car-mechanic": ["mécanicienne"], "job:textile-worker": ["couturière", "ouvrière du textile"]},
    "es": {"job:night-shift-nurse": ["enfermera", "enfermera de noche", "trabajadora nocturna"],
           "job:oncology-pharmacy-staff": ["enfermera de oncología"], "job:hairdresser": ["peluquera"],
           "job:cook-chef": ["cocinera"], "job:farmer-pesticide": ["agricultora"], "job:lab-technician": ["técnica de laboratorio"],
           "job:radiology-staff": ["técnica de radiología"], "job:healthcare-bloodborne": ["trabajadora sanitaria", "auxiliar de enfermería"],
           "job:dry-cleaner": ["tintorera", "lavandera"], "job:driver": ["conductora"], "job:chemical-plant-operator": ["operadora"],
           "job:outdoor-worker": ["trabajadora al aire libre"], "job:cleaner": ["limpiadora"], "job:painter": ["pintora"],
           "job:welder": ["soldadora"], "job:car-mechanic": ["mecánica"], "job:textile-worker": ["costurera"]},
    "ru": {"job:night-shift-nurse": ["ночная смена", "ночные смены", "медсестры", "медбрат"]},
    "zh": {"agent:hepatitis-b-virus": ["乙肝"], "agent:hepatitis-c-virus": ["丙肝"], "job:healthcare-bloodborne": ["乙肝", "丙肝"]},
}


# Search by cancer (hub): everyday names, spellings and abbreviations of each cancer, five languages. Search only.
CANCER_TERMS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cancer_terms.json"), encoding="utf-8"))


def job_rows(self, j):
    """The rows of one job as its page lists them (one per agent, the worker's then the children's), for the hub's
    search by cancer: {"row": what the index stores, "cancers": {cancer id: "e" | "s"}}.
    row = [name as the job page names the row, mark classes (IARC group, "past" where the exposure is mostly in the
    past), tasks, products, how (only where the link names neither a task nor a product)]."""
    narrow = pages_v2.narrow(j)
    tmap = {t["id"]: t for t in j["tasks"]}
    out = []
    for kids in (False, True):
        for m in self.merged(j, kids):
            a = self.agents[m["agent"]]
            tasks = [self.nm(tmap[t]) for t in m["tasks"] if t in tmap]
            prods = []
            for p in m["products"]:
                if self.nm(p) not in prods:
                    prods.append(self.nm(p))
            name = self.T("v2_job_whole") if pages_v2.is_job_row(m) and not narrow else self.short(a)
            if kids:
                name = self.T("cx_kids", name=name)
            mark = pages_v2.GKEY.get(a["group"], "g3") + (" past" if m["period"] == "mainly_past" else "")
            cancers = dict([(c, "s") for c in m["cancers"]["sus"]] + [(c, "e") for c in m["cancers"]["est"]])
            out.append({"row": [name, mark, tasks, prods, "" if tasks or prods else self.nm(m["how"])], "cancers": cancers, "kids": kids})
    return out


def cancer_words(self, cid):
    """A cancer's search words: its names, then the words of cancer_terms.json, in English, Chinese and the page's language."""
    t = CANCER_TERMS["cancers"].get(cid, {})
    langs = list(DLANGS) + ([self.lang] if self.lang not in DLANGS else [])
    kw = [self.wp["cancer_names"][cid]["en"], self.wp["cancer_names"][cid]["zh"], self.cname(cid), cid]
    for lang in langs:
        for g in t.get("groups", []):
            kw += CANCER_TERMS["groups"][g].get(lang, [])
        kw += t.get(lang, [])
    return sorted({k.strip() for k in kw if k and k.strip()})


def cancer_entries(self, job_cancers):
    """One search entry per cancer that a job on the site is linked to: its name, its search words, the page of the
    reference table, and its jobs, each with the rows behind the link and the evidence for this cancer
    ("e" established: sufficient evidence in people; "s" suspected: limited evidence)."""
    out = []
    for c in self.wp["cancers"]:
        jobs, in_table = [], False
        for url, rows in job_cancers.items():
            hit = [[i, r["cancers"][c["id"]]] for i, r in enumerate(rows) if c["id"] in r["cancers"]]
            if hit:
                jobs.append([url, hit])
                in_table = in_table or any(not rows[i]["kids"] for i, _ev in hit)
        if not jobs:
            continue
        # the reference table (pages_ref.cancers_page) lists the workers' own rows; a cancer met only through a link
        # that concerns the worker's children has no row there, so its answer carries no link to the table
        out.append({"t": "cancer", "n": self.cname(c["id"]),
                    "u": ("work/cancers.html#c-%s" % pages_ref.slug(c["id"])) if in_table and self.live("cancers") else "",
                    "k": cancer_words(self, c["id"]), "j": jobs})
    return out


def search_index(self):
    """assets/workplace/search-<lang>.json: names, synonyms, tasks, products and agents, in English and Chinese
    and, on fr, es and ru pages, in the page's language. Each job also carries its rows ("l") and each cancer its
    jobs ("j"), so that the hub can answer a cancer with the jobs, agents and tasks linked to it."""
    wp = self.wp
    self.depth, self.cur = 0, "assets/workplace/search-%s.json" % self.lang
    sec_name = {j: self.nm(s["name"]) for s in wp["sectors"] for j in s["jobs"]}
    out, job_cancers = [], {}
    for j in wp["jobs"]:
        kw = []
        for lang in DLANGS:
            kw.append(j["name"].get(lang) or "")
            kw += j["synonyms"].get(lang, [])
            kw += [self.nm(t) if lang == self.lang else (t.get(lang) or "") for t in j["tasks"]]
            kw += j["product_terms"].get(lang, [])
        kw += j["esco"]
        for l in j["links"]:
            a = self.agents[l["agent"]]
            kw += [a["name"]["en"], a["name"]["zh"]] + [p.get(lang) or "" for p in l["products"] for lang in DLANGS]
            if self.native:
                kw += [self.nm(a["name"])] + [self.nm(p) for p in l["products"]]
        if self.native:
            kw += self.syn(j, keep=True) + [self.nm(t) for t in j["tasks"]]
        kw += EXTRA_KW.get(self.lang, {}).get("job:" + j["id"], [])
        kw = sorted({k.strip() for k in kw if k and k.strip()})
        e = {"t": "job", "n": self.nm(j["name"]), "u": self.job_url(j["id"]).replace("work/", "work/", 1), "s": sec_name.get(j["id"], ""), "k": kw,
             "c": len([l for l in j["links"] if l.get("concerns") != "children"])}
        rows = job_rows(self, j)
        if rows:
            e["l"] = [r["row"] for r in rows]
            job_cancers[e["u"]] = rows
        out.append(e)
    out += cancer_entries(self, job_cancers)
    for a in wp["agents"]:
        out.append({"t": "agent", "n": self.nm(a["name"]), "u": "work/agent/%s.html" % a["slug"], "s": self.d[self.H["GROUP_KEY"][a["group"]]],
                    "k": sorted({a["name"]["en"], a["name"]["zh"]} | ({self.nm(a["name"])} if self.native else set())
                                | set(EXTRA_KW.get(self.lang, {}).get("agent:" + a["slug"], [])))})
    return json.dumps(out, ensure_ascii=False, separators=(",", ":"))


Site.search_index = search_index


def render_all(H, wp, wstr, main_d, lang, published, mem=None, units=None):
    """The Site and its pages [(path under the language root, html)].
    Once published, only the kinds in LIVE_KINDS are built; before that, every page is (all noindex)."""
    site = Site(H, wp, wstr, main_d, lang, published, mem, units)

    def page(path, make, *args):
        site.cur = path
        return make(*args)

    # the hub and the job pages are the second design (pages_v2.py)
    pages = [page("work.html", site.hub_page_v2)]
    pages += [page("work/%s.html" % j["id"], site.job_page_v2, j) for j in wp["jobs"] if j["links"]]
    if site.live("agent"):
        pages += [page("work/agent/%s.html" % a["slug"], site.agent_page_v2, a) for a in wp["agents"]] + [page("work/agents.html", site.agents_page_v2)]
    for kind, make in (("cancers", site.cancers_page2), ("clinician", site.clinician_page2), ("patients", site.patients_page2), ("method", site.method_page)):
        if site.live(kind):
            pages.append(page("work/%s.html" % kind, make))
    if os.environ.get("WORK_V2_REPORT"):      # each job's answer and figure labels, to be read by a person
        pages_v2.check_all(site, wp, os.environ["WORK_V2_REPORT"])
        if site.live("agent"):
            pages_agent.check_all(site, wp, os.environ["WORK_V2_REPORT"])
    return site, pages


A_EL = re.compile(r'<a\b([^>]*?)\shref="([^"#]*)(#[^"]*)?"([^>]*)>(.*?)</a>', re.S)


def unlink_missing(path, text, built):
    """Take the link off anything that points to a page of this section which is not built
    (the kinds outside LIVE_KINDS), so a published page never leads nowhere."""
    here = posixpath.dirname(path)

    def one(m):
        ref = m.group(2)
        if not ref or ":" in ref or ref.startswith("/"):
            return m.group(0)
        target = posixpath.normpath(posixpath.join(here, ref))
        if not re.match(r"^work(/|\.html$)", target) or target in built:
            return m.group(0)
        return "<span%s%s>%s</span>" % (m.group(1), m.group(4), m.group(5))

    return A_EL.sub(one, text)


TAGS = re.compile(r"(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)", re.S | re.I)
UNIT_G = re.compile(r"(?<![^\W\d_])(?<!/)(m|u|\u00b5|\u03bc)g/m3(?!\w)")
UNIT_RU = re.compile(r"(?<![^\W\d_])(?<!/)(\u043c\u043a|\u043c)\u0433/\u043c3(?!\w)")


HAN_THEN_LAT = re.compile(r"([\u4e00-\u9fff])(?=[A-Za-z0-9(])")
HAN_PAREN = re.compile(r" ?\(([^()]*[\u4e00-\u9fff][^()]*)\)")
LAT_THEN_HAN = re.compile(r"([A-Za-z0-9%)])(?=[\u4e00-\u9fff])")


def zh_tidy(html):
    """Chinese pages, text only: a space between Chinese and Latin letters or numbers, and none after a full-width colon."""
    parts = TAGS.split(html)
    prev = ""
    for i in range(0, len(parts), 2):
        t = parts[i]
        if t:
            if prev.endswith("\uff1a") and t.startswith(" "):
                t = t[1:]
            t = HAN_PAREN.sub("\uff08\\1\uff09", t)
            t = LAT_THEN_HAN.sub(r"\1 ", HAN_THEN_LAT.sub(r"\1 ", t)).replace("\uff1a ", "\uff1a")
            if t.endswith("\uff1a "):
                t = t[:-1]
            parts[i] = t
            prev = t
    return "".join(parts)


def units_sup(html):
    """mg/m3 -> mg/m\u00b3 and ug/m3 -> \u00b5g/m\u00b3 wherever they are written out in the text of a page
    (not in tags, attributes or scripts): '39.3 mg/m3', '(4.0) mg/m3', 'units ug/m3', '\u043c\u0433/\u043c3'."""
    parts = TAGS.split(html)
    for i in range(0, len(parts), 2):
        t = parts[i]
        if "/m3" in t or "/\u043c3" in t:
            t = UNIT_G.sub(lambda m: ("m" if m.group(1) == "m" else "\u00b5") + "g/m\u00b3", t)
            parts[i] = UNIT_RU.sub(lambda m: m.group(1) + "\u0433/\u043c\u00b3", t)
    return "".join(parts)


def curly(html):
    """English pages: straight apostrophes and quotation marks in the text (not in tags, attributes or scripts)
    become curly ones: each agent's page -> each agent\u2019s page, "forever chemical" -> \u201cforever chemical\u201d."""
    parts = TAGS.split(html)
    for i in range(0, len(parts), 2):
        t = parts[i]
        if not t or not re.search(r"['\"]|&quot;|&#0*39;|&#x27;", t):
            continue
        t = t.replace("&quot;", '"').replace("&#39;", "'").replace("&#x27;", "'")
        t = re.sub(r"(?<=\w)'(?=\w)", "\u2019", t)
        t = re.sub(r'"([^"\n]+)"', "\u201c\\1\u201d", t)
        t = re.sub(r"(?<![\w\u2019])'(?=\S)([^'\n]{1,200}?)'(?!\w)", "\u2018\\1\u2019", t)
        t = re.sub(r"(?<![\w\u2019)\]])'(?=\w)", "\u2018", t)    # an opening quote whose closing one is in the next piece of text
        t = t.replace("'", "\u2019")                                # the rest close a quotation or are apostrophes: workers’, 1990s’
        parts[i] = t
    return "".join(parts)


def build_pages(H, wp, wstr, main_d, lang, published, shared, templates, mem=None, units=None):
    """Every workplace page of one language, composed in the shell:
    [(relative path under the language's root, html text)] and the search index text.
    mem is {lang: {English text: translation}}; units collects what fr, es and ru asked for and did not find."""
    site, pages = render_all(H, wp, wstr, main_d, lang, published, mem, units)
    d = main_d[lang]
    out = []
    fill = H["fill"]
    for page in pages:
        # the page's depth is where it lives, whatever state the last render left behind
        path = page["path"]
        site.depth, site.cur = path.count("/"), path
        ctx = dict(d)
        ctx.update(shared)
        for k, v in site.w.items():
            ctx["w_" + k] = v
        rr, sp = site.rr, site.sp
        ctx.update({
            "LANG": lang, "DIR": d.get("lang_dir", "ltr"), "PREFIX": sp,
            "URL_HOME": rr + "index.html", "URL_GAMES": rr + "games.html", "URL_BLOG": rr + "blog.html",
            "URL_BETA": rr + "beta.html",
            "URL_ABOUT": rr + "about.html", "URL_HWC": rr + "how-we-check.html", "URL_READING": rr + "reading.html",
            "URL_WORK": rr + "work.html", "URL_METHOD": site.wurl("method.html"),
            "URL_PREVENTION": sp + H["PREVENTION_PATH"] + ("" if lang == "en" else "?lang=" + lang),
            "URL_TOOL": H["tool_link"]("cancer", None, None, lang), "URL_TOOL2": H["tool_link"]("chronic", None, None, lang),
            "CANONICAL": H["abs_url"](lang, path),
            "WP_TITLE": site.esc(page["title"]), "WP_DESC": site.esc(page["desc"]),
            "WP_ROBOTS": "" if (published or page["class"] == "w-hub") else '<meta name="robots" content="noindex">',
            "WP_CLASS": page["class"] + ((" " + page["body_class"]) if page.get("body_class") else ""), "WP_ROOT": rr,
            "WP_DRAFT": site.draft_box(),
        })
        og = H["OG_IMAGES"]["work.html"]
        ctx["OG_IMAGE"] = H["OG_BASE"] + og["file"]
        ctx["OG_IMAGE_ALT"] = site.esc(og["alt"][lang])
        ctx["OG_IMAGE_W"], ctx["OG_IMAGE_H"], ctx["OG_IMAGE_TYPE"] = H["OG_W"], H["OG_H"], H["OG_TYPE"]
        ctx["OG_LOCALE"] = H["OG_LOCALE"][lang]
        alts = ['<link rel="alternate" hreflang="%s" href="%s">' % (o, H["abs_url"](o, path)) for o in WLANGS]
        alts.append('<link rel="alternate" hreflang="x-default" href="%s">' % H["abs_url"]("en", path))
        ctx["HREFLANG"] = "\n".join(alts)
        sw = []
        for o in WLANGS:
            label = main_d[o]["lang_name"]
            sw.append('<span class="lang-cur" aria-current="true">%s</span>' % label if o == lang else
                      '<a href="%s" hreflang="%s">%s</a>' % (site.other(o, path), o, label))
        ctx["LANGSWITCH"] = "".join(sw)
        ctx["WP_OTHERLANGS"] = " &middot; ".join(
            '<a href="%s" hreflang="%s" lang="%s">%s</a>' % (site.other(o, path), o, o, main_d[o]["lang_name"]) for o in WLANGS if o != lang)
        # fr, es and ru: a plain notice at the top of the page that it was machine-translated, with the English page as the reference
        ctx["WP_MT"] = ('<div class="wrap"><p class="w-mt" role="note">%s</p></div>' % site.T("mt_notice", href=site.other("en", path))) if site.native else ""
        ctx["WP_JSONLD"] = ('<script type="application/ld+json">\n%s\n</script>' % json.dumps(page["ld"], ensure_ascii=False, indent=2).replace("</", "<\\/")) if page.get("ld") else ""
        if page["class"] == "w-hub":
            ctx.update(page["extra"])
            tpl_text = templates["work-hub.html"]
            main = fill(tpl_text, ctx, "%s/work.html" % lang)
        else:
            ctx["WP_HERO"], ctx["WP_BODY"] = page["hero"], page["body"]
            tpl = {"w-job": "work-job.html", "w-job2": "work-job.html", "w-agent": "work-agent.html", "w-cancers": "work-cancers.html", "w-cancers2": "work-cancers.html", "w-clin2": "work-clinician.html", "w-pat2": "work-patients.html",
                   "w-clin": "work-clinician.html", "w-agents": "work-agents.html", "w-patients": "work-patients.html", "w-method": "work-method.html"}[page["class"]]
            tpl_text = templates[tpl]
            main = fill(tpl_text, ctx, "%s/%s" % (lang, path))
        main = units_sup(main)
        if lang == "zh":
            main = zh_tidy(main)
        if lang == "en":
            main = curly(main)
        ctx["WP_MAIN"] = main
        if site.native:                    # the interface strings the page's templates take, whether a file has them or not
            for key in set(re.findall(r"\{\{w_(\w+)\}\}", templates["work-shell.html"] + tpl_text)):
                site.T(key)
        shell = fill(templates["work-shell.html"], ctx, "%s/%s (shell)" % (lang, path))
        out.append((path, zh_tidy(shell) if lang == "zh" else shell))
    if site.missing:
        raise SystemExit("workplace strings missing in %s: %s" % (lang, sorted(site.missing)))
    built = {p for p, _ in out}
    out = [(p, unlink_missing(p, text, built)) for p, text in out]
    search = site.search_index()
    if not site.live("agent"):                # agent pages are not out: the search finds jobs only
        search = json.dumps([e for e in json.loads(search) if e.get("t") != "agent"], ensure_ascii=False, separators=(",", ":"))
    return out, search


# =====================================================================
# round 2: compact pages (cards, details, one entry per agent)
# =====================================================================
def det(self, ident, title, body, open_=True, count=None):
    """A collapsible section. Open in the HTML (so it reads without JavaScript and prints);
    work.js closes it on narrow screens. Sources stay closed."""
    return ('<section class="w-sec" id="%s"><details class="w-det"%s><summary><h2>%s%s</h2></summary><div class="w-det-body">%s</div></details></section>'
            % (ident, " open" if open_ else "", title, ('%s<span class="n">%s</span>' % ("" if self.lang == "zh" else " ", self.paren(count))) if count is not None else "", body))


def merged(self, j, children=False):
    """One entry per agent: its links merged, the strongest type first. The entries run from the strongest IARC group
    down, what is met today before what is mostly past; within that they keep the order of the research file, which
    puts the agents that matter most in the job first (an alphabetical order put cadmium before silica in a foundry)."""
    order = {t: i for i, t in enumerate(TYPES)}
    by = {}
    for l in j["links"]:
        if (l.get("concerns") == "children") != children:
            continue
        by.setdefault(l["agent"], []).append(l)
    out = []
    for aid, ls in by.items():
        ls = sorted(ls, key=lambda l: order.get(l["type"], 9))
        top = ls[0]
        m = dict(top)
        m["types"] = [l["type"] for l in ls]
        m["tasks"] = sorted({t for l in ls for t in l["tasks"]}, key=lambda t: [x["id"] for x in j["tasks"]].index(t) if t in [x["id"] for x in j["tasks"]] else 99)
        m["src"] = sorted({n for l in ls for n in l["src"]})
        m["prev"] = [p for l in ls for p in l["prev"]]
        m["products"] = [p for l in ls for p in l["products"]]
        m["links"] = ls
        out.append(m)
    grp = lambda m: GROUPS.index(self.agents[m["agent"]]["group"]) if self.agents[m["agent"]]["group"] in GROUPS else 9
    return sorted(out, key=lambda m: (grp(m), m["period"] == "mainly_past"))


def band_sector(self, pv):
    """'in construction': where a share of workers exposed was measured (a name in a phrase, so it goes through Site.sentence)."""
    return self.T("band_sector", name=self.esc(re.sub(r"\s*\(sector\)\s*$", "", pv.get("setting") or "") or self.T("band_sector_unnamed")))


def band_chip(self, m):
    out = []
    for pv in m["prev"]:
        if pv["band"] == "not_quantified":
            continue
        where = self.T("band_job") if pv["level"] == "job" else self.sentence(self.band_sector, pv)
        out.append('<span class="chip b-%s">%s <span class="band-where">%s</span></span>' % (pv["band"], self.T("band_" + pv["band"]), where))
    return "".join(out)


Site.det, Site.merged = det, merged
Site.band_chip, Site.band_sector = band_chip, band_sector
pages_v2.attach(Site)
pages_agent.attach(Site)
pages_ref.attach(Site)
