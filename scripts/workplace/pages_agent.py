"""The agent page and the agents index in the second design (same look as the job page and the hub).

An agent page opens with one plain answer and a body figure, then: where the agent is met at
work (one table of jobs), what it is, the rules where the reader works, how to read the page,
sources. The agents index is the hub's dot index with the 82 agents grouped by category.

Uses the helpers pages_v2.py attaches to Site (answer sentences, figure, limits, recognition);
site_pages.py calls attach(Site) and sends the agent pages and the index here.
"""
import json
import os
import re

import body_figure as BF
import pages_v2 as P

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    with open(os.path.join(HERE, "research", "workplace", "agent-answers.json"), encoding="utf-8") as fh:
        HAND = {k: v for k, v in json.load(fh).items() if not k.startswith("_")}
except (OSError, ValueError):
    HAND = {}
CATEGORIES = ["Occupational", "Environmental", "Radiation", "Infections", "Medical & pharmaceutical"]
BAND_RANK = {"most": 0, "some": 1, "few": 2}


def cat_key(cat):
    return "ag2_cat_" + re.sub(r"[^a-z]+", "_", cat.lower()).strip("_")


GLOSS = re.compile(r"\s+\([^()]*\)|\s*（[^（）]*）\s*$")


def ag_short(self, a):
    """The agent's name without its bracketed gloss ('Hepatitis B virus (long-term)' -> 'Hepatitis B virus'); a bracket
    that is part of a chemical name ('Bis(chloromethyl)ether') stays."""
    return GLOSS.sub("", self.nm(a["name"])).strip()


def job_count(a):
    return len({jl["job"] for jl in a["jobs"]})


# ---------- the rows: one per job that links to this agent ----------
def ag_rows(self, a):
    rows = []
    for jid in sorted({jl["job"] for jl in a["jobs"]}):
        j = self.jobs[jid]
        for kid in (False, True):
            rows += [(j, m, kid) for m in self.merged(j, kid) if m["agent"] == a["id"]]
    rows.sort(key=lambda r: (r[2], r[1]["period"] == "mainly_past", BAND_RANK.get(r[1]["band"], 3), r[0]["name"]["en"]))
    return rows


# ---------- the answer ----------
def ag_sites(self, cids):
    """Cancer sites for a sentence, each said once, lower-case in English."""
    out = []
    for n in self.site_names(cids):
        if not n.startswith(P.KEEP_CAPS):
            n = self.mid(n)
        out.append(self.esc(n))
    return self.andlist(out)


def ag_mid(self, name):
    """An agent's name inside a sentence: '1,1,1-Trichloroethane' -> '1,1,1-trichloroethane',
    'ortho-Toluidine' -> 'ortho-toluidine'; 'HIV-1', 'X-rays' and 'DDT' stay (not in Chinese)."""
    if self.lang == "zh":
        return name
    return re.sub(r"^((?:[\d,]+-|ortho-|meta-|para-)*)([A-Z])(?=[a-z])", lambda m: m.group(1) + m.group(2).lower(), name)


def ag_answer(self, a, rows):
    """One or two plain sentences written from the data, then the jobs. research/workplace/agent-answers.json can give
    the agent another name for the sentence ("name") or replace the sentences before the jobs ("head")."""
    T = self.T
    hand = HAND.get(a["slug"]) or {}
    est = [c["id"] for c in a["cancers"] if c["ev"] == "est"]
    said = set(self.site_names(est))
    # a site named as established is not named again as suspected (two kinds of leukaemia share one plain name)
    sus = [c["id"] for c in a["cancers"] if c["ev"] == "sus" and not set(self.site_names([c["id"]])) <= said]
    name = (hand.get("name") or {}).get(self.lang) or self.ag_mid(self.ag_short(a))
    name = self.esc(name)
    g = a["group"]
    code = self.H["group_code"](self.d, g)
    if (hand.get("head") or {}).get(self.lang):
        out = hand["head"][self.lang]
    elif g == "1" and est:
        out = T("ag2_ans_g1_est", name=name, sites=self.ag_sites(est))
        if sus:
            out += T("ag2_ans_sus", sites=self.ag_sites(sus))
    else:
        if self.lang == "zh" and g != "1" and name[:1].isascii() and name[:1].isalnum():
            name = " " + name
        out = T({"1": "ag2_ans_g1_none", "2A": "ag2_ans_g2a"}.get(g, "ag2_ans_g2b"), name=name, g=code)
        if sus:
            out += T("ag2_ans_points", sites=self.ag_sites(sus))
    seen, names = set(), []
    for j, _m, _kid in rows:
        if j["id"] not in seen:
            seen.add(j["id"])
            names.append(self.esc(self.mid(self.nm(j["name"]))))
    n = len(names)
    if n == 1:
        out += T("ag2_ans_jobs_1", names=names[0])
    elif n:
        out += T("ag2_ans_jobs_all" if n <= 3 else "ag2_ans_jobs_ex", n=n, names=T("ag2_jobs_join").join(names[:3]))
    return out


# ---------- the picture ----------
def ag_marks(self, a):
    by = {}
    for ev in ("est", "sus"):
        cids = P.on_figure(a["id"], [c["id"] for c in a["cancers"] if c["ev"] == ev])
        if "Upper aerodigestive tract (combined)" in cids:
            cids = [c for c in cids if c not in ("Oral cavity", "Pharynx (all combined)", "Lip")]
        for cid in cids:
            site = BF.SITES.get(cid)
            if not site:
                continue
            level = "job_est" if ev == "est" else "job_sus"
            e = by.get(site[0])
            if e is None:
                e = by[site[0]] = {"anchor": site[0], "names": [], "level": level, "sub": ""}
            elif BF.RANK[level] >= BF.RANK[e["level"]] and e["level"] != level:
                continue                      # a suspected site is not added to a mark that is established
            name = self.site_label(site)
            if name not in e["names"]:
                e["names"].append(name)
    for e in by.values():
        e["names"] = BF.fit_names(e["anchor"], e["names"], self.lang, self.broad)
    return list(by.values())


def ag_fig_title(self, a):
    return self.T("ag2_fig_title", agent=self.nm(a["name"]))


def ag_figure(self, a):
    marks = self.ag_marks(a)
    if not marks:
        return ""
    T = self.T
    svg, _order = BF.figure(marks, self.lang, self.sentence(self.ag_fig_title, a))
    levels = {m["level"] for m in marks}
    legend = "".join('<li><span class="bfk bfk-%s"></span>%s</li>' % (k, T("ag2_fig_k_" + k[4:])) for k in ("job_est", "job_sus") if k in levels)
    lists = ""
    said = set()
    for ev, key in (("est", "lbl_est"), ("sus", "lbl_sus")):
        # a site named as established is not named again as suspected (as in ag_answer)
        cids = [c["id"] for c in a["cancers"] if c["ev"] == ev and (a["id"], c["id"]) not in P.NOT_ON_FIGURE and not (ev == "sus" and set(self.site_names([c["id"]])) <= said)]
        if cids:
            lists += "<li>%s%s%s</li>" % (self.d[key], self.colon(), self.ag_sites(cids))
        if ev == "est":
            said = set(self.site_names(cids))
    return ('<figure class="j2-fig" aria-labelledby="j2-fig-cap">%s<figcaption id="j2-fig-cap"><ul class="bf-key">%s</ul></figcaption>'
            '<ul class="vh">%s</ul></figure>' % (svg, legend, lists))


# Group 1 for the work itself, but this agent's own link to cancer is only limited evidence
LIMITED = {"mother-working-as-a-painter"}


def ag_group_text(self, a, long=False):
    """The group as the page shows it: 'Group 1', or for an agent in LIMITED the evidence behind its link."""
    if a["slug"] in LIMITED:
        return self.T("ag2_grp_limited_long" if long else "ag2_grp_limited")
    return self.H["group_code"](self.d, a["group"])


def ag_table_only(self, a):
    """The cancers of this agent that only IARC's table by cancer site names."""
    names = [self.cname(c["id"]) for c in a["cancers"] if c.get("table_only")]
    return '<p class="c-note">%s</p>' % self.T("ag2_table_only", cancers=self.sep().join(names)) if names else ""


def ag_hero(self, a, rows, path):
    T, esc = self.T, self.esc
    fig = self.ag_figure(a)
    g = a["group"]
    return ('<section class="tool-hero plain w-hero j2-hero"><div class="wrap">'
            '<div class="crumb"><a href="%s">EpiDetective</a> &middot; <a href="%s">%s</a> &middot; <a href="%s">%s</a></div>%s'
            '<div class="j2-grid%s"><div class="j2-say"><p class="ag-eye">%s</p><h1>%s</h1>'
            '<p class="ag-grp"><span class="mk %s"></span><span class="gc">%s</span> &middot; <span class="gc">%s</span></p>%s'
            '<p class="j2-answer">%s</p>%s<p class="j2-note">%s</p></div>%s</div></div></section>' % (
                self.rr + "index.html", self.hub(), T("nav_work"), self.wurl("agents.html"), T("ag2_ix_list"),
                self.printhead(self.nm(a["name"]), path), "" if fig else " nofig", T("ag2_eyebrow"), self.aname(a),
                P.GKEY.get(g, "g3"), self.ag_group_text(a, True), esc(self.vol_year(a)), self.draft_box(),
                self.sentence(self.ag_answer, a, rows), self.ag_table_only(a), T("v2_note"), fig))


# ---------- 1. where it is met at work ----------
def ag_chips(self, m, kid):
    T = self.T
    out = []
    if kid:
        out.append('<span class="chip badge st-children">%s</span>' % T("for_children"))
    p = m["period"]
    if p in ("current", "past_and_current", "mainly_past"):
        out.append('<span class="chip p-%s">%s</span>' % (p, T({"current": "ag2_when_now", "past_and_current": "period_both", "mainly_past": "ag2_when_past"}[p])))
    return "".join(out) + self.band_chip(m)


def ag_row(self, j, m, kid):
    T, esc = self.T, self.esc
    ev = []
    prods = []
    for p in m["products"]:
        p = esc(self.nm(p))
        if p not in prods:
            prods.append(p)
    if prods:
        ev.append('<p><span class="k">%s</span> %s</p>' % (T("products"), self.sep().join(prods)))
    ev.append('<p><span class="k">%s</span> %s</p>' % (T("v2_basis"), esc(T("tier_long_" + m["tier"].lower()))))
    for pv in m["prev"]:
        if pv["band"] != "not_quantified" and pv.get("basis"):
            ev.append('<p><span class="k">%s</span> %s %s</p>' % (T("th_common"), self.prev_note(pv["basis"]), self.cites([pv["src"]]) if pv.get("src") else ""))
    ev.append('<p><span class="k">%s</span> %s</p>' % (T("th_sources"), self.cites(m["src"])))
    return ('<tr class="j2-row"><th scope="row"><a href="%s">%s</a></th>'
            '<td data-label="%s"><p>%s</p><details class="j2-ev"><summary>%s</summary>%s</details></td>'
            '<td data-label="%s"><p class="j2-chips ag-chips">%s</p></td></tr>' % (
                self.job_url(j["id"]), self.jname(j), esc(T("ag2_th_how")), esc(self.nm(m["how"])), T("v2_evidence"), "".join(ev),
                esc(T("ag2_th_when")), self.ag_chips(m, kid)))


def ag_at_work(self, a, rows):
    T = self.T
    groups = (("v2_g_now", [r for r in rows if not r[2] and r[1]["period"] != "mainly_past"]),
              ("v2_g_past", [r for r in rows if not r[2] and r[1]["period"] == "mainly_past"]),
              ("v2_g_kids", [r for r in rows if r[2]]))
    body = "".join('<tbody><tr class="j2-grp"><th colspan="3" scope="colgroup">%s</th></tr>%s</tbody>' % (T(k), "".join(self.ag_row(*r) for r in rs))
                   for k, rs in groups if rs)
    if not body:
        return ""
    return ('<section class="w-sec j2-sec" id="in-this-work"><h2>%s</h2><table class="j2-tbl"><thead><tr><th scope="col">%s</th><th scope="col">%s</th>'
            '<th scope="col">%s</th></tr></thead>%s</table></section>' % (T("ag2_h_at"), T("ag2_th_job"), T("ag2_th_how"), T("ag2_th_when"), body))


# ---------- 2. what it is ----------
def ag_what(self, a):
    T = self.T
    paras = ""
    for k, h in (("what", ""), ("found_in", "ag2_h_found")):
        txt = self.en_only({l: a["context"][l].get(k) for l in ("en", "zh")})
        if txt:
            paras += "<p>%s%s</p>" % (('<b>%s.</b> ' % T(h)) if h else "", txt)
    if not paras:
        return ""
    return '<section class="w-sec j2-sec ag-what" id="about"><h2>%s</h2>%s<p class="sub">%s</p></section>' % (T("ag2_h_what"), paras, T("from_explorer"))


# ---------- 3. rules where you work ----------
def ag_rules(self, a):
    T = self.T
    secs = []
    for jur in P.JURS:
        cells = [(T("v2_th_limit"), self.lim_cell(a, jur))] + [(T("v2_th_rec_" + c), self.rec_cell(a, c)) for c in P.REC_COLS[jur]]
        if not P.REC_COLS[jur]:
            cells.append((T("v2_h_rec"), T("rec_us_none") + " " + T("rec_note_us")))
        notes = [T("limit_caption")]
        if jur == "us":
            notes.append(T("limit_us_note"))
        elif jur == "eu":
            notes += [T("rec_note_eu") + " " + T("v2_rec_fr_note"), T("ag2_tbl_dash")]
        else:
            notes += [T("rec_note_cn"), T("ag2_tbl_dash")]
        dl = '<dl class="ag-rl">%s</dl>' % "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (k, v) for k, v in cells)
        secs.append('<div class="jur-sec" data-jur="%s">%s<ul class="j2-rn">%s</ul></div>' % (jur, dl, "".join("<li>%s</li>" % n for n in notes)))
    secs.append('<div class="jur-sec" data-jur="other">%s</div>' % self.jur_other())
    return '<section class="w-sec j2-sec jur-scope" id="rules"><h2>%s</h2>%s%s</section>' % (T("v2_h_rules"), self.jur_switch2(), "".join(secs))


# ---------- the page ----------
def agent_page_v2(self, a):
    self.depth, self.src_used = 2, []
    T, esc = self.T, self.esc
    path = "work/agent/%s.html" % a["slug"]
    rows = self.ag_rows(a)
    hero = self.ag_hero(a, rows, path)
    out = [self.ag_at_work(a, rows), self.ag_what(a), self.ag_rules(a), self.how_to_read({"agency_temp": None}),
           '<p class="w-explorer ag-explorer"><a class="btn btn-solid" href="%s">%s &rarr;</a></p>' % (
               esc(self.H["tool_link"]("cancer", "exposure", a["id"], self.lang)), T("open_explorer")),
           '<p class="print-src">%s %s</p>' % (T("print_full_sources"), esc(self.H["abs_url"](self.lang, path))),
           self.det("sources", T("h_sources"), "{{SRC}}", open_=False, count=0)]
    body = "".join(out)
    src_html = self.sources_html([a["id"]]) + self.cite_block(self.nm(a["name"]) + " · " + T("nav_work"), path)
    body = body.replace("{{SRC}}", src_html).replace('<span class="n">%s</span>' % self.paren(0), '<span class="n">%s</span>' % self.paren(len(self.src_used)))
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": self.nm(a["name"]) + " · " + T("nav_work"), "url": self.H["abs_url"](self.lang, path),
          "inLanguage": self.lang, "isAccessibleForFree": True, "author": {"@id": self.H["PERSON_ID"]}}
    return {"path": path, "title": self.nm(a["name"]) + self.H["TITLE_SEP"].get(self.lang, " · ") + T("nav_work") + " · EpiDetective",
            "desc": T("agent_desc", agent=self.nm(a["name"])), "hero": hero, "body": body, "ld": ld, "class": "w-agent", "body_class": "w-agent2 w-job2"}


# ---------- the index ----------
def agents_page_v2(self):
    self.depth, self.src_used = 1, []
    T, esc = self.T, self.esc
    secs = []
    for cat in CATEGORIES:
        ags = [a for a in self.wp["agents"] if a["category"] == cat]
        ags.sort(key=lambda a: (-job_count(a), a["name"]["en"].lower()))
        lis = []
        for a in ags:
            n = job_count(a)
            lis.append('<li><a href="agent/%s.html"><span class="ix-n">%s</span><span class="ag-r"><span class="ag-g"><span class="mk %s" aria-hidden="true"></span>'
                       '<span class="gc">%s</span></span><span class="ag-n">%s</span></span></a></li>' % (
                           a["slug"], self.aname(a) + self.aka(a), P.GKEY.get(a["group"], "g3"), self.ag_group_text(a),
                           T("ag2_ix_jobs_1") if n == 1 else T("ag2_ix_jobs_n", n=n)))
        if lis:
            secs.append('<section class="ix-sec"><h2>%s</h2><ul>%s</ul></section>' % (T(cat_key(cat)), "".join(lis)))
    key = "".join("<li>%s%s</li>" % (m, T(k)) for m, k in (('<span class="mk g1"></span>', "v2_ixk_g1"), ('<span class="mk g2a"></span>', "v2_ixk_g2a"),
                                                       ('<span class="mk g2b"></span>', "v2_ixk_g2b")))
    by_id = {a["slug"]: a for a in self.wp["agents"]}
    chips = [self.ag_short(by_id[i]) for i in ("asbestos", "benzene", "silica-dust", "diesel-engine-exhaust") if i in by_id]
    search = ('<div class="w-search ag-search" id="find" data-index="%sassets/workplace/search-%s.json" data-none="%s" data-count="%s" data-count-one="%s">'
              '<label class="vh" for="wsearch">%s</label><input class="search-input" id="wsearch" type="search" autocomplete="off" autocapitalize="off" spellcheck="false" '
              'aria-controls="agent-ix" placeholder="%s"><p class="search-try"><span class="label">%s</span> %s</p></div>' % (
                  self.sp, self.lang, esc(T("ag2_ix_none")), esc(T("ag2_ix_count")), esc(T("ag2_ix_count_one")), T("ag2_ix_label"), esc(T("ag2_ix_ph")), T("search_try"),
                  " ".join('<button type="button" class="search-chip" data-q="%s">%s</button>' % (esc(c), esc(c)) for c in chips)))
    hero = ('<section class="tool-hero plain w-hero w-hub-hero"><div class="wrap"><div class="crumb"><a href="%s">EpiDetective</a> &middot; <a href="%s">%s</a></div>'
            '<div class="hub-top"><div><h1>%s</h1><p class="def">%s</p>%s</div>%s</div></div></section>' % (
                self.rr + "index.html", self.hub(), T("nav_work"), T("ag2_ix_h1"), T("agent_def"), self.draft_box(), search))
    body = ('<section class="ix" id="agent-ix" aria-label="%s"><ul class="ix-key">%s</ul><p class="ix-status" role="status" aria-live="polite"></p>'
            '<div class="ix-cols">%s</div><p class="sub">%s</p></section>' % (esc(T("ag2_ix_list")), key, "".join(secs), T("v2_note")))
    return {"path": "work/agents.html", "title": T("ag2_ix_title"), "desc": T("ag2_ix_desc"), "hero": hero, "body": body, "ld": None,
            "class": "w-agents", "body_class": "w-hub w-hub2 w-agents2"}


def check_all(site, wp, report=None):
    """Render every agent page now, so a figure whose labels collide or a missing string fails the build here.
    With `report` (a path), append each agent's answer and figure labels, to be read by a person."""
    lines = []
    for a in wp["agents"]:
        page = site.agent_page_v2(a)
        if report:
            ans = re.search(r'<p class="j2-answer">(.*?)</p>', page["hero"], re.S)
            labels = re.findall(r'class="bf-t1[^"]*"[^>]*>([^<]*)<', page["hero"])
            lines.append("%s | agent:%s | %s\n    %s\n    figure: %s\n" % (
                site.lang, a["slug"], site.nm(a["name"]), re.sub(r"<[^>]+>", "", ans.group(1)) if ans else "(no answer)", "; ".join(labels) or "(none)"))
    site.agents_page_v2()
    if report:
        with open(report, "a", encoding="utf-8") as fh:
            fh.write("".join(lines))


def attach(Site):
    for f in (ag_short, ag_fig_title, ag_rows, ag_sites, ag_mid, ag_answer, ag_marks, ag_figure, ag_group_text, ag_table_only, ag_hero, ag_chips, ag_row, ag_at_work, ag_what, ag_rules, agent_page_v2, agents_page_v2):
        setattr(Site, f.__name__, f)
