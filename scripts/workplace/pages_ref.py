"""The three reference pages of the Work and cancer section, in the second design:
the cancers page (a cancer site -> agents -> jobs), the clinician page (one A4 sheet) and the
patients page (the private work-history list, and the recognition route by place).

Same structure and helpers as pages_v2.py (dots and group codes, jur_switch2, sources, cite block).
site_pages.py calls cancers_page2, clinician_page2 and patients_page2; `attach(Site)` adds them.
Every visible string comes through self.T or self.nm; every composed sentence is built in one function.
"""
import json
import re

import pages_v2 as V2

GKEY = V2.GKEY
GROUPS = V2.GROUPS
JURS = V2.JURS
INFECTION = "Infections"
TOP_JOBS = 5          # jobs shown for a cancer site on the clinician page, then "+n more"
LIST_JOBS = 4         # the same on the cancers page
BLANK_ROWS = 6


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def hero_ref(self, title, lede, path, extra=""):
    """Breadcrumb, print head, title, one plain sentence."""
    T = self.T
    return ('<section class="tool-hero plain w-hero rf-hero"><div class="wrap">'
            '<div class="crumb"><a href="%s">EpiDetective</a> &middot; <a href="%s">%s</a></div>%s%s'
            '<h1>%s</h1><p class="rf-lede">%s</p>%s</div></section>' % (
                self.rr + "index.html", self.hub(), T("nav_work"), self.printhead(title, path), self.draft_box(),
                self.esc(title), lede, extra))


def live_jobs(self, a):
    """The ids of the jobs of this site (with a page) in which the agent is documented."""
    return sorted({x["job"] for x in a["jobs"] if self.jobs.get(x["job"]) and self.jobs[x["job"]]["links"]})


def agent_order(self, a):
    g = a["group"]
    return (GROUPS.index(g) if g in GROUPS else 9, a["name"]["en"])


def site_map(self):
    """cancer site -> {agent id: {"ev": best level, "jobs": {job id: level}}}, from the job links of the workers
    themselves (merged rows, as on the job page), not from the global agent-to-cancer map."""
    out = {}
    for j in self.wp["jobs"]:
        if not j["links"]:
            continue
        for m in self.merged(j):
            for ev in ("est", "sus"):
                for cid in m["cancers"][ev]:
                    e = out.setdefault(cid, {}).setdefault(m["agent"], {"ev": "sus", "jobs": {}})
                    if ev == "est":
                        e["ev"] = "est"
                    if e["jobs"].get(j["id"]) != "est":
                        e["jobs"][j["id"]] = ev
    return out


def jobs_html(self, jids, shown):
    """Jobs as links: the first `shown`, the rest open in place, so nothing is cut off."""
    T = self.T
    links = ['<a href="%s">%s</a>' % (self.job_url(j), self.jname(self.jobs[j])) for j in jids]
    out = '<p class="rf-j">%s</p>' % self.sep().join(links[:shown])
    if len(links) > shown:
        out += '<details class="j2-ev rf-more"><summary>%s</summary><p>%s</p></details>' % (
            T("v2_more_values", n=len(links) - shown), self.sep().join(links[shown:]))
    return out


# ---------- the cancers page ----------
def cancers_page2(self):
    self.depth, self.src_used = 1, []
    T, esc, d = self.T, self.esc, self.d
    path = "work/cancers.html"
    groups = {}
    smap = self.site_map()
    for c in sorted(self.wp["cancers"], key=lambda c: c["name"]["en"]):
        if c["id"] not in smap:
            continue
        agents = [(self.agents[aid], e["ev"]) for aid, e in smap[c["id"]].items()]
        jobs = {}
        for e in smap[c["id"]].values():
            for j, ev in e["jobs"].items():
                jobs[j] = min(jobs.get(j, 9), 0 if ev == "est" else 1)
        jids = sorted(jobs, key=lambda j: (jobs[j], self.jobs[j]["name"]["en"]))
        agents.sort(key=lambda t: (0 if t[1] == "est" else 1, agent_order(self, t[0])))
        note = ('<p class="sub rf-infnote">%s</p>' % T("rf2_infection_note")) if all(a["category"] == INFECTION for a, _e in agents) else ""
        lis = "".join(
            '<li class="%s">%s%s%s<span class="vh"> %s </span><span class="gc">%s</span></li>' % (
                ev, self.dot(a), self.alink(a, esc(self.short(a))), self.dag(a["id"], c["id"]), esc(d["lbl_est" if ev == "est" else "lbl_sus"]),
                self.H["group_code"](d, a["group"])) for a, ev in agents)
        note += self.dag_note(lis)
        row = ('<tr class="rf-row" id="c-%s"><th scope="row">%s</th><td data-label="%s"><ul class="rf-ag">%s</ul>%s</td>'
               '<td data-label="%s">%s</td></tr>' % (slug(c["id"]), self.cname(c["id"]), esc(T("rf2_c_th_agents")), lis, note,
                                                      esc(T("rf2_c_th_jobs")), self.jobs_html(jids, LIST_JOBS)))
        groups.setdefault(c["organ"] or "", []).append((row, agents))
    organs = sorted(groups)
    present = [g for g in GROUPS if any(a["group"] == g for rows in groups.values() for _r, ags in rows for a, _e in ags)]
    jump = '<nav class="rf-jump" aria-labelledby="rf-jump-h"><p class="label" id="rf-jump-h">%s</p><ul>%s</ul></nav>' % (
        T("rf2_c_jump"), "".join('<li><a href="#o-%s">%s</a></li>' % (slug(o), esc(self.organ_name(o))) for o in organs))
    key = "".join('<li><span class="mk %s"></span>%s%s<span class="gc">%s</span></li>' % (
        GKEY[g], self.grp_word(g), "" if self.lang == "zh" else "&nbsp;", self.paren(self.H["group_code"](d, g))) for g in present)
    legend = '<div class="rf-key"><ul class="j2-legend">%s</ul><p>%s</p></div>' % (key, T("rf2_c_legend"))
    head = '<tr><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th></tr>' % (
        T("th_cancer"), T("rf2_c_th_agents"), T("rf2_c_th_jobs"))
    secs = "".join(
        '<section class="w-sec rf-sec" id="o-%s"><h2>%s</h2><table class="rf-tbl rf-cancers"><thead>%s</thead><tbody>%s</tbody></table></section>' % (
            slug(o), esc(self.organ_name(o)), head, "".join(r for r, _a in groups[o])) for o in organs)
    body = (jump + legend + secs + '<p class="sub rf-cap">%s %s</p>' % (T("v2_note"), T("cancers_note"))
            + self.cite_block(T("cancers_h1"), path))
    return {"path": path, "title": T("cancers_h1") + self.H["TITLE_SEP"].get(self.lang, " · ") + "EpiDetective", "desc": T("cancers_lede"),
            "hero": self.hero_ref(T("cancers_h1"), T("cancers_lede"), path), "body": body, "ld": None, "class": "w-cancers2"}


# ---------- the clinician page ----------
def route_steps(self, r, shown):
    """The first steps of a recognition route, the others open in place."""
    T, esc = self.T, self.esc
    items = ["<li>%s%s</li>" % (self.en_only(p["step"]),
                                (' <a href="%s" rel="noopener">%s</a>' % (esc(p["link"]), T("official_link"))) if p.get("link") else "")
             for p in r["pathway"]]
    out = '<ol class="rf-steps">%s</ol>' % "".join(items[:shown])
    if len(items) > shown:
        out += '<details class="j2-ev rf-more"><summary>%s</summary><ol class="rf-steps" start="%d">%s</ol></details>' % (
            T("rf2_k_more_steps", n=len(items) - shown), shown + 1, "".join(items[shown:]))
    return out


def inf_sentence(self, inf, jids):
    """'Asbestos and X are documented in A and B': names in a sentence, so it goes through Site.sentence."""
    jobs = ['<a href="%s">%s</a>' % (self.job_url(j), self.mid(self.jname(self.jobs[j]))) for j in jids]
    return self.T("rf2_k_inf", agents=self.andlist([self.alink(a, self.esc(self.mid(self.short(a)))) for a in inf]),
                  jobs=(self.andlist(jobs) if self.lang == "zh" else "; ".join(jobs)))


def clinician_page2(self):
    self.depth, self.src_used = 1, []
    T, esc = self.T, self.esc
    path = "work/clinician.html"
    rows = []
    smap = self.site_map()
    for c in sorted(self.wp["cancers"], key=lambda c: c["name"]["en"]):
        # established agents of work; infections are named under the table, not listed as a cancer's cause
        es = [(self.agents[aid], e) for aid, e in smap.get(c["id"], {}).items()
              if e["ev"] == "est" and self.agents[aid]["category"] != INFECTION]
        if not es:
            continue
        es.sort(key=lambda t: agent_order(self, t[0]))
        ests = [a for a, _e in es]
        count = {}
        for _a, e in es:
            for j, ev in e["jobs"].items():
                if ev == "est":
                    count[j] = count.get(j, 0) + 1
        jids = sorted(count, key=lambda j: (-count[j], self.jobs[j]["name"]["en"]))
        names = self.sep().join(self.alink(a, esc(self.short(a))) + self.dag(a["id"], c["id"]) for a in ests)
        rows.append('<tr class="rf-row"><th scope="row">%s</th><td data-label="%s">%s</td><td data-label="%s">%s</td></tr>' % (
            self.cname(c["id"]), esc(T("th_est_agents")), names + self.dag_note(names),
            esc(T("th_typical_jobs")), self.jobs_html(jids, TOP_JOBS)))
    infm = {}
    for cid_agents in smap.values():
        for aid, e in cid_agents.items():
            if self.agents[aid]["category"] == INFECTION and e["ev"] == "est":
                infm.setdefault(aid, set()).update(j for j, ev in e["jobs"].items() if ev == "est")
    inf = sorted([self.agents[aid] for aid in infm], key=lambda a: a["name"]["en"])
    inf_line = ""
    if inf:
        jids = sorted({j for js in infm.values() for j in js}, key=lambda j: self.jobs[j]["name"]["en"])
        inf_line = '<p class="sub rf-inf">%s</p>' % self.sentence(self.inf_sentence, inf, jids)
    qs = '<ol class="rf-q">%s</ol>' % "".join("<li><span>%s</span></li>" % T("clin_q%d" % i) for i in (1, 2, 3))
    btn = '<p class="no-print rf-print"><button type="button" class="btn btn-ghost j2-print" hidden>%s</button></p>' % T("v2_print")
    hero = self.hero_ref(T("clin_h1"), T("clin_lede"), path, '<h2 class="vh">%s</h2>%s%s' % (T("clin_h_q"), qs, btn))
    table = ('<section class="w-sec rf-sec" id="table"><h2>%s</h2><table class="rf-tbl rf-clin"><thead><tr><th scope="col">%s</th>'
             '<th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>%s</tbody></table>%s<p class="sub rf-cap">%s</p></section>' % (
                 T("clin_h_table"), T("th_cancer"), T("th_est_agents"), T("th_typical_jobs"), "".join(rows), inf_line, T("clin_table_note")))
    two = ('<section class="w-sec rf-two" id="latency"><div><h2>%s</h2><p>%s</p></div><div id="referral"><h2>%s</h2><p>%s</p>'
           '<p class="sub">%s %s</p></div></section>' % (
               T("clin_h_latency"), T("clin_latency"), T("clin_h_refer"), T("clin_refer"), T("rec_intro"), T("clin_not_screening")))
    rec = self.wp["recognition"]
    secs = []
    for jur in JURS:
        r = rec.get(jur)
        body = (self.route_steps(r, 3) + '<p class="sub">%s %s</p>' % (T("last_checked"), esc(r["last_checked"] or ""))) if r else "<p>%s</p>" % T("pw_none")
        secs.append('<div class="jur-sec" data-jur="%s">%s</div>' % (jur, body))
    secs.append('<div class="jur-sec" data-jur="other">%s</div>' % self.jur_other())
    full = ('<p class="rf-go"><a href="patients.html">%s &rarr;</a></p>' % T("rf2_k_full")) if self.live("patients") else ""
    route = ('<section class="w-sec rf-sec jur-scope" id="route"><h2>%s</h2>%s%s%s</section>' % (
        T("rf2_k_h_route"), self.jur_switch2(), "".join(secs), full))
    body = table + two + route + self.cite_block(T("clin_h1"), path)
    return {"path": path, "title": T("clin_h1") + self.H["TITLE_SEP"].get(self.lang, " · ") + "EpiDetective", "desc": T("clin_lede"),
            "hero": hero, "body": body, "ld": None, "class": "w-clin2"}


# ---------- the patients page ----------
def pat_route(self):
    """The recognition route of each place: steps, deadlines, help; France in detail inside the EU."""
    T, esc = self.T, self.esc
    rec = self.wp["recognition"]
    secs = []
    for key, jurs in (("eu", ("eu", "fr")), ("us", ("us",)), ("cn", ("cn",))):
        body = []
        for jur in jurs:
            r = rec.get(jur)
            if not r:
                continue
            part = ["<h3>%s</h3>" % T("fr_detail")] if jur == "fr" else []
            if self.nm(r["summary"]):
                part.append('<details class="j2-ev rf-more"><summary>%s</summary><p>%s</p></details>' % (T("rf2_p_overview"), self.en_only(r["summary"])))
            if r["pathway"]:
                part.append('<h4>%s</h4>%s' % (T("pw_steps"), self.route_steps(r, len(r["pathway"]))))
            if r["time_limits"]:
                part.append('<h4>%s</h4><p class="sub">%s</p><ul class="rf-tl">%s</ul>' % (T("pw_deadlines"), T("pw_deadline_warn"), "".join(
                    "<li>%s %s</li>" % (self.en_only(t["text"]), self.cites([t["src"]]) if t.get("src") else "") for t in r["time_limits"])))
            if r.get("realities"):
                part.append('<details class="j2-ev rf-more"><summary>%s</summary><ul>%s</ul></details>' % (T("pw_realities"), "".join(
                    "<li>%s %s</li>" % (self.en_only(t["text"]), self.cites([t["src"]]) if t.get("src") else "") for t in r["realities"])))
            if r["programmes"]:
                part.append('<details class="j2-ev rf-more"><summary>%s</summary><p class="sub">%s</p><ul>%s</ul></details>' % (T("pw_programmes"), T("pw_amounts_note"), "".join(
                    "<li><b>%s</b>%s%s</li>" % (
                        (('<a href="%s" rel="noopener">%s</a>' % (esc(p["url"]), self.en_only(p["name"], memory=True))) if p.get("url") else self.en_only(p["name"], memory=True)),
                        (" &mdash; " + self.en_only(p["who"])) if self.nm(p["who"]) else "",
                        ('<br><span class="sub">%s</span>' % self.en_only({"en": p["covers"].get("en"), "zh": p["covers"].get("zh")})) if p["covers"].get("en") or p["covers"].get("zh") else "")
                    for p in r["programmes"])))
            if r["help"]:
                part.append('<details class="j2-ev rf-more"><summary>%s</summary><ul>%s</ul></details>' % (T("pw_help"), "".join(
                    '<li><a href="%s" rel="noopener">%s</a></li>' % (esc(h["url"]), esc(self.help_name(h))) if h.get("url") else "<li>%s</li>" % esc(self.help_name(h)) for h in r["help"])))
            if jur == "cn":
                part.append('<p class="sub">%s</p>' % T("help_cn_hotline"))
            part.append('<p class="sub">%s %s</p>' % (T("last_checked"), esc(r["last_checked"] or "")))
            body.append("".join(part))
        secs.append('<div class="jur-sec" data-jur="%s">%s</div>' % (key, "".join(body) or "<p>%s</p>" % T("pw_none")))
    secs.append('<div class="jur-sec" data-jur="other">%s</div>' % self.jur_other())
    return "".join(secs)


def help_name(self, h):
    """The name of a help line or body: its own name on Chinese pages, the English name (translated) elsewhere."""
    if self.lang == "zh":
        return h["name"]
    return self.tm(h.get("name_en") or h["name"])


def pat_tool(self):
    """The work-history list: a blank table to fill in by hand without JavaScript; with JavaScript the form and the list (work.js, ids pl-*)."""
    T, esc = self.T, self.esc
    blob = {}
    for j in self.wp["jobs"]:
        ags = []
        for l in sorted([l for l in j["links"] if l.get("concerns") != "children"], key=self.rank):
            a = self.agents[l["agent"]]
            ags.append([self.nm(a["name"]), self.d[self.H["GROUP_KEY"][a["group"]]] + " (" + self.H["group_code"](self.d, a["group"]) + ")",
                        self.agent_url(a) if self.live("agent") else ""])
        names = [j["name"].get("en"), j["name"].get("zh")] + j["synonyms"].get("en", []) + j["synonyms"].get("zh", []) + j["esco"]
        if self.native:
            names += [self.nm(j["name"])] + self.syn(j, keep=True)
        blob[j["id"]] = {"n": self.nm(j["name"]), "a": ags, "u": self.job_url(j["id"]), "s": sorted({x for x in names if x})}
    jobs_json = json.dumps(blob, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    strings = {k[3:]: self.T(k) for k in self.w if k.startswith("pl_")}
    str_json = json.dumps(strings, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    opts = "".join('<option value="%s"></option>' % esc(self.nm(j["name"])) for j in sorted(self.wp["jobs"], key=lambda j: self.nm(j["name"])))
    cols = (("pl_job", T("pl_job")), ("yrs", T("rf2_p_years")), ("pl_tasks", T("pl_tasks")), ("pl_products", T("pl_products")), ("pl_prot", T("pl_prot")))
    blank = ('<noscript><p>%s</p><table class="rf-tbl pl-blank"><caption>%s</caption><thead><tr>%s</tr></thead><tbody>%s</tbody></table></noscript>' % (
        T("rf2_p_nojs"), T("pat_print_title"), "".join('<th scope="col">%s</th>' % lab for _k, lab in cols),
        ('<tr class="rf-row">%s</tr>' % "".join('<td data-label="%s"></td>' % esc(lab) for _k, lab in cols)) * BLANK_ROWS))
    form = ('<form class="pl-form" id="pl-form" autocomplete="off" hidden>'
            '<div class="pl-row"><label for="pl-job">%s</label><input id="pl-job" name="job" list="pl-jobs" maxlength="120" required>'
            '<datalist id="pl-jobs">%s</datalist><p class="sub">%s</p></div>'
            '<div class="pl-row two"><div><label for="pl-from">%s</label><input id="pl-from" name="from" inputmode="numeric" maxlength="9" placeholder="1998"></div>'
            '<div><label for="pl-to">%s</label><input id="pl-to" name="to" maxlength="9" placeholder="2008"></div></div>'
            '<div class="pl-row"><label for="pl-tasks">%s</label><textarea id="pl-tasks" name="tasks" rows="2" maxlength="600"></textarea></div>'
            '<div class="pl-row"><label for="pl-products">%s</label><textarea id="pl-products" name="products" rows="2" maxlength="600"></textarea></div>'
            '<div class="pl-row"><label for="pl-prot">%s</label><textarea id="pl-prot" name="prot" rows="2" maxlength="600"></textarea></div>'
            '<p class="pl-submit"><button class="btn btn-solid" type="submit">%s</button></p></form>' % (
                T("pl_job"), opts, T("pl_job_hint"), T("pl_from"), T("pl_to"), T("pl_tasks"), T("pl_products"), T("pl_prot"), T("pl_add")))
    live = ('<div class="pl-live">%s<div id="pl-print"><div class="pl-head"><p class="ph-t">%s</p><p class="sub">%s</p></div><ol id="pl-items"></ol>'
            '<p id="pl-empty" class="sub">%s</p></div><div class="pl-actions"><button class="btn btn-solid" type="button" id="pl-printbtn">%s</button> '
            '<button class="btn btn-ghost" type="button" id="pl-clear">%s</button><label class="pl-keep"><input type="checkbox" id="pl-keep"> %s</label></div>'
            '<p class="privacy" id="pl-privacy">%s</p></div>' % (
                form, T("pat_print_title"), T("pat_print_sub"), T("pl_empty"), T("pl_print"), T("pl_clear"), T("pl_keep"), T("pat_privacy")))
    return ('<section class="w-sec rf-sec" id="list"><h2>%s</h2><div id="pl-app" data-lang="%s">%s%s</div>'
            '<script type="application/json" id="pl-jobs-data">%s</script><script type="application/json" id="pl-str">%s</script></section>' % (
                T("pat_h_tool"), self.lang, blank, live, jobs_json, str_json))


def patients_page2(self):
    self.depth, self.src_used = 1, []
    T = self.T
    path = "work/patients.html"
    lede = '%s %s' % (T("pat_lede"), T("rf2_p_cannot"))
    note = '<p class="sub rf-hero-note">%s %s</p>' % (T("pat_not4"), T("pat_not5"))
    steps = '<section class="w-sec rf-sec" id="steps"><h2>%s</h2><ol class="rf-q">%s</ol></section>' % (
        T("pat_h_steps"), "".join("<li><span>%s</span></li>" % T("pat_step%d" % i) for i in range(1, 6)))
    pathway = ('<section class="w-sec rf-sec jur-scope" id="pathway"><h2>%s</h2><p class="rf-lede-s">%s</p>%s%s</section>' % (
        T("pat_h_pathway"), T("pat_pathway_intro"), self.jur_switch2(), self.pat_route()))
    support = '<section class="w-sec rf-sec" id="support"><h2>%s</h2><p class="rf-lede-s">%s</p></section>' % (T("pat_h_support"), T("pat_support"))
    body = steps + self.pat_tool() + pathway + support + self.det("sources", T("h_sources"), "{{SRC}}", open_=False, count=0)
    body = body.replace("{{SRC}}", self.sources_html() + self.cite_block(T("pat_h1"), path)).replace(
        '<span class="n">%s</span>' % self.paren(0), '<span class="n">%s</span>' % self.paren(len(self.src_used)))
    return {"path": path, "title": T("pat_h1") + self.H["TITLE_SEP"].get(self.lang, " · ") + "EpiDetective", "desc": T("pat_lede"),
            "hero": self.hero_ref(T("pat_h1"), lede, path, note), "body": body, "ld": None, "class": "w-pat2"}


def attach(Site):
    for f in (hero_ref, site_map, jobs_html, route_steps, cancers_page2, inf_sentence, clinician_page2, pat_route, help_name, pat_tool, patients_page2):
        setattr(Site, f.__name__, f)
