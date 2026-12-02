"""Pages of the Work and cancer section (en and zh), rendered for build_site.py.

build_site.py calls `render_all(H, wp, wstr, main_d, lang, published)` once per
language and writes what comes back; nothing here touches the disk except reading
the templates. H is a dict of the build's helpers (see build_site.py): url helpers,
tool_link, esc, plain, swatch, group_code, vol_text, fill, LOGO, constants.

Page map (the same slugs in both languages; zh under /zh/):
    work.html                      hub (templates/work-hub.html)
    work/<job-id>.html             job page
    work/agent/<slug>.html         agent page
    work/cancers.html              cancer site -> agents -> jobs
    work/clinician.html            one A4 card
    work/patients.html             private list for the doctor + pathways
    work/method.html               method, sources, versions, terms, privacy, citation
Everything stays noindex until WORKPLACE_PUBLISHED is True (see build_site.py).
"""
import json
import os
import re

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TPL = os.path.join(HERE, "templates")
WLANGS = ("en", "zh")
STATIC = ("cancers", "clinician", "patients", "method")
GROUPS = ["1", "2A", "2B"]
TYPES = ("iarc_occupation", "exposure_sources", "task_specific")
HIER = ["eliminate_substitute", "engineering", "administrative", "ppe"]
JURS = ("eu", "us", "cn")


class Missing(Exception):
    pass


class Site:
    def __init__(self, H, wp, wstr, main_d, lang, published):
        self.H, self.wp, self.w, self.d, self.lang, self.published = H, wp, wstr[lang], main_d[lang], lang, published
        self.wstr, self.main_d = wstr, main_d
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
        for k, v in kw.items():
            s = s.replace("{" + k + "}", str(v))
        return s

    def nm(self, x):
        """A {en, zh} value in the page's language, falling back to English."""
        if x is None:
            return ""
        if isinstance(x, str):
            return x
        return x.get(self.lang) or x.get("en") or ""

    def en_only(self, x):
        """A string that exists only in English on a zh page: marked lang=en."""
        if isinstance(x, dict):
            v = x.get(self.lang)
            if v:
                return self.esc(v)
            x = x.get("en") or ""
        return ('<span lang="en">%s</span>' % self.esc(x)) if (self.lang != "en" and x) else self.esc(x)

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

    def jname(self, j):
        return self.esc(self.nm(j["name"]))

    def src(self, n):
        if n not in self.src_used:
            self.src_used.append(n)
        return n

    def cites(self, ns):
        out = []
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

    def job_links(self, j, typ=None, children=False):
        ls = [l for l in j["links"] if (l.get("concerns") == "children") == children
              and (typ is None or l["type"] == typ)]
        return sorted(ls, key=self.rank)

    def tier_badge(self, tier):
        return ('<abbr class="tier t-%s" title="%s">%s</abbr>' % (tier.lower(), self.esc(self.T("tier_" + tier.lower())), tier))

    def period_badge(self, p):
        key = {"current": "period_current", "mainly_past": "period_past", "past_and_current": "period_both"}.get(p)
        return '<span class="badge p-%s">%s</span>' % (p, self.T(key)) if key else ""

    # ---------- controls (D4: one file per job) ----------
    def protect_html(self, j):
        c = j["controls"]
        if not c or not c["top3"]:
            body = '<p class="w-placeholder">%s</p>' % self.T("protect_placeholder")
        else:
            body = '<ol class="measures">%s</ol>' % "".join(
                '<li><span class="k">%s</span> %s %s</li>' % (self.T("lvl_" + (t["level"] or "ppe")),
                                                              self.esc(self.nm(t)), self.cites([t["src"]]) if t.get("src") else "")
                for t in c["top3"])
            body += '<p class="sub">%s</p>' % self.T("protect_employer_first")
            full = []
            for lvl in HIER:
                ms = []
                for it in c["items"]:
                    f = it["for"]
                    who = f.get("agent") or f.get("task") or ""
                    for m in (it["hierarchy"] or {}).get(lvl, []):
                        ms.append('<li>%s <span class="sub">(%s)</span></li>' % (self.esc(self.nm(m)), self.esc(self.agent_label(who))))
                if ms:
                    full.append("<h4>%s</h4><ul>%s</ul>" % (self.T("lvl_" + lvl), "".join(ms)))
            if c["subst"]:
                full.append("<h4>%s</h4><ul>%s</ul>" % (self.T("lvl_examples"), "".join(
                    "<li>%s %s</li>" % (self.esc(self.nm(x)), self.cites([x["src"]]) if x.get("src") else "") for x in c["subst"])))
            if full:
                body += '<details class="w-more"><summary>%s</summary>%s</details>' % (self.T("protect_full"), "".join(full))
            if c["link_outs"]:
                body += '<ul class="linkouts">%s</ul>' % "".join(
                    '<li><a href="%s" rel="noopener">%s: %s</a></li>' % (self.esc(lo["url"]), self.esc(lo.get("org", "")), self.esc(lo.get("title", "")))
                    for lo in c["link_outs"][:8])
        return ('<section class="w-sec" id="protect"><h2>%s</h2>%s<p class="sub">%s</p></section>'
                % (self.T("h_protect"), body, self.T("mask_note")))

    def agent_label(self, ident):
        a = self.agents.get(ident)
        return self.nm(a["name"]) if a else ident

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
        t = self.esc((e.get("legal_title") or "")[:90])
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
            lis.append('<li id="src-%d"><a href="%s" rel="noopener">%s</a>%s%s</li>' % (
                i + 1, self.esc(s["url"]), self.esc(s["citation"]),
                (", <span class=\"loc\">%s</span>" % self.esc(s["locator"])) if s["locator"] else "", q))
        iarc = []
        for aid in agent_ids:
            a = self.agents[aid]
            if a.get("eval_url"):
                iarc.append('<li><a href="%s" rel="noopener">%s</a>: IARC %s</li>' % (
                    self.esc(a["eval_url"]), self.aname(a), self.esc(self.vol_year(a))))
        out = ""
        if iarc:
            out += '<h3>%s</h3><ul class="iarc-evals">%s</ul>' % (self.T("iarc_evals"), "".join(iarc))
        if lis:
            out += '<h3>%s</h3><ol class="w-sources">%s</ol>' % (self.T("sources_numbered"), "".join(lis))
        return out

    def vol_year(self, a):
        return self.H["vol_text"](self.d, a["vol"], a["year"]) if re.match(r"^[\dA-Za-z]+$", a["vol"]) else \
            "%s %s, %s" % (self.d["work_vol"].split(" ")[0], a["vol"], a["year"])

    def cite_block(self, title, path):
        url = self.H["abs_url"](self.lang, path)
        return ('<p class="cite-block" id="cite"><span class="k">%s</span> %s. %s, v%s, %s. <a href="%s">%s</a></p>'
                % (self.T("cite_label"), self.esc(title), self.T("cite_author"), self.version, self.built, self.esc(url), self.esc(url)))

    def printhead(self, title, path):
        url = self.H["abs_url"](self.lang, path)
        return ('<div class="print-head"><p class="ph-t">%s</p><p>%s &middot; v%s &middot; %s &middot; %s</p><p>%s</p></div>'
                % (self.esc(title), "EpiDetective", self.version, self.built, self.esc(url), self.T("personal_line")))


# =====================================================================
# pages
# =====================================================================
def _links(self, j, typ):
    return sorted([l for l in j["links"] if l["type"] == typ], key=self.rank)


def classify(self, html):
    """Column classes on table cells (by their label), so print can drop columns."""
    T = self.T
    for key, cls in (("th_how", "c-how"), ("th_common", "c-common"), ("th_period", "c-when"), ("th_sources", "c-src"),
                     ("th_year", "c-year"), ("th_source", "c-source"), ("th_checked", "c-checked")):
        lab = self.esc(T(key))
        html = html.replace('data-label="%s"' % lab, 'data-label="%s" class="%s"' % (lab, cls))
        html = html.replace('<th scope="col">%s</th>' % T(key), '<th scope="col" class="%s">%s</th>' % (cls, T(key)))
    return html


def cancers_page(self):
    self.depth, self.src_used = 1, []
    T, esc = self.T, self.esc
    path = "work/cancers.html"
    groups = {}
    for c in self.wp["cancers"]:
        groups.setdefault(c["organ"] or "", []).append(c)
    secs = []
    for organ in sorted(groups):
        items = []
        for c in sorted(groups[organ], key=lambda c: c["name"]["en"]):
            ests = [self.agents[x["id"]] for x in c["agents"] if x["ev"] == "est"]
            suss = [self.agents[x["id"]] for x in c["agents"] if x["ev"] == "sus"]
            al = lambda ls: self.sep().join('<a href="%s">%s</a>' % (self.agent_url(a), self.aname(a)) for a in sorted(ls, key=lambda a: a["name"]["en"])) or "&ndash;"
            jl = self.sep().join('<a href="%s">%s</a>' % (self.job_url(j), self.jname(self.jobs[j])) for j in c["jobs"]) or "&ndash;"
            items.append('<tr id="c-%d"><th scope="row" data-label="%s">%s</th><td data-label="%s">%s</td><td data-label="%s">%s</td><td data-label="%s">%s</td></tr>' % (
                len(items), esc(T("th_cancer")), self.cname(c["id"]), esc(self.d["lbl_est"]), al(ests), esc(self.d["lbl_sus"]), al(suss), esc(T("th_jobs")), jl))
        secs.append('<section class="w-sec"><h2>%s</h2><div class="tbl-wrap w-tbl" role="region" tabindex="0" aria-label="%s"><table class="wtable"><thead><tr><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>%s</tbody></table></div></section>' % (
            esc(self.organ_name(organ)), esc(self.organ_name(organ)), T("th_cancer"), self.d["lbl_est"], self.d["lbl_sus"], T("th_jobs"), "".join(items)))
    hero = ('<section class="tool-hero plain w-hero"><div class="wrap"><div class="crumb"><a href="%s">EpiDetective</a> &middot; <a href="%s">%s</a></div><h1>%s</h1><p class="lede">%s</p>%s</div></section>' % (
        self.rr + "index.html", self.hub(), T("nav_work"), T("cancers_h1"), T("cancers_lede"), self.draft_box()))
    body = self.hazard() + '<p class="def"><b>%s</b> %s</p>' % (self.d["lbl_sus"] + ":", T("def_suspected")) + "".join(secs) + \
        '<p class="sub">%s</p>' % T("cancers_note") + self.cite_block(T("cancers_h1"), path)
    return {"path": path, "title": T("cancers_h1") + self.H["TITLE_SEP"].get(self.lang, " · ") + "EpiDetective", "desc": T("cancers_lede"),
            "hero": hero, "body": body, "ld": None, "class": "w-cancers"}


def organ_name(self, organ):
    return self.T("organ_" + re.sub(r"[^a-z]+", "_", organ.lower()).strip("_")) if ("organ_" + re.sub(r"[^a-z]+", "_", organ.lower()).strip("_")) in self.w else organ


def clinician_page(self):
    self.depth, self.src_used = 1, []
    T, esc = self.T, self.esc
    path = "work/clinician.html"
    rows = []
    for c in sorted(self.wp["cancers"], key=lambda c: c["name"]["en"]):
        ests = sorted([self.agents[x["id"]] for x in c["agents"] if x["ev"] == "est"], key=lambda a: a["name"]["en"])
        suss = sorted([self.agents[x["id"]] for x in c["agents"] if x["ev"] == "sus"], key=lambda a: a["name"]["en"])
        if not ests:
            continue
        jobs = sorted({jl["job"] for x in c["agents"] if x["ev"] == "est" for jl in self.agents[x["id"]]["jobs"]})
        rows.append('<tr><th scope="row" data-label="%s">%s</th><td data-label="%s">%s</td><td data-label="%s">%s</td></tr>' % (
            esc(T("th_cancer")), self.cname(c["id"]), esc(T("th_est_agents")), self.sep().join(self.aname(a) for a in ests),
            esc(T("th_typical_jobs")), self.sep().join('<a href="%s">%s</a>' % (self.job_url(j), self.jname(self.jobs[j])) for j in jobs[:5])
            + (" " + T("and_more") if len(jobs) > 5 else "")))
    hero = ('<section class="tool-hero plain w-hero"><div class="wrap"><div class="crumb"><a href="%s">EpiDetective</a> &middot; <a href="%s">%s</a></div><h1>%s</h1><p class="lede">%s</p>%s</div></section>' % (
        self.rr + "index.html", self.hub(), T("nav_work"), T("clin_h1"), T("clin_lede"), self.draft_box()))
    body = (self.printhead(T("clin_h1"), path)
            + '<section class="w-sec"><h2>%s</h2><ol class="w-q">%s</ol></section>' % (T("clin_h_q"), "".join("<li>%s</li>" % T("clin_q%d" % i) for i in (1, 2, 3)))
            + '<section class="w-sec"><h2>%s</h2><div class="tbl-wrap w-tbl" role="region" tabindex="0" aria-label="%s"><table class="wtable compact"><thead><tr><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>%s</tbody></table></div><p class="sub">%s</p></section>' % (
                T("clin_h_table"), esc(T("clin_h_table")), T("th_cancer"), T("th_est_agents"), T("th_typical_jobs"), "".join(rows), T("clin_table_note"))
            + '<!-- DATA HOOK: a sourced latency table by cancer site (data/workplace/latency.json) replaces the general statement below when it exists -->'
            + '<section class="w-sec"><h2>%s</h2><p>%s</p></section>' % (T("clin_h_latency"), T("clin_latency"))
            + '<section class="w-sec"><h2>%s</h2><p>%s</p><p class="sub">%s</p></section>' % (T("clin_h_refer"), T("clin_refer"), T("clin_not_screening"))
            + self.hazard() + self.cite_block(T("clin_h1"), path))
    return {"path": path, "title": T("clin_h1") + self.H["TITLE_SEP"].get(self.lang, " · ") + "EpiDetective", "desc": T("clin_lede"),
            "hero": hero, "body": body, "ld": None, "class": "w-clin"}


def pathway_html(self):
    T, esc = self.T, self.esc
    rec = self.wp["recognition"]
    secs = []
    for key, jurs in (("eu", ("eu", "fr")), ("us", ("us",)), ("cn", ("cn",))):
        body = []
        for jur in jurs:
            r = rec.get(jur)
            if not r:
                continue
            h = "<h3>%s</h3>" % (T("jur_eu") if jur == "eu" else T("fr_detail") if jur == "fr" else T("jur_" + jur))
            part = ["<p>%s</p>" % self.en_only(r["summary"]) if self.nm(r["summary"]) else ""]
            if r["pathway"]:
                part.append("<h4>%s</h4><ol class=\"w-steps\">%s</ol>" % (T("pw_steps"), "".join(
                    "<li>%s%s</li>" % (self.en_only(p["step"]), (' <a href="%s" rel="noopener">%s</a>' % (esc(p["link"]), T("official_link"))) if p.get("link") else "")
                    for p in r["pathway"])))
            if r["time_limits"]:
                part.append("<h4>%s</h4><p class=\"sub\"><b>%s</b></p><ul>%s</ul>" % (T("pw_deadlines"), T("pw_deadline_warn"), "".join(
                    "<li>%s %s</li>" % (self.en_only(t["text"]), self.cites([t["src"]]) if t.get("src") else "") for t in r["time_limits"])))
            if r.get("realities"):
                part.append("<h4>%s</h4><ul>%s</ul>" % (T("pw_realities"), "".join(
                    "<li>%s %s</li>" % (self.en_only(t["text"]), self.cites([t["src"]]) if t.get("src") else "") for t in r["realities"])))
            if r["programmes"]:
                part.append("<h4>%s</h4><ul>%s</ul>" % (T("pw_programmes"), "".join(
                    "<li><b>%s</b>%s %s</li>" % (
                        (('<a href="%s" rel="noopener">%s</a>' % (esc(p["url"]), self.en_only(p["name"]))) if p.get("url") else self.en_only(p["name"])),
                        (" &mdash; " + self.en_only(p["who"])) if self.nm(p["who"]) else "",
                        ("<br><span class=\"sub\">%s</span>" % self.en_only({"en": p["covers"].get("en"), "zh": p["covers"].get("zh")})) if p["covers"].get("en") or p["covers"].get("zh") else "")
                    for p in r["programmes"])))
            if r["help"]:
                part.append("<h4>%s</h4><ul>%s</ul>" % (T("pw_help"), "".join(
                    '<li><a href="%s" rel="noopener">%s</a></li>' % (esc(h_["url"]), esc(h_["name"])) if h_.get("url") else "<li>%s</li>" % esc(h_["name"]) for h_ in r["help"])))
            part.append('<p class="sub">%s %s</p>' % (T("last_checked"), esc(r["last_checked"] or "")))
            body.append(h + "".join(part))
        secs.append('<div class="jur-sec" data-jur="%s">%s</div>' % (key, "".join(body) or "<p>%s</p>" % T("pw_none")))
    secs.append('<div class="jur-sec" data-jur="other"><h3>%s</h3>%s</div>' % (T("jur_other"), self.jur_other()))
    return "".join(secs)


def patients_page(self):
    self.depth, self.src_used = 1, []
    T, esc = self.T, self.esc
    path = "work/patients.html"
    blob = {}
    for j in self.wp["jobs"]:
        ags = []
        for l in sorted([l for l in j["links"] if l.get("concerns") != "children"], key=self.rank):
            a = self.agents[l["agent"]]
            ags.append([self.nm(a["name"]), self.d[self.H["GROUP_KEY"][a["group"]]] + " (" + self.H["group_code"](self.d, a["group"]) + ")", self.agent_url(a)])
        blob[j["id"]] = {"n": self.nm(j["name"]), "a": ags, "u": self.job_url(j["id"])}
    jobs_json = json.dumps(blob, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    strings = {k[3:]: v for k, v in self.w.items() if k.startswith("pl_")}
    str_json = json.dumps(strings, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    opts = "".join('<option value="%s"></option>' % esc(self.nm(j["name"])) for j in sorted(self.wp["jobs"], key=lambda j: self.nm(j["name"])))
    hero = ('<section class="tool-hero plain w-hero"><div class="wrap"><div class="crumb"><a href="%s">EpiDetective</a> &middot; <a href="%s">%s</a></div><h1>%s</h1><p class="lede">%s</p>%s</div></section>' % (
        self.rr + "index.html", self.hub(), T("nav_work"), T("pat_h1"), T("pat_lede"), self.draft_box()))
    form = ('<form class="pl-form" id="pl-form" autocomplete="off"><div class="pl-row"><label for="pl-job">%s</label>'
            '<input id="pl-job" name="job" list="pl-jobs" maxlength="120" required><datalist id="pl-jobs">%s</datalist><p class="sub">%s</p></div>'
            '<div class="pl-row two"><div><label for="pl-from">%s</label><input id="pl-from" name="from" inputmode="numeric" maxlength="9" placeholder="1998"></div>'
            '<div><label for="pl-to">%s</label><input id="pl-to" name="to" maxlength="9" placeholder="2008"></div></div>'
            '<div class="pl-row"><label for="pl-tasks">%s</label><textarea id="pl-tasks" name="tasks" rows="2" maxlength="600"></textarea></div>'
            '<div class="pl-row"><label for="pl-products">%s</label><textarea id="pl-products" name="products" rows="2" maxlength="600"></textarea></div>'
            '<div class="pl-row"><label for="pl-prot">%s</label><textarea id="pl-prot" name="prot" rows="2" maxlength="600"></textarea></div>'
            '<p><button class="btn btn-solid" type="submit">%s</button></p></form>' % (
                T("pl_job"), opts, T("pl_job_hint"), T("pl_from"), T("pl_to"), T("pl_tasks"), T("pl_products"), T("pl_prot"), T("pl_add")))
    tool = ('<section class="w-sec" id="list"><h2>%s</h2><div id="pl-app" data-lang="%s"><noscript><p class="w-placeholder">%s</p></noscript>%s'
            '<div id="pl-print"><div class="pl-head"><p class="ph-t">%s</p><p class="sub">%s</p></div><ol id="pl-items"></ol><p id="pl-empty" class="sub">%s</p></div>'
            '<div class="pl-actions"><button class="btn btn-solid" type="button" id="pl-printbtn">%s</button> <button class="btn btn-ghost" type="button" id="pl-clear">%s</button>'
            '<label class="pl-keep"><input type="checkbox" id="pl-keep" checked> %s</label></div><p class="privacy" id="pl-privacy">%s</p></div>'
            '<script type="application/json" id="pl-jobs-data">%s</script><script type="application/json" id="pl-str">%s</script></section>' % (
                T("pat_h_tool"), self.lang, T("pl_nojs"), form, T("pat_print_title"), T("pat_print_sub"), T("pl_empty"),
                T("pl_print"), T("pl_clear"), T("pl_keep"), T("pat_privacy"), jobs_json, str_json))
    steps = '<ol class="w-steps big">%s</ol>' % "".join("<li>%s</li>" % T("pat_step%d" % i) for i in range(1, 6))
    body = (self.printhead(T("pat_h1"), path)
            + '<aside class="notbox" role="note"><h2>%s</h2><ul>%s</ul></aside>' % (T("pat_not_h"), "".join("<li>%s</li>" % T("pat_not%d" % i) for i in range(1, 6)))
            + self.hazard("patient")
            + '<section class="w-sec"><h2>%s</h2>%s</section>' % (T("pat_h_steps"), steps)
            + tool
            + '<section class="w-sec jur-scope" id="pathway"><h2>%s</h2><p>%s</p>%s<p class="jur-prompt" hidden>%s</p>%s</section>' % (
                T("pat_h_pathway"), T("pat_pathway_intro"), self.jur_switch(), T("jur_prompt"), pathway_html(self))
            + '<section class="w-sec" id="support"><h2>%s</h2><p>%s</p></section>' % (T("pat_h_support"), T("pat_support"))
            + '<section class="w-sec" id="sources"><h2>%s</h2>%s</section>' % (T("h_sources"), self.sources_html()))
    return {"path": path, "title": T("pat_h1") + self.H["TITLE_SEP"].get(self.lang, " · ") + "EpiDetective", "desc": T("pat_lede"),
            "hero": hero, "body": body, "ld": None, "class": "w-patients"}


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
            esc(T("th_scope")), esc(b["scope"]), esc(T("th_value")), esc(b["value"]), esc(T("th_year")), esc(b["year"]),
            esc(T("th_source")), self.cites([b["src"]]) if b.get("src") else "", esc(b.get("status") or "")))
    burden_t = ('<div class="tbl-wrap w-tbl" role="region" tabindex="0" aria-label="%s"><table class="wtable compact"><thead><tr><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>%s</tbody></table></div>' % (
        esc(T("method_h_burden")), T("th_scope"), T("th_value"), T("th_year"), T("th_source"), "".join(burden)))
    mailto = self.H["mailto_report"](self.d, self.lang)
    dl = ('<ul><li><a href="%sdata/workplace/workplace.json" download>workplace.json</a> (%s)</li></ul>' % (self.sp, T("method_dl_note")))
    body = "".join([
        sec(T("method_h_what"), "<p>%s</p><p>%s</p>" % (T("personal_line"), T("method_what")), "what"),
        sec(T("method_h_links"), "<p>%s</p>%s<p>%s</p>" % (T("method_links"), tiers, T("method_tier4")), "links"),
        sec(T("method_h_coding"), "<p>%s</p>" % T("method_coding"), "coding"),
        sec(T("method_h_period"), "<p>%s</p>" % T("method_period"), "period"),
        sec(T("method_h_limits"), "<p>%s</p>" % T("method_limits"), "limits"),
        sec(T("method_h_burden"), "<p>%s</p>%s" % (T("method_burden"), burden_t), "burden"),
        sec(T("method_h_versions"), "<p>%s</p>%s<h3>%s</h3><ul><li><b>v%s</b> (%s): %s</li></ul>" % (
            T("method_versions", v=self.version, d=self.built), stats, T("method_h_changes"), self.version, self.built, T("method_change_1")), "versions"),
        sec(T("method_h_reviewers"), "<p>%s</p>" % T("method_reviewers"), "reviewers"),
        sec(T("method_h_terms"), "<p>%s</p>" % T("method_terms"), "terms"),
        sec(T("method_h_privacy"), "<p>%s</p>" % T("method_privacy"), "privacy"),
        sec(T("method_h_corrections"), '<p>%s <a href="%s">%s</a></p>' % (T("method_corrections"), mailto, "epidetective@gmail.com"), "corrections"),
        sec(T("method_h_cite"), self.cite_block(T("method_title"), path) + "<p>%s</p>" % T("method_cite_note"), "cite"),
        sec(T("method_h_data"), dl, "data"),
        sec(T("h_sources"), self.sources_html(), "sources")])
    hero = ('<section class="tool-hero plain w-hero"><div class="wrap"><div class="crumb"><a href="%s">EpiDetective</a> &middot; <a href="%s">%s</a></div><h1>%s</h1><p class="lede">%s</p>%s</div></section>' % (
        self.rr + "index.html", self.hub(), T("nav_work"), T("method_title"), T("method_lede"), self.draft_box()))
    return {"path": path, "title": T("method_title") + self.H["TITLE_SEP"].get(self.lang, " · ") + "EpiDetective", "desc": T("method_lede"),
            "hero": hero, "body": body, "ld": None, "class": "w-method"}


Site.cancers_page, Site.clinician_page = cancers_page, clinician_page
Site.patients_page, Site.method_page, Site.organ_name = patients_page, method_page, organ_name


def search_index(self):
    """assets/workplace/search-<lang>.json: names, synonyms, tasks, products and agents of both languages."""
    wp = self.wp
    self.depth = 0
    sec_name = {j: self.nm(s["name"]) for s in wp["sectors"] for j in s["jobs"]}
    out = []
    for j in wp["jobs"]:
        kw = []
        for lang in WLANGS:
            kw.append(j["name"].get(lang) or "")
            kw += j["synonyms"].get(lang, [])
            kw += [self.nm(t) if lang == self.lang else (t.get(lang) or "") for t in j["tasks"]]
            kw += j["product_terms"].get(lang, [])
        kw += j["esco"]
        for l in j["links"]:
            a = self.agents[l["agent"]]
            kw += [a["name"]["en"], a["name"]["zh"]] + [p.get(lang) or "" for p in l["products"] for lang in WLANGS]
        kw = sorted({k.strip() for k in kw if k and k.strip()})
        out.append({"t": "job", "n": self.nm(j["name"]), "u": self.job_url(j["id"]).replace("work/", "work/", 1), "s": sec_name.get(j["id"], ""), "k": kw,
                    "c": len([l for l in j["links"] if l.get("concerns") != "children"])})
    for a in wp["agents"]:
        out.append({"t": "agent", "n": self.nm(a["name"]), "u": "work/agent/%s.html" % a["slug"], "s": self.d[self.H["GROUP_KEY"][a["group"]]],
                    "k": sorted({a["name"]["en"], a["name"]["zh"]})})
    return json.dumps(out, ensure_ascii=False, separators=(",", ":"))


Site.search_index = search_index


def render_all(H, wp, wstr, main_d, lang, published):
    """[(path under the language root, html)] and the search index text."""
    site = Site(H, wp, wstr, main_d, lang, published)
    pages = [site.hub_page()]
    pages += [site.job_page(j) for j in wp["jobs"] if j["links"] or wp["meta"]["mode"] != "published"]
    pages += [site.agent_page(a) for a in wp["agents"]]
    pages += [site.cancers_page(), site.clinician_page(), site.patients_page(), site.method_page()]
    return site, pages


def build_pages(H, wp, wstr, main_d, lang, published, shared, templates):
    """Every workplace page of one language, composed in the shell:
    [(relative path under the language's root, html text)], plus the search index
    as the last item with its site-root path."""
    site, pages = render_all(H, wp, wstr, main_d, lang, published)
    d = main_d[lang]
    out = []
    fill = H["fill"]
    for page in pages:
        # the page's depth is where it lives, whatever state the last render left behind
        path = page["path"]
        site.depth = path.count("/")
        ctx = dict(d)
        ctx.update(shared)
        for k, v in site.w.items():
            ctx["w_" + k] = v
        rr, sp = site.rr, site.sp
        ctx.update({
            "LANG": lang, "DIR": d.get("lang_dir", "ltr"), "PREFIX": sp,
            "URL_HOME": rr + "index.html", "URL_GAMES": rr + "games.html", "URL_BLOG": rr + "blog.html",
            "URL_ABOUT": rr + "about.html", "URL_HWC": rr + "how-we-check.html", "URL_READING": rr + "reading.html",
            "URL_WORK": rr + "work.html", "URL_METHOD": site.wurl("method.html"),
            "URL_PREVENTION": sp + H["PREVENTION_PATH"] + ("" if lang == "en" else "?lang=" + lang),
            "URL_TOOL": H["tool_link"]("cancer", None, None, lang), "URL_TOOL2": H["tool_link"]("chronic", None, None, lang),
            "CANONICAL": H["abs_url"](lang, path),
            "WP_TITLE": site.esc(page["title"]), "WP_DESC": site.esc(page["desc"]),
            "WP_ROBOTS": "" if published else '<meta name="robots" content="noindex">',
            "WP_CLASS": page["class"], "WP_ROOT": rr,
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
            '<a href="%s" hreflang="%s" lang="%s">%s</a>' % (site.other(o, "work.html"), o, o, main_d[o]["lang_name"]) for o in ("fr", "es", "ru"))
        ctx["WP_JSONLD"] = ('<script type="application/ld+json">\n%s\n</script>' % json.dumps(page["ld"], ensure_ascii=False, indent=2).replace("</", "<\\/")) if page.get("ld") else ""
        if page["class"] == "w-hub":
            ctx.update(page["extra"])
            main = fill(templates["work-hub.html"], ctx, "%s/work.html" % lang)
        else:
            ctx["WP_HERO"], ctx["WP_BODY"] = page["hero"], page["body"]
            tpl = {"w-job": "work-job.html", "w-agent": "work-agent.html", "w-cancers": "work-cancers.html",
                   "w-clin": "work-clinician.html", "w-patients": "work-patients.html", "w-method": "work-method.html"}[page["class"]]
            main = fill(templates[tpl], ctx, "%s/%s" % (lang, path))
        ctx["WP_MAIN"] = main
        out.append((path, fill(templates["work-shell.html"], ctx, "%s/%s (shell)" % (lang, path))))
    if site.missing:
        raise SystemExit("workplace strings missing in %s: %s" % (lang, sorted(site.missing)))
    return out, site.search_index()
