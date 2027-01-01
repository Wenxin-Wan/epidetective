"""Second design of the Work and cancer pages: one answer, one picture, then the detail.

A job page opens with a plain answer and a body figure, then: what is in the work (one
table), task by task (what protects), the rules where the reader works, two short blocks
for clinicians and for people with cancer, how to read the page, sources.
The hub lists the jobs as a dot index: one mark per documented agent.

site_pages.py attaches these functions to Site and sends the jobs in NEW_JOBS (and the
hub) here; the other jobs keep the first renderer until the design is approved.
"""
import json
import os
import re

import body_figure as BF

NEW_JOBS = {"painter", "hairdresser", "electronics-assembly"}   # the prototype; every job uses this page now
GROUPS = ["1", "2A", "2B"]
HIER = ["eliminate_substitute", "engineering", "administrative", "ppe"]
JURS = ("eu", "us", "cn")
GKEY = {"1": "g1", "2A": "g2a", "2B": "g2b"}
KEEP_CAPS = ("Kaposi", "Hodgkin")
# the "(a blood cancer)" of a name, left out inside a sentence (build_workplace_data.BLOOD_GLOSS)
BLOOD_GLOSS = re.compile(r" \(a blood cancer\)|; a blood cancer(?=\))|（一种血液肿瘤）|；一种血液肿瘤(?=）)")


MASKY = re.compile(r"respirat|mask|RPE|breathing apparatus|air-fed|air supplied|filter", re.I)


# ---------- small helpers ----------
def short(self, a):
    """An agent's name without its bracketed gloss: 'Silica dust (quartz or cristobalite)' -> 'Silica dust',
    'Underground iron-ore (haematite) mining' -> 'Underground iron-ore mining'. A bracket that is part of a chemical
    name stays: 'Chromium(VI)', 'Bis(chloromethyl)ether', '双（氯甲基）醚（BCME）' -> '双（氯甲基）醚'."""
    return re.sub(r"\s+\([^()]*\)|\s*（[^（）]*）\s*$", "", self.nm(a["name"])).strip()


def andlist(self, names):
    names = [n for n in names if n]
    if len(names) < 2:
        return "".join(names)
    return self.T("list_last", a=self.sep().join(names[:-1]), b=names[-1])


def site_short(self, cid, sentence=False):
    """The short name of a cancer site, as on the figure; lower-case inside an English sentence."""
    s = BF.SITES.get(cid)
    if not s:
        n = self.nm(self.cancer_names.get(cid) or {"en": cid})
        return BLOOD_GLOSS.sub("", n) if sentence else n
    n = s[2] if self.lang == "zh" else self.tm(s[1])
    if sentence and self.lang != "zh" and not n.startswith(KEEP_CAPS):
        n = n[0].lower() + n[1:]
    return n


def site_label(self, site):
    """The short name of a cancer site (an entry of BF.SITES) for the figure, in the page's language. One that is
    too wide for the label column even in small type (a long translation) is shown in English."""
    if self.lang == "zh":
        return site[2]
    short = FIG_SHORT.get(self.lang, {}).get(site[1])
    n = self.mem.get(site[1]) if self.native and short else self.tm(site[1])
    if n and BF.fits(n, self.lang):
        return n
    if short and BF.fits(short, self.lang):
        return short
    if self.native:
        self.lose(site[1], "data")           # no name that fits: reported like any missing translation
    return site[1]


def site_names(self, cids):
    """Short names for a sentence, each said once: 'mouth and throat cancer' already covers mouth and throat."""
    if "Upper aerodigestive tract (combined)" in cids:
        cids = [c for c in cids if c not in ("Oral cavity", "Pharynx (all combined)", "Lip")]
    out = []
    for c in cids:
        n = self.site_short(c, True)
        if n not in out:
            out.append(n)
    for other, plain, mel in (("other skin cancer", "skin cancer", "melanoma"), ("其他皮肤癌", "皮肤癌", "黑色素瘤")):
        if other in out and mel not in out:
            out[out.index(other)] = plain      # 'other' only where melanoma is named too
    return out


def syn(self, j, n=None, keep=False):
    """The job's other names in the page's language: the first n, without the job's own name unless keep."""
    own = self.nm(j["name"]).lower()
    out = []
    for x in j["synonyms"].get("en", []) if self.native else j["synonyms"].get(self.lang) or []:
        if n is not None and len(out) >= n:
            break
        t = self.tm(x)
        if self.lang == "zh" and not keep and t in self.nm(j["name"]):      # a name already in the job's title
            continue
        if (keep or t.lower() != own) and t.lower() not in [o.lower() for o in out]:    # two English names can share one translation
            out.append(t)
    return out


def broad(self, anchor):
    """The one label of an anchor that carries several sites (BF.BROAD), in the page's language."""
    en, zh = BF.BROAD[anchor]
    if self.lang == "zh":
        return zh
    short = FIG_SHORT.get(self.lang, {}).get(en)
    n = self.mem.get(en) if self.native and short else self.tm(en)
    return n if n and (BF.fits(n, self.lang) or not short) else short


def is_job_row(m):
    return m["types"][0] == "iarc_occupation"


FIG_SHORT = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                                       "research", "workplace", "translations", "figure-labels.json"), encoding="utf-8"))
UNREAD = re.compile(r"not (reachable|verified|read)|unverified", re.I)
PREV_ZH = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                                      "research", "workplace", "prev-notes-zh.json"), encoding="utf-8"))


def prev_note(self, basis):
    """A 'how common' note; on Chinese pages the translation from prev-notes-zh.json where the data has none."""
    if self.lang == "zh" and not (isinstance(basis, dict) and basis.get("zh")):
        en = basis if isinstance(basis, str) else basis.get("en")
        if en in PREV_ZH:
            return self.esc(PREV_ZH[en])
    return self.en_only(basis, memory=True)


def narrow(j):
    """IARC rated a process or product inside this job, not the job as a whole (set by hand in answers.json)."""
    return bool((j.get("answer") or {}).get("narrow"))


def row_name(self, m):
    a = self.agents[m["agent"]]
    return self.T("v2_job_whole") if is_job_row(m) and not self.narrow_job else self.short(a)


def mid(self, name):
    """An agent's name inside a sentence: 'Asbestos' -> 'asbestos', '1,3-Butadiene' -> '1,3-butadiene',
    'ortho-Toluidine' -> 'ortho-toluidine'; 'HIV-1' and 'X-rays' stay. Not in Chinese."""
    if self.lang == "zh":
        return name
    if self.lang == "en":
        name = name.replace(" & ", " and ")
    m = re.match(r"(?:[\d,]+-|ortho-|meta-|para-)?", name)
    i = m.end()
    if len(name) > i + 1 and name[i].isupper() and name[i + 1].islower():
        return name[:i] + name[i].lower() + name[i + 1:]
    return name


def count_text(self, n, one, many, few=None):
    """A count with its noun: the key for 'one' (n = 1), 'many', and in Russian the three forms
    (1, 21 ... / 2-4, 22-24 ... / the rest), falling back to 'many' where a language has no such key."""
    if self.lang == "ru":
        if n % 10 == 1 and n % 100 != 11:
            k = one
        elif n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14):
            k = few
        else:
            k = many
    else:
        k = one if n == 1 else many
    if not k or k not in self.w:
        k = many
    return self.T(k, n=n)


def dot(self, a, past=False):
    return '<span class="mk %s%s"></span>' % (GKEY.get(a["group"], "g3"), " past" if past else "")


def grp_word(self, g):
    return self.d[self.H["GROUP_KEY"][g]]


# ---------- the answer ----------
def answer(self, j, own):
    """One or two plain sentences. A hand-written answer (research/workplace/answers.json) wins;
    otherwise a rule writes it from the confirmed links."""
    T = self.T
    job = [m for m in own if is_job_row(m)]
    rest = [m for m in own if not is_job_row(m)]
    n = len(rest)
    hand = (j.get("answer") or {}).get(self.lang)
    if hand:
        return hand.replace("{n}", str(n))
    name = lambda m: self.mid(self.short(self.agents[m["agent"]]))
    names = [name(m) for m in rest]
    shown = self.andlist(names) if n <= 4 else T("v2_ans_names_more", names=self.sep().join(names[:3]), n=n - 3)
    if job:
        m = job[0]
        g = self.agents[m["agent"]]["group"]
        sites = self.site_names(m["cancers"]["est"])
        est = self.andlist(sites)
        sus = self.andlist(self.site_names(m["cancers"]["sus"]))
        if g == "1" and 0 < len(sites) <= 3:      # the headline names the cancers
            out = T("v2_ans_job_g1_c", est=est) + " " + T("v2_ans_job_est_c")
        else:
            out = T("v2_ans_job_" + GKEY.get(g, "g2b"))
            if g == "1":
                out += " " + (T("v2_ans_job_est", est=est) if est else T("v2_ans_job_noest"))
            else:
                out += " " + (T("v2_ans_job_sus", sus=sus) if sus else T("v2_ans_job_nosus"))
        if g == "1" and sus:
            out += " " + T("v2_ans_job_alsosus", sus=sus)
        if n == 1:
            out += " " + T("v2_ans_plus_1", names=shown)
        elif n > 1:
            out += " " + T("v2_ans_plus_n", n=n, names=shown)
        return re.sub(r"(。(?:</b>)?) ", r"\1", out)      # no space between Chinese sentences
    if n:
        return self.answer_agents(rest, name)
    return T("v2_ans_none")


def answer_agents(self, rest, name):
    """The answer for a job IARC has not rated itself. The headline says what the work can involve (the agents of the
    strongest group, the most telling first); then the cancers, the weaker agents, and last whose rating this is."""
    T = self.T
    grp = lambda m: self.agents[m["agent"]]["group"]
    kind = lambda g: T("v2_w_" + GKEY.get(g, "g2b"))
    top = [m for m in rest if grp(m) == grp(rest[0])]
    low = [m for m in rest if grp(m) != grp(rest[0])]
    hits = {}
    for m in rest:
        for c in self.site_names(m["cancers"]["est"]):
            hits[c] = hits.get(c, 0) + 1
    sites = sorted(hits, key=lambda c: -hits[c])      # the cancer most agents share first; ties keep the order of the agents
    k, said = len(top), False
    if k == 1:
        said = grp(top[0]) == "1" and 0 < len(sites) <= 2
        head = (T("v2_ans_top_1_c", names=name(top[0]), sites=self.andlist(sites)) if said
                else T("v2_ans_top_1", names=name(top[0]), kind=kind(grp(top[0]))))
    elif k <= 3:
        head = T("v2_ans_top_%d" % k, names=self.andlist([name(m) for m in top]), kind=kind(grp(top[0])))
    else:
        head = T("v2_ans_top_n", names=self.sep().join(name(m) for m in top[:2]) if self.lang == "zh" else self.andlist([name(m) for m in top[:2]]), n=k, kind=kind(grp(top[0])))
    out = [head]
    if sites and not said:
        out.append(T("v2_ans_site_1" if len(sites) == 1 else "v2_ans_sites", sites=self.andlist(sites) if len(sites) <= 4
                     else T("v2_ans_names_more", names=self.sep().join(sites[:3]), n=len(sites) - 3)))
    for g in GROUPS:
        ms = [m for m in low if grp(m) == g]
        if ms:
            out.append(T("v2_ans_low_1" if len(ms) == 1 else "v2_ans_low_n", names=self.andlist([name(m) for m in ms]), kind=kind(g)))
    out.append(T("v2_ans_tail_1" if len(rest) == 1 else "v2_ans_tail_n"))
    return ("" if self.lang == "zh" else " ").join(out)


# ---------- the body figure ----------
def lead(j, m):
    """Is this the agent the hand-written answer is about ("lead" in answers.json)? Its suspected cancers are shown too."""
    return m["agent"] == (j.get("answer") or {}).get("lead")


def job_marks(self, j, own):
    """One mark per place on the body, with the strongest thing known about it: established for the job itself, then
    established for an agent, then suspected. Only what supports that level is named, so a label never mixes the two."""
    by = {}
    for m in own:
        isjob = is_job_row(m)
        label = self.T("v2_fig_job") if isjob and not self.narrow_job else self.short(self.agents[m["agent"]])
        for ev in ("est", "sus"):
            if ev == "sus" and not isjob and not lead(j, m):
                continue                      # suspected sites that come only through an agent are in the table
            cids = on_figure(m["agent"], m["cancers"][ev])
            if "Upper aerodigestive tract (combined)" in cids:      # it already covers mouth and throat
                cids = [c for c in cids if c not in ("Oral cavity", "Pharynx (all combined)", "Lip")]
            for cid in cids:
                site = BF.SITES.get(cid)
                if not site:
                    continue
                level = "job_sus" if ev == "sus" else "job_est" if isjob else "agent"
                e = by.setdefault(site[0], {}).setdefault(level, {"names": [], "from": []})
                for k, x in (("names", self.site_label(site)), ("from", label)):
                    if x not in e[k]:
                        e[k].append(x)
    room = BF.W - BF.LX - 6
    sep = self.sep()
    out = []
    for anchor, levels in by.items():
        level = min(levels, key=BF.RANK.get)
        names = levels[level]["names"]
        src = levels[level]["from"]
        if level == "job_est":
            src = src + [x for x in levels.get("agent", {}).get("from", []) if x not in src]
        pre = self.T("v2_fig_sus") if level == "job_sus" else ""
        lead_in = pre + self.colon() if pre else ""
        src = [self.mid(x) for x in src] if pre else src      # "Suspected: the job itself"
        for k in range(len(src), 0, -1):
            sub = lead_in + sep.join(src[:k]) + ((" +%d" % (len(src) - k)) if k < len(src) else "")
            if BF.text_width(sub, BF.F2, self.lang) <= room:
                break
        else:
            sub = pre or self.count_text(len(src), "v2_fig_n_1", "v2_fig_n", "v2_fig_n_few")
            if not BF.fits(sub, self.lang, BF.F2, room):
                sub = self.in_english(self.T, "v2_fig_n", n=len(src))
        out.append({"anchor": anchor, "level": level, "sub": sub, "names": BF.fit_names(anchor, names, self.lang, self.broad)})
    return out


def hero2(self, j, own, path):
    T, esc = self.T, self.esc
    name = self.jname(j)
    syn = [esc(s) for s in self.syn(j, 5)]
    marks = self.job_marks(j, own)
    fig = ""
    if marks:
        svg, order = BF.figure(marks, self.lang, T("v2_fig_title", job=self.nm(j["name"])))
        levels = {m["level"] for m in marks}
        legend = "".join('<li><span class="bfk bfk-%s"></span>%s</li>' % (k, T("v2_fig_k_" + k + ("_narrow" if self.narrow_job and k == "job_est" else "")))
                         for k in ("job_est", "job_sus", "agent") if k in levels)
        fig = ('<figure class="j2-fig" aria-labelledby="j2-fig-cap">%s<figcaption id="j2-fig-cap">'
               '<ul class="bf-key">%s</ul><p>%s</p></figcaption></figure>' % (svg, legend, T("v2_fig_cap")))
    top3 = self.top3_text(j)
    top = ('<div class="j2-top3"><h2>%s</h2><ol>%s</ol></div>' % (T("v2_top3_h"), "".join("<li>%s</li>" % esc(t) for t in top3))) if top3 else ""
    return ('<section class="tool-hero plain w-hero j2-hero"><div class="wrap">'
            '<div class="crumb"><a href="%s">EpiDetective</a> &middot; <a href="%s">%s</a></div>%s'
            '<div class="j2-grid%s"><div class="j2-say"><h1>%s</h1>%s%s<p class="j2-answer">%s</p></div>%s%s</div>'
            '<p class="j2-note">%s</p></div></section>' % (
                self.rr + "index.html", self.hub(), T("nav_work"), self.printhead(self.nm(j["name"]), path), "" if fig else " nofig", name,
                ('<p class="j2-syn">%s %s</p>' % (T("v2_also"), self.sep().join(syn))) if syn else "",
                self.draft_box(j), self.sentence(self.answer, j, own), fig, top, T("v2_note")))


def strip(self, tasks=True):
    """The four doors under the answer. A job whose page has no task section (no task carries an agent of its own
    and no protection dossier exists yet) sends its first door to the table of what is in the work."""
    T = self.T
    items = (("#by-task", "v2_r1"), ("#rules", "v2_r2"), ("#for-clinicians", "v2_r3"), ("#after-cancer", "v2_r4"))
    door = lambda h, k: (h, T(k + "_t"), T(k + "_d")) if tasks or h != "#by-task" else ("#in-this-work", T(k + "_t"), T("v2_h_in"))
    return ('<nav class="j2-strip" aria-labelledby="j2-strip-h"><p class="label" id="j2-strip-h">%s</p><ul>%s</ul></nav>' % (
        T("v2_strip_h"), "".join('<li><a href="%s"><b>%s</b><span>%s</span></a></li>' % door(h, k) for h, k in items)))


# ---------- 1. what is in this work ----------
def fold(title, body, n=None, cls=""):
    """Detail that most readers do not need at once: closed on screen, opened by work.js to print."""
    return '<details class="j2-fold%s"><summary>%s%s</summary><div class="j2-fold-b">%s</div></details>' % (
        cls, title, "" if n is None else ' <span class="n">%d</span>' % n, body)


# A link that only IARC's table by cancer site has, and that puts no mark on a figure: the chapter itself reports no
# association with dose (Vol. 100D, p. 126), and the owner decided on 1 January 2027 that it must not show lymphoma as established.
NOT_ON_FIGURE = {("X- and gamma-radiation", "Adult T-cell leukaemia/lymphoma")}


def on_figure(aid, cids):
    return [c for c in cids if (aid, c) not in NOT_ON_FIGURE]


def table_only(self, aid, cid):
    """Is this link in IARC's table by cancer site but not named in the evaluation text? It then carries a dagger."""
    return any(c["id"] == cid and c.get("table_only") for c in self.agents[aid]["cancers"])


def dag(self, aid, cid):
    return '<span class="c-dag">\u2020</span>' if self.table_only(aid, cid) else ""


def dag_note(self, html):
    """The line that explains the dagger, where the text above it has one."""
    return '<span class="c-note">\u2020 %s</span>' % self.T("table_only") if 'class="c-dag"' in html else ""


def cancers_cell(self, m):
    est = [self.cname(c) + self.dag(m["agent"], c) for c in m["cancers"]["est"]]
    sus = [self.cname(c) + self.dag(m["agent"], c) for c in m["cancers"]["sus"]]
    if self.lang == "zh":      # a short qualifier such as （所有类型） stays on one line
        est, sus = [re.sub("\uff08[^\uff09]{1,6}\uff09", lambda q: '<span class="nw">%s</span>' % q.group(0), n) for n in est], \
                   [re.sub("\uff08[^\uff09]{1,6}\uff09", lambda q: '<span class="nw">%s</span>' % q.group(0), n) for n in sus]
    out = []
    if est:
        out.append('<span class="c-est">%s</span>' % self.sep().join(est))
    if sus:
        out.append('<span class="c-sus"><span class="k">%s</span> %s</span>' % (self.T("v2_sus"), self.sep().join(sus)))
    out.append(self.dag_note("".join(out)))
    return "".join(out) or '<span class="sub">%s</span>' % self.T("no_cancer_site")


def agent_row(self, j, m):
    T, esc = self.T, self.esc
    a = self.agents[m["agent"]]
    kid = m.get("concerns") == "children"
    sites = set()
    for ev in ("est", "sus") if is_job_row(m) or lead(j, m) else ("est",):
        sites |= {BF.SITES[c][0] for c in on_figure(m["agent"], m["cancers"][ev]) if BF.SITES.get(c)}
    prods = []
    for p in m["products"]:
        p = esc(self.nm(p))
        if p not in prods:
            prods.append(p)
    ev = []
    if prods:
        ev.append('<p><span class="k">%s</span> %s</p>' % (T("products"), self.sep().join(prods)))
    ev.append('<p><span class="k">%s</span> %s</p>' % (T("v2_basis"), esc(T("tier_long_" + m["tier"].lower()))))
    for pv in m["prev"]:
        if pv["band"] != "not_quantified" and pv.get("basis"):
            ev.append('<p><span class="k">%s</span> %s %s</p>' % (T("th_common"), self.prev_note(pv["basis"]), self.cites([pv["src"]]) if pv.get("src") else ""))
    ev.append('<p><span class="k">%s</span> %s</p>' % (T("th_sources"), self.cites(m["src"])))
    grade = T("children_ev") if kid else '%s <span class="gc">%s</span>' % (self.grp_word(a["group"]), self.H["group_code"](self.d, a["group"]))
    return ('<tr class="j2-row%s" id="a-%s" data-sites="%s"><th scope="row">%s%s<span class="j2-g">%s</span></th>'
            '<td data-label="%s"><p>%s</p>%s<details class="j2-ev"><summary>%s</summary>%s</details></td>'
            '<td data-label="%s">%s</td></tr>' % (
                " j2-job" if is_job_row(m) else "", a["slug"], " ".join(sorted(sites)), self.dot(a),
                self.alink(a, esc(self.row_name(m))) + self.aka(a), grade,
                esc(T("v2_th_where")), esc(self.nm(m["how"])), ('<p class="j2-chips">%s</p>' % self.band_chip(m)) if self.band_chip(m) else "",
                T("v2_evidence"), "".join(ev), esc(T("v2_th_cancers")), self.cancers_cell(m)))


def in_work(self, j, own, kids):
    T, esc = self.T, self.esc
    now = [m for m in own if m["period"] != "mainly_past"]
    past = [m for m in own if m["period"] == "mainly_past"]
    body = ""
    for key, ms in (("v2_g_now", now), ("v2_g_past", past), ("v2_g_kids", kids)):
        if ms:
            body += '<tbody><tr class="j2-grp"><th colspan="3" scope="colgroup">%s</th></tr>%s</tbody>' % (T(key), "".join(self.agent_row(j, m) for m in ms))
    if not body:
        return '<section class="w-sec j2-sec" id="in-this-work"><h2>%s</h2><p class="w-placeholder">%s</p></section>' % (T("v2_h_in"), T("no_links"))
    gs = [g for g in GROUPS if any(self.agents[m["agent"]]["group"] == g for m in own)]
    legend = "".join('<li><span class="mk %s"></span>%s%s<span class="gc">%s</span></li>' % (GKEY[g], self.grp_word(g), "" if self.lang == "zh" else "&nbsp;", self.paren(self.H["group_code"](self.d, g))) for g in gs)
    legend += "<li>%s</li>" % T("v2_legend_c")
    notes = ""
    if j["iarc_notes"]:
        notes = fold(T("iarc_notes_h"), '<div class="j2-notes"><ul>%s</ul></div>' % "".join(
            ("<li><b>%s</b>（%s）%s %s</li>" if self.lang == "zh" else "<li><b>%s</b> (%s). %s %s</li>") % (
                self.en_only(x["evaluation"], memory=False), ("，" if self.lang == "zh" else ", ").join(([self.H["group_code"](self.d, x["group"])] if x.get("group") else []) + [self.en_only(x["volume"] or "", memory=False)]),
                esc(self.nm(x["note"])), self.cites(x["src"]))
            for x in j["iarc_notes"]), len(j["iarc_notes"]), " j2-fold-n")
    return ('<section class="w-sec j2-sec" id="in-this-work"><h2>%s</h2><ul class="j2-legend">%s</ul>'
            '<p class="j2-filter" hidden data-t="%s"><span></span> <button type="button" class="j2-all">%s</button></p>'
            '<table class="j2-tbl"><thead><tr><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th></tr></thead>%s</table>%s</section>' % (
                T("v2_h_in"), legend, esc(T("v2_filter")), T("v2_show_all"), T("th_agent"), T("v2_th_where"), T("v2_th_cancers"), body, notes))


# ---------- 2. task by task ----------
def pick_measures(pool, n):
    """Up to n of the (level, measure) pairs in pool, employer measures first: one from each level in turn."""
    by = {l: [x for lv, x in pool if lv == l] for l in HIER}
    out, depth = [], 0
    while len(out) < n and any(len(by[l]) > depth for l in HIER):
        for l in HIER:
            if len(by[l]) > depth and len(out) < n:
                out.append((l, by[l][depth]))
        depth += 1
    return sorted(out, key=lambda x: HIER.index(x[0]))


def meas_list(self, picked):
    return '<ul class="j2-meas">%s</ul>' % "".join(
        '<li><span class="lv lv-%s">%s</span> %s</li>' % (l, self.T("v2_lv_" + l), self.esc(self.nm(x))) for l, x in picked)


def task_see(self, j, m, tid):
    """'For asbestos, see sanding': a name in a sentence, so it goes through Site.sentence."""
    task = [t for t in j["tasks"] if t["id"] == tid][0]
    return self.T("v2_task_see", agent=self.esc(self.row_name(m)), href="#t-" + tid, task=self.esc(self.nm(task)))


def by_task(self, j, own, kids):
    """What protects, without saying the same thing five times: the measures that most tasks share
    come once, then each task opens to the measures that are its own."""
    T, esc = self.T, self.esc
    c = j["controls"] or {}
    items = {(it["for"].get("task") or ""): it for it in c.get("items") or []}
    pools = {}
    for tid, it in items.items():
        pools[tid] = [(l, x) for l in HIER for x in (it["hierarchy"] or {}).get(l) or []]
    count = {}
    for pool in pools.values():
        for key in {x["en"] for _l, x in pool}:
            count[key] = count.get(key, 0) + 1
    need = max(2, (len(pools) + 1) // 2)
    common, seen = [], set()
    if len(pools) > 1:
        for tid in [t["id"] for t in j["tasks"] if t["id"] in pools]:
            for l, x in pools[tid]:
                if count[x["en"]] >= need and x["en"] not in seen:
                    seen.add(x["en"])
                    common.append((l, x))
    common = pick_measures(common, 4)
    seen = {x["en"] for _l, x in common}
    rows = []
    names = {t["id"]: self.nm(t) for t in j["tasks"]}
    for t in j["tasks"]:
        ms = [m for m in own + kids if t["id"] in m["tasks"] and not is_job_row(m)]
        it = items.get(t["id"])
        if not ms and not it:
            continue
        tname = self.nm(t)
        tname = tname[0].upper() + tname[1:]
        meets = "".join('<span class="j2-chip">%s%s</span>' % (self.dot(self.agents[m["agent"]]), esc(self.row_name(m))) for m in ms)
        body = ""
        if it:
            pool = pools[t["id"]]
            picked = pick_measures([(l, x) for l, x in pool if x["en"] not in seen], 4)
            seen |= {x["en"] for _l, x in picked}
            if picked:
                body += self.meas_list(picked)
            if common and len(picked) < 4:
                body += '<p class="sub">%s</p>' % T("v2_task_same" if not picked else "v2_task_also")
            if len(pool) > len(picked):
                full = "".join("<h4>%s</h4><ul>%s</ul>" % (T("lvl_" + l), "".join("<li>%s</li>" % esc(self.nm(x)) for lv, x in pool if lv == l))
                               for l in HIER if any(lv == l for lv, _x in pool))
                body += '<details class="j2-ev"><summary>%s</summary>%s</details>' % (T("v2_all_measures", n=len(pool)), full)
        else:
            see = []
            for m in ms:
                for tid2, it2 in items.items():
                    if tid2 and m["agent"] in (it2["for"].get("agents") or []) and tid2 in names:
                        ref = self.sentence(self.task_see, j, m, tid2)
                        if ref not in see:
                            see.append(ref)
                        break
            body += '<p class="sub">%s%s</p>' % (T("v2_task_nomeasure"), (" " + " ".join(see)) if see else "")
        rows.append('<details class="j2-t" id="t-%s"><summary><span class="j2-tn">%s</span><span class="j2-tm">%s</span></summary><div class="j2-tb">%s</div></details>' % (
            t["id"], esc(tname), meets, body))
    if not rows:
        return ""
    head = ('<div class="j2-common"><h3>%s</h3>%s</div>' % (T("v2_common_h"), self.meas_list(common))) if common else ""
    extra = ""
    if c.get("subst"):
        extra += '<details class="j2-ev"><summary>%s</summary><ul>%s</ul></details>' % (T("lvl_examples"), "".join(
            "<li>%s %s</li>" % (esc(self.nm(x)), self.cites([x["src"]]) if x.get("src") else "") for x in c["subst"]))
    # a page that could not be opened when the research was done is not offered as further reading
    outs = [lo for lo in c.get("link_outs") or [] if not UNREAD.search(lo.get("title", ""))]
    if outs:
        extra += '<details class="j2-ev"><summary>%s</summary><ul class="linkouts">%s</ul></details>' % (T("v2_linkouts", n=len(outs)), "".join(
            '<li><a href="%s" rel="noopener">%s%s%s</a></li>' % ((esc(lo["url"]),) + self.linkout_text(lo)) for lo in outs))
    # the dust-mask note only where the measures involve masks or respirators (not for night work, radiation, sun or needles)
    mask = ('<p class="sub j2-mask">%s</p>' % T("mask_note")) if MASKY.search(json.dumps(c, ensure_ascii=False)) else ""
    return ('<section class="w-sec j2-sec" id="by-task"><h2>%s</h2><p class="j2-lede">%s</p>%s<p class="k j2-acc-h">%s</p><div class="j2-acc">%s</div>'
            '%s<div class="j2-more">%s</div></section>' % (
                T("v2_h_tasks"), T("protect_employer_first"), head, T("v2_acc_h"), "".join(rows), mask, extra))


# ---------- 3. rules where you work ----------
KIND = {"8-h TWA": "twa", "PEL-TWA": "twa", "REL-TWA": "twa", "PC-TWA": "twa", "STEL": "stel", "REL-STEL": "stel", "PC-STEL": "stel",
        "ceiling": "ceil", "REL-ceiling": "ceil", "peak": "peak", "biological limit value": "bio", "MAC": "mac"}


def sentences(self, text):
    """A legal paragraph as separate sentences (for a list): split at a full stop followed by a capital,
    or at the Chinese full stop."""
    if self.lang == "zh":
        parts = [p + "。" for p in text.strip().split("。") if p.strip()]
    else:
        parts = re.split(r"(?<=[a-z0-9)\]]\.)\s+(?=[A-Z])", text.strip())
    return [p.strip() for p in parts if p.strip()]


def jur_switch2(self):
    default = "cn" if self.lang == "zh" else "eu"      # the other pages open on the European Union
    radios = "".join('<label><input type="radio" name="jur" value="%s"%s><span>%s</span></label>' % (k, " checked" if k == default else "", self.T("jur_" + k))
                     for k in JURS + ("other",))
    return ('<div class="jur-switch" id="where" data-default="%s"><fieldset><legend>%s</legend>%s</fieldset><p class="sub jur-hint">%s</p></div>'
            % (default, self.T("jur_legend"), radios, self.T("v2_jur_hint")))


def src_short(self, e):
    """The law behind a limit, short enough for a table cell: 'Directive 2004/37/EC', '29 CFR 1910.1028 Benzene'."""
    full = re.sub(r"\s*\((?:version [^()]*?, )?Cellar cellar:[^()]*\)?", "", e.get("legal_title") or "").strip()
    t = re.split(r", | \((?!EU\))", full)[0].strip()
    if not t:
        return ""
    u = e.get("legal_url")
    t = self.en_only(t)
    return ('<a href="%s" rel="noopener" title="%s">%s</a>' % (self.esc(u), self.esc(full), t)) if u else t


def unit(self, u):
    """A unit as people write it: mg/m³, not mg/m3."""
    u = u or ""
    if "Pb/100 ml" in u:
        return self.T("v2_u_blood")
    if u in ("fibres/cm3", "fibers/cm3"):
        return self.T("v2_u_fibres")
    u = u.replace("ug/", "µg/").replace("m3", "m³")
    if self.lang == "ru":      # as the Russian text writes them: мг/м³, мкг/м³
        u = u.replace("mg/", "мг/").replace("µg/", "мкг/").replace("pg ", "пг ").replace("/m³", "/м³")
    return self.esc(u)


def decimal(self, t):
    """The decimal sign of the page's language: 0,5 in French, Spanish and Russian."""
    return t.replace(".", ",") if self.lang in ("fr", "es", "ru") else t


def plain_number(x):
    """A limit value as people write it: 0.00007, never 7e-05."""
    if isinstance(x, float):
        t = ("%.10f" % x).rstrip("0").rstrip(".")
        return t or "0"
    return str(x)


def lim_cell(self, a, jur):
    """One agent's limit: the first value of each legal status; the other values open in place."""
    T, esc = self.T, self.esc
    ents = a["limits"].get(jur, [])
    if not ents:
        return '<span class="sub">%s</span>' % T("v2_lim_unchecked")
    num = [e for e in ents if e["values"]]
    if not num:
        return '<span class="sub">%s</span>' % T("v2_lim_none")
    vals, more, seen = [], [], set()
    for x in num:
        for v in x["values"]:
            kind = T("v2_kind_" + KIND[v["kind"]]) if v["kind"] in KIND else esc(v["kind"] or "")
            status = T("v2_st_" + v["status"])
            frac = v.get("fraction")
            # a named fraction has its own string; any other is a label of the row ({en, zh}), which fr, es and ru take from the memory
            frac = (T("v2_fr_" + frac) if frac in ("inhalable", "respirable", "total") else self.en_only(frac, memory=True)) if frac else ""
            (more if v["status"] in seen else vals).append('<span class="lim-v"><b>%s %s</b> %s%s &middot; %s</span>' % (
                esc(self.decimal(plain_number(v["value"]))), self.unit(v["unit"]), kind, (("，" if self.lang == "zh" else ", ") + frac) if frac else "", status))
            seen.add(v["status"])
    src = self.src_short(num[0])
    # the other values of the same legal status open in place
    return ("".join(vals) + ('<span class="lim-s">%s</span>' % src if src else "")
            + ('<details class="lim-more"><summary>%s</summary>%s</details>' % (T("v2_more_values", n=len(more)), "".join(more)) if more else ""))


def rec_cell(self, a, jur):
    """Is this agent's cancer on the list: a flag, not the entry. The entry is on the agent's page."""
    T, esc = self.T, self.esc
    ents = self.rec_entries(a["id"], jur)
    if not ents:
        return '<span aria-hidden="true">&ndash;</span><span class="vh">%s</span>' % T("v2_nf")
    if jur == "fr":
        return "%s %s" % (T("v2_rec_tab"), ", ".join(
            ('<a href="%s" rel="noopener">%s</a>' % (esc(e["url"]), esc(e.get("tableau") or ""))) if e.get("url") else esc(e.get("tableau") or "") for e in ents))
    names = []
    for e in ents:
        c = e.get("cancer") or {}
        n = c.get(self.lang) or (self.tm(c["en"]) if self.native and not (c.get("en") or "Not specified").startswith("Not specified") else "")
        if not n or n.startswith("Not specified") or n.startswith("未"):
            continue
        if jur == "cn" and self.lang == "zh":
            cond = e.get("conditions") or {}
            extra = [x for x in ((T("v2_rec_exp") + cond["exposure_min"]) if cond.get("exposure_min") else "",
                                 (T("v2_rec_lat") + cond["latency_min"]) if cond.get("latency_min") else "") if x]
            n += ("（%s）" % "，".join(extra)) if extra else ""
        if n not in names:
            names.append(n)
    if jur == "eu":
        return T("v2_rec_listed") + ((self.H["COLON"].get(self.lang, ": ")) + esc(self.sep().join(names)) if 0 < len(names) <= 2
                                     else (" (%s)" % T("v2_rec_n", n=len(ents))) if len(names) > 2 else "")
    return esc(self.sep().join(names)) or T("v2_rec_listed")


REC_COLS = {"eu": ("eu", "fr"), "us": (), "cn": ("cn",)}
DUTIES = {"eu": 4, "us": 3, "cn": 5}


def rules_table(self, agent_ids, jur):
    T, esc = self.T, self.esc
    cols = REC_COLS[jur]
    head = '<th scope="col">%s</th><th scope="col">%s</th>%s' % (T("th_agent"), T("v2_th_limit"), "".join('<th scope="col">%s</th>' % T("v2_th_rec_" + c) for c in cols))
    rows = []
    for aid in agent_ids:
        a = self.agents[aid]
        rows.append('<tr><th scope="row">%s%s</th><td data-label="%s"><div class="rt-c">%s</div></td>%s</tr>' % (
            self.dot(a), self.alink(a, esc(self.short(a))), esc(T("v2_th_limit")), self.lim_cell(a, jur),
            "".join('<td data-label="%s"><div class="rt-c">%s</div></td>' % (esc(T("v2_th_rec_" + c)), self.rec_cell(a, c)) for c in cols)))
    notes = [T("limit_caption")]
    if jur == "us":
        notes += [T("limit_us_note"), T("rec_us_none") + " " + T("rec_note_us")]
    elif jur == "eu":
        notes += [T("rec_note_eu") + " " + T("v2_rec_fr_note"), T("v2_tbl_dash")]
    else:
        notes += [T("rec_note_cn"), T("v2_tbl_dash")]
    return fold(T("v2_h_table"), '<table class="j2-rt j2-rt%d"><thead><tr>%s</tr></thead><tbody>%s</tbody></table><ul class="j2-rn">%s</ul>' % (
        len(cols), head, "".join(rows), "".join("<li>%s</li>" % n for n in notes)), len(agent_ids))


def rules(self, j, own):
    T, esc = self.T, self.esc
    agent_ids = [m["agent"] for m in own if not is_job_row(m)]
    rights = (j["controls"] or {}).get("rights") or {}
    qs = ('<div class="j2-q"><h3>%s</h3><p>%s</p><ol class="w-q">%s</ol><p class="no-print"><button type="button" class="btn btn-ghost j2-print" hidden>%s</button></p></div>' % (
        T("h_questions"), T("q_intro"), "".join("<li>%s</li>" % T("q%d" % i) for i in range(1, 7)), T("v2_print")))
    secs = []
    for jur in JURS:
        r = rights.get(jur)
        duty = '<ol class="j2-law">%s</ol>' % "".join("<li>%s</li>" % T("v2_duty_%s_%d" % (jur, i)) for i in range(1, DUTIES[jur] + 1))
        if jur == "eu":
            duty += '<p class="sub">%s</p>' % T("v2_duty_note_eu")
        if r:
            duty += '<details class="j2-ev"><summary>%s</summary><p>%s</p></details>' % (T("v2_law_text"), esc(self.nm(r)))
        raise_ = fold(T("v2_h_raise"), '<div class="j2-raise"><p>%s</p></div>' % (T("retaliation_" + jur) + ((" " + T("help_cn_hotline")) if jur == "cn" else "")))
        body = '<div class="j2-duty"><div><h3>%s</h3>%s%s</div>%s</div>' % (T("v2_h_duties"), duty, raise_, qs)
        if agent_ids:
            body += self.rules_table(agent_ids, jur)
        secs.append('<div class="jur-sec" data-jur="%s">%s</div>' % (jur, body))
    secs.append('<div class="jur-sec" data-jur="other"><div class="j2-duty"><div>%s</div>%s</div></div>' % (self.jur_other(), qs))
    return '<section class="w-sec j2-sec jur-scope" id="rules"><h2>%s</h2>%s%s</section>' % (T("v2_h_rules"), self.jur_switch2(), "".join(secs))


# ---------- 4. two short blocks ----------
ZH_ORG_NOTES = {"France, link only": "法国，仅链接", "UK, good practice": "英国，良好实践", "UK, as good practice": "英国，良好实践",
                "UK": "英国", "via 中国政府网": "经中国政府网", "via eCFR": "经 eCFR", "OSHA text": "OSHA 文本",
                "European silica agreement": "欧洲二氧化硅协议", "S.T.O.P. campaign": "S.T.O.P. 宣传活动"}


def linkout_text(self, lo):
    """(organisation, colon, title) of an official-guidance link, each in the page's language. The title is marked with its own
    language where that is not the page's; in Chinese the glosses in the organisation name ('INRS (France, link only)') are
    written in Chinese and set in full-width brackets, 'link only' moves out of the title, and a French page is said to be in French."""
    esc = self.esc
    org, title = lo.get("org", ""), lo.get("title", "")
    if self.lang == "zh":
        m = re.match(r"^(.*?)\s*\((.*)\)$", org)
        note = ""
        if m:
            org, note = m.group(1), ZH_ORG_NOTES.get(m.group(2), m.group(2))
        t = re.sub(r"\s*\(link only(?:; French)?\)$", "", title)
        if t != title:
            title = t
            note = note if "仅链接" in note else (note + "，仅链接" if note else "仅链接")
        if lo.get("lang") == "fr":
            note = note + "，法语" if note else "法语"
        if note:
            org = "%s\uff08%s\uff09" % (org, note)
        if lo.get("lang") == "zh":
            title = re.sub(r"\s*\(", "\uff08", title).replace(")", "\uff09")
    lang = lo.get("lang") or "en"
    t = esc(title)
    if lang != self.lang and title:
        t = '<span lang="%s">%s</span>' % (lang, t)
    return esc(org), self.colon(), t


def two_blocks(self, j, own):
    T, esc = self.T, self.esc
    by = {}
    for m in own:
        for cid in m["cancers"]["est"]:
            by.setdefault(cid, []).append(esc(self.row_name(m)) + self.dag(m["agent"], cid))
    co = self.colon()
    clin = "".join("<li><b>%s</b>%s%s</li>" % (self.cname(cid), co, self.sep().join(ns)) for cid, ns in by.items())
    sus_rows = [m for m in own if is_job_row(m) or lead(j, m)]
    sus_job = [cid for m in sus_rows for cid in m["cancers"]["sus"]]
    if sus_job:
        clin += "<li><b>%s</b>%s%s (%s)</li>" % (self.sep().join(self.cname(c) for c in sus_job), co,
                                                 self.sep().join(esc(self.row_name(m)) for m in sus_rows if m["cancers"]["sus"]), T("v2_limited"))
    past = [esc(self.row_name(m)) for m in own if m["period"] == "mainly_past" and not is_job_row(m)]
    a = ('<article class="j2-block" id="for-clinicians"><h2>%s</h2><p>%s</p>%s%s</article>' % (
        T("v2_h_clin"), T("clin_latency"), fold(T("v2_clin_sites").rstrip(" \u00a0:\uff1a"), '<ul class="j2-sites">%s</ul>%s' % (clin, self.dag_note(clin)), clin.count("<li>")) if clin else "",
        ('<p class="j2-go"><a href="clinician.html">%s &rarr;</a></p>' % T("clin_h1")) if self.live("clinician") else ""))
    b = ('<article class="j2-block" id="after-cancer"><h2>%s</h2><p>%s</p>%s<p>%s</p>%s</article>' % (
        T("v2_h_after"), T("v2_after_1"), ('<p><span class="k">%s</span> %s</p>' % (T("v2_past_agents"), self.sep().join(past))) if past else "",
        T("past_doctor"), ('<p class="j2-go"><a href="patients.html">%s &rarr;</a></p>' % T("pat_h1")) if self.live("patients") else ""))
    return '<section class="w-sec j2-two">%s%s</section>' % (a, b)


def how_to_read(self, j):
    T = self.T
    lis = [T("v2_read_hazard"), "<b>%s</b> %s" % (self.d["lbl_sus"] + self.colon().rstrip(), T("def_suspected")), T("absence_1"), T("absence_2")]
    if j["agency_temp"]:
        lis.append(T("absence_agency"))
    lis += [T("scope_cancer_only"), T("personal_line") + " " + T("pat_not4")]
    return '<div class="j2-read">%s</div>' % self.det("read", T("v2_h_read"), "<ul>%s</ul>" % "".join("<li>%s</li>" % x for x in lis), open_=False)


# ---------- the job page ----------
def job_page_v2(self, j):
    self.depth, self.src_used = 1, []
    T = self.T
    path = "work/%s.html" % j["id"]
    self.narrow_job = narrow(j)
    own, kids = self.merged(j), self.merged(j, True)
    # rows for what IARC rated as work come first, the strongest classification leading
    rank = lambda m: GROUPS.index(self.agents[m["agent"]]["group"]) if self.agents[m["agent"]]["group"] in GROUPS else 9
    own = sorted([m for m in own if is_job_row(m)], key=rank) + [m for m in own if not is_job_row(m)]
    hero = self.hero2(j, own, path)
    # the sections are written in page order (each numbers its sources as it cites them); the doors come last
    # because the first one depends on whether the page has a task section
    in_work, by_task = self.in_work(j, own, kids), self.by_task(j, own, kids)
    out = [self.strip(bool(by_task)), in_work, by_task,
           self.rules(j, own), self.two_blocks(j, own), self.how_to_read(j),
           '<p class="print-src">%s %s</p>' % (T("print_full_sources"), self.esc(self.H["abs_url"](self.lang, path))),
           self.det("sources", T("h_sources"), "{{SRC}}", open_=False, count=0)]
    body = "".join(out)
    all_ids = [m["agent"] for m in own + kids]
    # the count and the list are known only now, after every citation was made
    src_html = self.sources_html(all_ids) + self.cite_block(self.nm(j["name"]) + " · " + T("nav_work"), path)
    body = body.replace("{{SRC}}", src_html).replace('<span class="n">%s</span>' % self.paren(0), '<span class="n">%s</span>' % self.paren(len(self.src_used)))
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": self.nm(j["name"]) + " · " + T("nav_work"),
          "url": self.H["abs_url"](self.lang, path), "inLanguage": self.lang, "datePublished": self.built, "isAccessibleForFree": True,
          "about": {"@type": "Occupation", "name": self.nm(j["name"]), "alternateName": self.syn(j, 6, keep=True),
                    "occupationalCategory": ["ISCO-08 " + c["code"] for c in j["isco"]]},
          "author": {"@id": self.H["PERSON_ID"]}}
    return {"path": path, "title": self.nm(j["name"]) + self.H["TITLE_SEP"].get(self.lang, " · ") + T("nav_work") + " · EpiDetective",
            "desc": T("job_desc_one" if len(own) == 1 else "job_desc", job=self.nm(j["name"]), n=len(own)), "hero": hero, "body": body, "ld": ld, "class": "w-job2"}


# ---------- the hub ----------
def job_marks_row(self, j):
    """The marks of one job in the index: a square if IARC rated the job itself, then one dot per agent."""
    own = self.merged(j)
    marks, words = [], []
    # a square only where IARC rated the job as a whole; a rated process inside the job is one more mark
    job = [m for m in own if is_job_row(m) and not narrow(j)]
    rest = [m for m in own if m not in job]
    if job:
        a = self.agents[job[0]["agent"]]
        marks.append('<span class="mk sq %s"></span>' % GKEY.get(a["group"], "g3"))
        words.append(self.T("v2_ix_job", g=self.grp_word(a["group"])))
    for m in rest[:10]:
        marks.append(self.dot(self.agents[m["agent"]], m["period"] == "mainly_past"))
    if len(rest) > 10:
        marks.append('<span class="mk-more">+%d</span>' % (len(rest) - 10))
    if rest:
        words.append(self.count_text(len(rest), "v2_ix_agents_1", "v2_ix_agents_n", "v2_ix_agents_few"))
    if not own:
        words.append(self.T("v2_ix_none"))
    return "".join(marks), self.sep().join(words)


def hub_page_v2(self):
    self.depth, self.src_used = 0, []
    T, esc = self.T, self.esc
    wp = self.wp
    secs = []
    for sec in wp["sectors"]:
        lis = []
        for jid in sec["jobs"]:
            j = self.jobs.get(jid)
            if not j or not (j["links"] or wp["meta"]["mode"] != "published"):
                continue
            marks, words = self.job_marks_row(j)
            lis.append('<li><a href="%s"><span class="ix-n">%s</span><span class="ix-m" aria-hidden="true">%s</span><span class="vh">%s</span><span class="ix-hint"></span></a></li>' % (
                self.job_url(jid), self.jname(j), marks, esc(words)))
        if lis:
            secs.append('<section class="ix-sec"><h2>%s</h2><ul>%s</ul></section>' % (esc(self.nm(sec["name"])), "".join(lis)))
    key = '<li class="ix-key-h">%s</li>' % T("v2_ixk_h") + "".join("<li>%s%s</li>" % (m, T(k)) for m, k in (
        ('<span class="mk g1"></span>', "v2_ixk_g1"), ('<span class="mk g2a"></span>', "v2_ixk_g2a"), ('<span class="mk g2b"></span>', "v2_ixk_g2b"),
        ('<span class="mk sq g1"></span><span class="mk sq g2a"></span><span class="mk sq g2b"></span>', "v2_ixk_job")))
    # the words of the answer to a cancer typed in the box (work.js draws it into #cx)
    cx = {"est": self.d["lbl_est"] + " · " + T("cx_sufficient"), "sus": self.d["lbl_sus"] + " · " + T("v2_limited"),
          "jobs": T("cx_jobs"), "jobs_one": T("cx_jobs_one"), "tasks": T("pl_tasks_l"), "products": T("products"), "note": T("cx_note"),
          "table": T("cx_table"), "more": T("cx_more"), "all": T("hub_more_cancers"), "cancers": T("cx_cancers"),
          "sep": {"zh": "\uff1b", "fr": "\u00a0; "}.get(self.lang, "; ")}     # between tasks, which carry commas of their own
    search = ('<div class="w-search ix-search" id="find" data-index="%sassets/workplace/search-%s.json" data-none="%s" data-agents="%s" data-count="%s" data-count-one="%s" data-cx="%s">'
              '<label class="vh" for="wsearch">%s</label><input class="search-input" id="wsearch" type="search" autocomplete="off" autocapitalize="off" spellcheck="false" '
              'aria-controls="jobs" placeholder="%s"><p class="search-try"><span class="label">%s</span> %s</p></div>' % (
                  self.sp, self.lang, esc(T("search_none")), esc(T("search_agents")), esc(T("v2_ix_count")), esc(T("v2_ix_count_one")),
                  esc(json.dumps(cx, ensure_ascii=False, separators=(",", ":"))),
                  T("search_label"), esc(T("search_placeholder")), T("search_try"),
                  " ".join('<button type="button" class="search-chip" data-q="%s">%s</button>' % (esc(T("search_ex%d" % i)), esc(T("search_ex%d" % i))) for i in (1, 2, 3, 4, 5))))
    # the clinician card and the patients page are not out yet: until then those two readers start from a job page
    doors = "".join('<li><a href="%s"><b>%s</b><span>%s</span></a></li>' % (h if ok else "#find", T("v2_r%d_t" % i), T("v2_h%d_d%s" % (i, "" if ok else "_jobs")))
                    for i, h, ok in ((1, "#find", True), (2, "#find", True), (3, "work/clinician.html", self.live("clinician")),
                                     (4, "work/patients.html", self.live("patients"))))
    frame = []
    for f, tkey in ((wp.get("framing_eu"), "framing_eu"), (wp.get("framing"), "framing")):
        if f:
            s_ = self.src_by_n[f["src"]]
            frame.append('%s <a href="%s" rel="noopener" aria-label="%s">%s</a>' % (T("v2_" + tkey, n=self.num(f["deaths"]), year=f.get("year", "")), esc(s_["url"]), esc(T("framing_src") + (" : " if self.lang == "fr" else ": ") + s_["citation"]), esc(T("framing_src"))))
    r9 = self.H["rec9"]
    code_url = self.sp + self.H["PREVENTION_PATH"] + ("" if self.lang == "en" else "?lang=" + self.lang)
    body = ('<section class="ix" id="jobs" aria-label="%s"><ul class="ix-key">%s</ul><p class="ix-status" role="status" aria-live="polite"></p><div class="cx" id="cx" aria-label="%s" hidden></div><div class="ix-cols">%s</div>'
            '<p class="sub">%s</p></section>'
            '<nav class="j2-strip hub-strip" aria-labelledby="hub-strip-h"><p class="label" id="hub-strip-h">%s</p><ul>%s</ul></nav>'
            '%s<details class="hub-about"><summary>%s</summary><div>%s<p><b>%s</b>%s%s <a href="%s">%s</a></p>'
            '<p><a href="work/method.html">%s</a></p><p><a href="%s">%s</a></p><p>%s</p></div></details>' % (
                esc(T("hub_h_jobs")), key, esc(T("cx_label")), "".join(secs), T("v2_note"), T("v2_strip_h"), doors,
                ('<p class="hub-more"><a href="work/agents.html">%s</a> &middot; <a href="work/cancers.html">%s</a></p>' % (
                    T("hub_more_agents"), T("hub_more_cancers"))) if self.live("agent") and self.live("cancers") else "",
                T("v2_hub_about"),
                ('<p>%s %s</p>' % (T("v2_frame_lead"), T("v2_frame_join").join(frame))) if frame else "",
                (T("hub_rec9", n=r9["number"]) if self.lang == "zh" else "%s %d." % (T("hub_rec9"), r9["number"])),
                "" if self.lang == "zh" else " ", esc(r9["title"][self.lang]), esc(code_url), T("hub_rec9_link"),
                T("hub_more_method"), esc(self.H["tool_link"]("chronic", None, None, self.lang)), T("hub_beyond"), T("personal_line")))
    return {"path": "work.html", "title": T("hub_title"), "desc": T("hub_desc"), "hero": "", "body": "", "ld": None, "class": "w-hub", "body_class": "w-hub2",
            "extra": {"WP_SEARCH": search, "WP_HUB_BODY": body}}


def check_all(site, wp, report=None):
    """Render the new job page for every job, not only the prototype ones, so that a figure whose labels
    collide or a missing string fails the build now and not at rollout. With `report` (a path), also write
    each job's answer and figure labels there, to be read by a person."""
    lines = []
    for j in wp["jobs"]:
        if not j["links"]:
            continue
        page = site.job_page_v2(j)
        if report:
            hero = page["hero"]
            ans = re.search(r'<p class="j2-answer">(.*?)</p>', hero, re.S)
            labels = re.findall(r'class="bf-t1[^"]*"[^>]*>([^<]*)<', hero)
            lines.append("%s | %s | %s\n    %s\n    figure: %s\n" % (
                site.lang, j["id"], site.nm(j["name"]), re.sub(r"<[^>]+>", "", ans.group(1)) if ans else "(no answer)", "; ".join(labels) or "(none)"))
    if report:
        with open(report, "a", encoding="utf-8") as fh:
            fh.write("".join(lines))


def alink(self, a, text):
    """The agent's name, linked to its page once the agent pages are out."""
    return '<a href="%s">%s</a>' % (self.agent_url(a), text) if self.live("agent") else text


def attach(Site):
    Site.narrow_job = False
    for f in (linkout_text, alink, mid, count_text, prev_note, short, andlist, site_short, site_label, syn, broad, task_see, site_names, row_name, dot, grp_word, answer, answer_agents, job_marks, hero2, strip, table_only, dag, dag_note, cancers_cell, agent_row, in_work,
              meas_list, by_task, sentences, src_short, unit, decimal, lim_cell, rec_cell, rules_table, jur_switch2, rules, two_blocks, how_to_read, job_page_v2, job_marks_row, hub_page_v2):
        setattr(Site, f.__name__, f)
