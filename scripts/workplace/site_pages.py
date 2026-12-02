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

    def prev_html(self, l):
        out = []
        for pv in l["prev"]:
            band = pv["band"]
            word = self.T("band_" + band)
            if band == "not_quantified":
                out.append('<span class="band b-nq">%s</span>' % word)
                continue
            where = ""
            if pv["level"] == "sector":
                where = ' <span class="band-where">%s</span>' % self.T("band_sector", name=self.esc(self._sector_label(pv)))
            else:
                where = ' <span class="band-where">%s</span>' % self.T("band_job")
            out.append('<span class="band b-%s">%s</span>%s%s' % (
                band, word, where, self.cites([pv["src"]]) if pv.get("src") else ""))
        return "<br>".join(out) or '<span class="band b-nq">%s</span>' % self.T("band_not_quantified")

    def _sector_label(self, pv):
        s = pv.get("setting") or ""
        return re.sub(r"\s*\(sector\)\s*$", "", s) or self.T("band_sector_unnamed")

    def how_cell(self, j, l, show_tasks=False):
        parts = ["<p>%s</p>" % self.esc(self.nm(l["how"]))]
        prods = [self.esc(self.nm(p)) for p in l["products"]]
        if prods:
            parts.append('<p class="sub"><span class="k">%s</span> %s</p>' % (self.T("products"), self.sep().join(prods)))
        if show_tasks and l["tasks"]:
            tk = {t["id"]: self.nm(t) for t in j["tasks"]}
            parts.append('<p class="sub"><span class="k">%s</span> %s</p>' % (
                self.T("in_tasks"), self.sep().join(self.esc(tk.get(t, t)) for t in l["tasks"])))
        return "".join(parts)

    def cancers_cell(self, a):
        est, sus = self.agent_cancers(a, "est"), self.agent_cancers(a, "sus")
        out = []
        if est:
            out.append('<p><span class="k ev-est">%s</span> %s</p>' % (self.d["lbl_est"], self.sep().join(est)))
        if sus:
            out.append('<p><span class="k ev-sus">%s</span> %s</p>' % (self.d["lbl_sus"], self.sep().join(sus)))
        if not out:
            out.append('<p class="sub">%s</p>' % self.T("no_cancer_site"))
        return "".join(out)

    def link_table(self, j, links, block):
        """block A / B / C: one table of links."""
        rows = []
        for l in links:
            a = self.agents[l["agent"]]
            status = ""
            if l["status"] == "disputed":
                status = ' <span class="badge st-disputed">%s</span>' % self.T("status_disputed")
            if l.get("concerns") == "children":
                status += ' <span class="badge st-children">%s</span>' % self.T("for_children")
            cells = ['<th scope="row" data-label="%s"><a href="%s">%s</a>%s</th>' % (
                self.esc(self.T("th_agent")), self.agent_url(a), self.aname(a), status),
                '<td data-label="%s">%s<span class="vol">%s</span></td>' % (
                    self.esc(self.T("th_label")), self.group_label(a["group"]),
                    self.esc(self.H["vol_text"](self.d, a["vol"].split(",")[-1].strip() or a["vol"], a["year"])))
                if False else '<td data-label="%s">%s</td>' % (self.esc(self.T("th_label")), self.group_label(a["group"])),
                '<td data-label="%s">%s</td>' % (self.esc(self.T("th_cancers")), self.cancers_cell(a)),
                '<td data-label="%s">%s</td>' % (self.esc(self.T("th_how")), self.how_cell(j, l, block == "C"))]
            if block != "A":
                cells.append('<td data-label="%s">%s</td>' % (self.esc(self.T("th_common")), self.prev_html(l)))
                cells.append('<td data-label="%s">%s</td>' % (self.esc(self.T("th_period")), self.period_badge(l["period"])))
            cells.append('<td data-label="%s">%s</td>' % (self.esc(self.T("th_tier")), self.tier_badge(l["tier"])))
            cells.append('<td data-label="%s">%s</td>' % (self.esc(self.T("th_sources")), self.cites(l["src"])))
            rows.append("<tr>%s</tr>" % "".join(cells))
        heads = ["th_agent", "th_label", "th_cancers", "th_how"] + (["th_common", "th_period"] if block != "A" else []) + ["th_tier", "th_sources"]
        return ('<div class="tbl-wrap w-tbl" role="region" tabindex="0" aria-label="%s"><table class="wtable">'
                '<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div><p class="def"><b>%s</b> %s</p>'
                % (self.esc(self.T("block_" + block.lower())), "".join('<th scope="col">%s</th>' % self.T(h) for h in heads),
                   "".join(rows), self.d["lbl_sus"] + ":", self.T("def_suspected")))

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
    def limits_rows(self, agent_ids, jur):
        rows = []
        for aid in agent_ids:
            a = self.agents[aid]
            ents = a["limits"].get(jur, [])
            if not ents:
                rows.append('<tr class="nolimit"><th scope="row" data-label="%s"><a href="%s">%s</a></th>'
                            '<td colspan="6" data-label="%s">%s</td></tr>' % (
                                self.esc(self.T("th_agent")), self.agent_url(a), self.aname(a),
                                self.esc(self.T("th_limit")), self.T("limit_unchecked")))
                continue
            for e in ents:
                vals = e["values"]
                if vals:
                    for v in vals:
                        year = self.limit_year(e)
                        rows.append(
                            '<tr><th scope="row" data-label="%s"><a href="%s">%s</a>%s</th>'
                            '<td data-label="%s"><b>%s %s</b>%s</td><td data-label="%s">%s</td><td data-label="%s">%s</td>'
                            '<td data-label="%s">%s</td><td data-label="%s">%s</td><td data-label="%s">%s</td></tr>' % (
                                self.esc(self.T("th_agent")), self.agent_url(a), self.aname(a),
                                ('<br><span class="sub">%s</span>' % self.esc(e["substance"])) if e.get("substance") and e["substance"] != a["name"]["en"] else "",
                                self.esc(self.T("th_limit")), self.esc(str(v["value"])), self.esc(v["unit"] or ""),
                                ('<br><span class="sub">%s</span>' % self.esc(v["fraction"])) if v.get("fraction") else "",
                                self.esc(self.T("th_avg")), self.esc(v["kind"] or ""),
                                self.esc(self.T("th_status")), self.T("status_" + v["status"]),
                                self.esc(self.T("th_year")), year,
                                self.esc(self.T("th_source")), self.limit_src(e),
                                self.esc(self.T("th_checked")), self.esc(e.get("last_checked") or "")))
                else:
                    rows.append('<tr class="nolimit"><th scope="row" data-label="%s"><a href="%s">%s</a></th>'
                                '<td colspan="4" data-label="%s">%s</td><td data-label="%s">%s</td><td data-label="%s">%s</td></tr>' % (
                                    self.esc(self.T("th_agent")), self.agent_url(a), self.aname(a),
                                    self.esc(self.T("th_limit")), self.T("limit_none") + self.limit_note(e),
                                    self.esc(self.T("th_source")), self.limit_src(e),
                                    self.esc(self.T("th_checked")), self.esc(e.get("last_checked") or "")))
        return rows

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

    def limits_table(self, agent_ids, jur):
        rows = self.limits_rows(agent_ids, jur)
        if not rows:
            return '<p class="sub">%s</p>' % self.T("limit_none_job")
        heads = ["th_agent", "th_limit", "th_avg", "th_status", "th_year", "th_source", "th_checked"]
        return ('<div class="tbl-wrap w-tbl" role="region" tabindex="0" aria-label="%s"><table class="wtable limits">'
                '<caption>%s</caption><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
                % (self.esc(self.T("h_limits")), self.T("limit_caption"),
                   "".join('<th scope="col">%s</th>' % self.T(h) for h in heads), "".join(rows)))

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
