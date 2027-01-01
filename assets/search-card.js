/* EpiDetective search page (search.html): one card that gathers what the site
   knows about a cancer, an agent, a job, a risk factor or a chronic disease,
   and the other matches under it.
     ?q=<words>            the best match gets the card
     ?q=<name>&k=<t>:<id>  that entry gets the card (links from the search box)
     ?k=<t>:<id>           the same, in another language (the language switch)
   A card opens with its facts, then the network of its links (assets/search-net.js), then the lists.
   Data: assets/search/<lang>.json (the index, through window.EpiSearch from
   assets/search.js) and assets/search/cards-<lang>.json (the evidence; see
   scripts/build_search_index.py build_cards). Strings: the JSON in
   #sc-strings, written by build_site.py from the sc_* keys of i18n. */
(function () {
  'use strict';
  var root = document.querySelector('[data-sc]');
  if (!root || !window.EpiSearch) return;
  var S = {};
  try { S = JSON.parse(document.getElementById('sc-strings').textContent); } catch (e) { return; }
  var ES = window.EpiSearch, lang = root.getAttribute('data-lang') || 'en',
      base = root.getAttribute('data-index') || '/assets/search/',
      tools = root.getAttribute('data-tools') || 'https://tools.epidetective.com',
      card = root.getAttribute('data-card') || '/search.html',
      out = root.querySelector('.sc-out'), msg = root.querySelector('.sc-msg'),
      site = lang === 'en' ? '/' : '/' + lang + '/';
  var GKEY = {'1': 'g1', '2A': 'g2a', '2B': 'g2b', '3': 'g3'};
  var GRADE = ['strong', 'moderate', 'suggestive', 'weak', 'conflicting'];
  var LEVEL = {suf: 3, str: 3, lim: 2, mod: 2, mix: 2, wk: 1, ina: 1, na: 0};
  var D, IDX;                                        /* cards data, prepared index */

  function T(k, o) {
    var s = S[k] || '';
    return o ? s.replace(/\{(\w+)\}/g, function (m, x) { return o.hasOwnProperty(x) ? o[x] : m; }) : s;
  }
  /* the string for one, where the language has one ("1 agent", "2 agents") */
  function T1(k, n, o) { return T(n === 1 && S[k + '1'] ? k + '1' : k, o); }
  function el(tag, cls, txt) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (txt != null && txt !== '') e.textContent = txt;
    return e;
  }
  function add(p) { for (var i = 1; i < arguments.length; i++) if (arguments[i]) p.appendChild(arguments[i]); return p; }
  function link(href, txt, cls) { var a = el('a', cls, txt); a.href = href; return a; }
  function sw(cls) { var s = el('span', 'sw ' + cls); s.setAttribute('aria-hidden', 'true'); return s; }
  function grp(g) { return T('lbl_grp', {g: g}) + ' · ' + T('lbl_' + GKEY[g]); }
  function to(t, id, name) { return ES.cardHref(card, [t, id, name]); }
  function tool(kind, t, id) { return tools + '/' + kind + '/' + t + '/' + ES.enc(id) + '?lang=' + lang; }
  function byName(tab) { return function (a, b) { return tab[a][0].localeCompare(tab[b][0], lang); }; }
  function uniq(a) { return a.filter(function (x, i) { return a.indexOf(x) === i; }); }

  /* ---------- pieces ---------- */
  function head(kind, meta, name) {
    var h = el('header', 'sc-head');
    var k = el('p', 'sc-kind label');
    k.appendChild(document.createTextNode(kind));
    meta.forEach(function (m) {
      if (!m) return;
      var s = el('span', 'sc-kind-m');
      if (m.sw) s.appendChild(sw(m.sw));
      s.appendChild(document.createTextNode(m.t));
      k.appendChild(s);
    });
    var h2 = el('h2', 'sc-h', name);
    h2.id = 'sc-title';
    h2.tabIndex = -1;
    return add(h, k, h2);
  }
  function section(title, note) {
    var s = el('section', 'sc-sec');
    s.appendChild(el('h3', 'sc-h3', title));
    if (note) s.appendChild(el('p', 'sc-note', note));
    return s;
  }
  /* chips that open another card; past `keep` the rest fold under "Show all" */
  function chips(list, keep) {
    var wrap = el('div', 'sc-chips'), more;
    list.forEach(function (c, i) {
      var a = link(c.href, '', 'sc-chip' + (c.weak ? ' is-sus' : ''));
      if (c.sw) a.appendChild(sw(c.sw));
      a.appendChild(document.createTextNode(c.t));
      if (c.m) a.appendChild(el('span', 'sc-chip-m', c.m));
      if (keep && i >= keep) {
        if (!more) {
          more = el('details', 'sc-more');
          more.appendChild(el('summary', '', T('sc_show_all', {n: list.length})));
        }
        more.appendChild(a);
      } else wrap.appendChild(a);
    });
    if (more) wrap.appendChild(more);
    return wrap;
  }
  /* bars: rows of [label, established, suspected], one scale for all rows */
  function bars(rows, caption) {
    var max = 1, fig = el('figure', 'sc-bars'), tbl = el('div', 'sc-bars-rows');
    rows.forEach(function (r) { max = Math.max(max, r[1] + r[2]); });
    rows.forEach(function (r) {
      var row = el('div', 'sc-bar'), track = el('span', 'sc-bar-t');
      row.appendChild(el('span', 'sc-bar-l', r[0]));
      [[r[1], 'is-est'], [r[2], 'is-sus']].forEach(function (p) {
        if (!p[0]) return;
        var seg = el('span', 'sc-bar-s ' + p[1]);
        seg.style.width = (100 * p[0] / max) + '%';
        track.appendChild(seg);
      });
      track.setAttribute('aria-hidden', 'true');
      row.appendChild(track);
      var n = el('span', 'sc-bar-n', String(r[1] + r[2]));
      n.title = T('lbl_est') + ': ' + r[1] + ', ' + T('lbl_sus') + ': ' + r[2];
      row.appendChild(n);
      row.setAttribute('aria-label', r[0] + ': ' + T('lbl_est') + ' ' + r[1] + ', ' + T('lbl_sus') + ' ' + r[2]);
      row.setAttribute('role', 'listitem');
      tbl.appendChild(row);
    });
    tbl.setAttribute('role', 'list');
    var key = el('p', 'sc-key');
    add(key, add(el('span'), el('i', 'sc-key-s is-est'), document.createTextNode(T('lbl_est'))),
             add(el('span'), el('i', 'sc-key-s is-sus'), document.createTextNode(T('lbl_sus'))));
    return add(fig, el('figcaption', 'sc-cap', caption), tbl, key);
  }
  /* forest plot of the chronic tool's links: rows {t, href, rr, lo, hi, g, harm} on one log scale. `bare`: no caption and
     no key, for the second plot of a card */
  function forest(rows, bare) {
    var LO = 0.25, HI = 4, W = 100, off = false;
    function x(v) { v = Math.min(HI, Math.max(LO, v)); return W * (Math.log(v) - Math.log(LO)) / (Math.log(HI) - Math.log(LO)); }
    var fig = el('figure', 'sc-forest'), list = el('div', 'sc-fp-rows');
    list.setAttribute('role', 'list');
    var axis = el('div', 'sc-fp sc-fp-axis');
    axis.setAttribute('aria-hidden', 'true');
    axis.appendChild(el('span', 'sc-fp-l'));
    var ax = el('span', 'sc-fp-t');
    [0.25, 0.5, 1, 2, 4].forEach(function (v) {
      var tk = el('span', 'sc-fp-tick', String(v).replace('.', S.sc_decimal || '.'));
      tk.style.left = x(v) + '%';
      ax.appendChild(tk);
    });
    axis.appendChild(ax);
    axis.appendChild(el('span', 'sc-fp-v'));
    rows.forEach(function (r) {
      var row = el('div', 'sc-fp'), t = el('span', 'sc-fp-t'), v = el('span', 'sc-fp-v');
      row.setAttribute('role', 'listitem');
      var l = el('span', 'sc-fp-l');
      l.appendChild(link(r.href, r.t));
      row.appendChild(l);
      t.appendChild(el('span', 'sc-fp-one')).style.left = x(1) + '%';
      if (r.rr != null) {
        if (r.lo != null && r.hi != null) {
          var ci = el('span', 'sc-fp-ci ' + GRADE[r.g]);
          ci.style.left = x(r.lo) + '%';
          ci.style.width = Math.max(0.6, x(r.hi) - x(r.lo)) + '%';
          t.appendChild(ci);
        }
        [[r.lo, r.rr, LO, 'is-lo'], [r.hi, r.rr, HI, 'is-hi']].forEach(function (e) {      /* the interval or the estimate runs off the scale */
          var v = e[0] == null ? e[1] : e[0];
          if (e[3] === 'is-lo' ? v >= LO : v <= HI) return;
          t.appendChild(el('span', 'sc-fp-off ' + e[3] + ' ' + GRADE[r.g]));
          off = true;
        });
        if (r.rr >= LO && r.rr <= HI) t.appendChild(el('span', 'sc-fp-dot ' + GRADE[r.g])).style.left = x(r.rr) + '%';
      }
      t.setAttribute('aria-hidden', 'true');
      row.appendChild(t);
      var num = r.rr == null ? '' : fmt(r.rr) + (r.lo != null && r.hi != null ? ' (' + fmt(r.lo) + '–' + fmt(r.hi) + ')' : '');
      v.appendChild(sw(GRADE[r.g]));
      v.appendChild(document.createTextNode(T('lbl_' + GRADE[r.g]) + (num ? ' · ' + num : '')));
      row.appendChild(v);
      list.appendChild(row);
    });
    if (bare) return add(fig, off ? el('figcaption', 'sc-cap', T('sc_fp_off')) : null, axis, list);
    var key = el('p', 'sc-key');
    GRADE.forEach(function (g) { add(key, add(el('span'), sw(g), document.createTextNode(T('lbl_' + g)))); });
    return add(fig, el('figcaption', 'sc-cap', [T('sc_fp_cap'), T('sc_fp_obs'), off ? T('sc_fp_off') : ''].filter(Boolean).join(lang === 'zh' ? '' : ' ')), axis, list, key);
  }
  function fmt(v) { return (Math.round(v * 100) / 100).toFixed(2).replace('.', S.sc_decimal || '.'); }
  function actions(list) {
    var p = el('p', 'sc-acts inst-actions');
    list.forEach(function (a) { if (a) p.appendChild(link(a[0], a[1], 'btn ' + (a[2] || 'btn-solid'))); });
    return p;
  }

  /* the opening of a card: the words on the left, one small chart on the right */
  function intro(words, chart) {
    var d = el('div', 'sc-intro' + (chart ? '' : ' is-plain')), l = el('div', 'sc-intro-w');
    words.forEach(function (w) { if (w) l.appendChild(w); });
    return add(d, l, chart);
  }
  /* the sample line of a kind of link, as the network draws it */
  function swl(cls) { var s = el('span', 'swl ' + cls); s.setAttribute('aria-hidden', 'true'); return s; }
  /* the network under the opening (assets/search-net.js) */
  function net(t, id) {
    return window.EpiNet ? window.EpiNet({D: D, T: T, T1: T1, el: el, sw: sw, swl: swl, grp: grp, fmt: fmt, to: to, says: says, sum: sum, lang: lang, GRADE: GRADE, GKEY: GKEY}, t, id) : null;
  }
  function cols() { var d = el('div', 'sc-cols'); for (var i = 0; i < arguments.length; i++) if (arguments[i]) d.appendChild(arguments[i]); return d.children.length ? d : null; }

  /* ---------- what the data say about one entry ---------- */
  /* its links in one sentence: the card opens with it, the network shows it for every dot */
  function sum(t, id) {
    if (t === 'r') return updown('sc_r', chronicRows(0, 'D')(id));
    if (t === 'd') return updown('sc_d', chronicRows(1, 'R')(id));
    var ls = t === 'c' ? linksOfC(id) : linksOfE(id), s = ls.filter(function (l) { return l[2]; }).length, l = ls.length - s, k = t === 'c' ? 'sc_c_sum' : 'sc_e_sum';
    return T1(l ? (s ? k : k + '_l') : k + '_s', ls.length, {n: ls.length, s: s, l: l});
  }
  function linksOfE(slug) { return D.L.filter(function (l) { return l[0] === slug; }); }
  function linksOfC(slug) { return D.L.filter(function (l) { return l[1] === slug; }); }
  function jobsOfE(slug) {
    return Object.keys(D.J).filter(function (j) {
      return D.J[j][3] === slug || D.J[j][4].some(function (r) { return r[0] === slug; });
    }).sort(byName(D.J));
  }
  function crossOfR(rid) { return Object.keys(D.E).filter(function (e) { return D.E[e][8].indexOf(rid) >= 0; }); }
  function eChip(slug, weak, unv) {
    var e = D.E[slug];
    return {t: e[0], href: to('e', slug, e[0]), sw: GKEY[e[1]], weak: weak, m: unv ? T('sc_unverified') : ''};
  }
  function cChip(slug, weak, unv) { var c = D.C[slug]; return {t: c[0], href: to('c', slug, c[0]), m: c[1] + (unv ? ' \u00b7 ' + T('sc_unverified') : ''), weak: weak}; }
  function unver(e, c) { return D.L.some(function (l) { return l[0] === e && l[1] === c && l[3]; }); }
  function jChip(id) { var j = D.J[id]; return {t: j[0], href: to('j', id, j[0]), m: j[1]}; }
  function orderE(a, b) { return '1 2A2B3 '.indexOf(D.E[a][1]) - '1 2A2B3 '.indexOf(D.E[b][1]) || D.E[a][0].localeCompare(D.E[b][0], lang); }
  function orderC(a, b) { return D.C[a][1].localeCompare(D.C[b][1], lang) || D.C[a][0].localeCompare(D.C[b][0], lang); }

  function cardC(slug) {
    var c = D.C[slug], ls = linksOfC(slug), est = [], sus = [], cat = {}, art = el('article', 'sc-card');
    ls.forEach(function (l) {
      (l[2] ? est : sus).push(l[0]);
      var k = D.E[l[0]][2];
      cat[k] = cat[k] || [k, 0, 0];
      cat[k][l[2] ? 1 : 2]++;
    });
    function byCat(a, b) { return D.E[a][9] - D.E[b][9] || orderE(a, b); }
    est.sort(byCat); sus.sort(byCat);
    var rows = Object.keys(cat).map(function (k) { return cat[k]; })
      .sort(function (a, b) { return (b[1] + b[2]) - (a[1] + a[2]) || b[1] - a[1]; });
    add(art, intro([head(T('sc_kind_c'), [{t: c[1]}], c[0]), el('p', 'sc-sum', sum('c', slug))], rows.length ? bars(rows, T('sc_c_chart')) : null),
        net('c', slug),
        cols(est.length ? add(section(T('lbl_est'), T('lbl_est_says')), chips(est.map(function (e) { return eChip(e); }), 16)) : null,
             sus.length ? add(section(T('lbl_sus'), T('lbl_sus_says')), chips(sus.map(function (e) { return eChip(e, 1, unver(e, slug)); }), 16)) : null),
        c[2].length ? add(section(T('sc_c_jobs'), T('sc_c_jobs_note')), chips(c[2].slice().sort(byName(D.J)).map(jChip), 12)) : null);
    art.appendChild(actions([[tool('cancer', 'c', slug), T('sc_open_cancer')],
                             c[2].length ? [site + 'work/cancers.html', T('sc_open_work_cancers'), 'btn-ghost'] : null]));
    return art;
  }

  function cardE(slug) {
    var e = D.E[slug], ls = linksOfE(slug), art = el('article', 'sc-card'), jobs = jobsOfE(slug);
    var est = ls.filter(function (l) { return l[2]; }).map(function (l) { return l[1]; }).sort(orderC);
    var sus = ls.filter(function (l) { return !l[2]; }).map(function (l) { return l[1]; }).sort(orderC);
    /* the three evidence streams IARC weighs */
    var st = section(T('sc_e_streams')), ul = el('ul', 'sc-streams');
    [['sc_st_h', e[4][0]], ['sc_st_a', e[4][1]], ['sc_st_m', e[4][2]]].forEach(function (s) {
      var li = el('li', 'sc-st'), m = el('span', 'sc-st-m'), n = LEVEL[s[1]] || 0;
      m.setAttribute('aria-hidden', 'true');
      for (var i = 1; i <= 3; i++) m.appendChild(el('i', i <= n ? 'on l' + n : ''));
      add(li, el('span', 'sc-st-l', T(s[0])), m, el('span', 'sc-st-v', T('sc_lv_' + s[1])));
      ul.appendChild(li);
    });
    add(st, ul, el('p', 'sc-note', T('sc_e_streams_note')));
    add(art, intro([head(T('sc_kind_e'), [{t: grp(e[1]), sw: GKEY[e[1]]}, {t: e[2]}], e[0]), el('p', 'sc-sum', T('lbl_' + GKEY[e[1]] + '_says')),
                    e[3] ? el('p', 'sc-lede', e[3]) : null], st),
        net('e', slug));
    var cs = section(T('sc_e_cancers'), ls.length ? sum('e', slug) : ''), js = null, ch = null;
    if (est.length) add(cs, el('p', 'sc-sub', T('lbl_est')), chips(est.map(function (c) { return cChip(c); })));
    if (sus.length) add(cs, el('p', 'sc-sub', T('lbl_sus')), chips(sus.map(function (c) { return cChip(c, 1, unver(slug, c)); })));
    if (jobs.length) js = add(section(T('sc_e_jobs'), T('sc_e_jobs_note')), chips(jobs.map(jChip), 12));
    if (e[8].length) {
      ch = section(T('sc_e_chronic'), T('sc_e_chronic_note'));
      ch.appendChild(chips(e[8].map(function (r) {
        var n = D.K.filter(function (k) { return k[0] === r && !k[7]; }).length;
        return {t: D.R[r][0], href: to('r', r, D.R[r][0]), m: n ? T1('sc_n_diseases', n, {n: n}) : ''};
      })));
    }
    add(art, cols(ls.length ? cs : null, js, ch));
    if (e[5]) art.appendChild(el('p', 'sc-src', T('sc_src_iarc', {vol: e[5], year: e[6]})));
    art.appendChild(actions([[tool('cancer', 'e', slug), T('sc_open_cancer')],
                             e[7] ? [e[7], T('sc_open_agent_work'), 'btn-ghost'] : null]));
    return art;
  }

  function cardJ(id) {
    var j = D.J[id], art = el('article', 'sc-card'), per = {}, agents = j[4].map(function (r) { return r[0]; });
    j[4].forEach(function (r) {
      r[1].forEach(function (c) { per[c] = per[c] || [D.C[c][0], 0, 0]; per[c][1]++; });
      r[2].forEach(function (c) { per[c] = per[c] || [D.C[c][0], 0, 0]; per[c][2]++; });
    });
    var cancers = Object.keys(per).sort(function (a, b) { return (per[b][1] + per[b][2]) - (per[a][1] + per[a][2]) || per[b][1] - per[a][1]; });
    var open = [head(T('sc_kind_j'), [{t: j[1]}], j[0])];
    if (j[3] && D.E[j[3]]) {
      var o = D.E[j[3]], p = el('p', 'sc-callout');
      p.appendChild(sw(GKEY[o[1]]));
      p.appendChild(document.createTextNode(T('sc_j_occ', {g: grp(o[1])}) + ' '));
      p.appendChild(link(to('e', j[3], o[0]), o[0]));
      open.push(p);
    }
    open.push(el('p', 'sc-sum', T((agents.length === 1 ? 'sc_j_sum1' : 'sc_j_sum') + (cancers.length === 1 ? '_c1' : ''), {a: agents.length, c: cancers.length})));
    art.appendChild(intro(open));
    if (cancers.length) art.appendChild(bars(cancers.map(function (c) { return per[c]; }), T('sc_j_chart')));
    var sec = section(T('sc_j_agents'), T('sc_j_agents_note')), ul = el('ul', 'sc-rows');
    function how(a) { return 'ost'.indexOf(j[4].filter(function (x) { return x[0] === a; })[0][3] || 's'); }
    agents.sort(function (a, b) { return how(a) - how(b) || orderE(a, b); }).forEach(function (a) {
      var r = j[4].filter(function (x) { return x[0] === a; })[0], li = el('li', 'sc-row');
      var nm = link(to('e', a, D.E[a][0]), '', 'sc-row-n');
      nm.appendChild(sw(GKEY[D.E[a][1]]));
      nm.appendChild(document.createTextNode(D.E[a][0]));
      li.appendChild(nm);
      if (r[3] === 't') li.appendChild(el('span', 'sc-chip-m sc-tag', T('sc_j_task')));
      li.appendChild(chips(r[1].map(function (c) { return cChip(c); }).concat(r[2].map(function (c) { return cChip(c, 1, unver(a, c)); }))));
      ul.appendChild(li);
    });
    add(art, add(sec, ul));
    art.appendChild(actions([[j[2], T('sc_open_job')]]));
    return art;
  }

  /* the links of one risk factor or disease: those the tool counts, or the related outcomes it keeps out of its counts */
  function chronicRows(key, other) {                 /* key: 0 risk, 1 disease; other: the table of the far end */
    return function (id, related) {
      return D.K.filter(function (k) { return k[key] === id && !k[7] === !related; }).sort(function (a, b) {
        return a[2] - b[2] || Math.abs(Math.log(b[4] || 1)) - Math.abs(Math.log(a[4] || 1));
      }).map(function (k) {
        var far = k[1 - key], t = other === 'D' ? 'd' : 'r';
        return {t: D[other][far][0], href: to(t, far, D[other][far][0]), rr: k[4], lo: k[5], hi: k[6], g: k[2], harm: k[3]};
      });
    };
  }
  /* "linked to n": then how many raise and how many lower the risk, a count of zero left out. A link raises or lowers
     the risk only when its interval leaves out 1 and the grade is not Conflicting */
  function says(r) {                                 /* 1 raises the risk, -1 lowers it, 0 unclear */
    if (r.g === 4 || r.rr == null) return 0;
    /* TODO(human): should a link graded Weak (r.g === 3) count as raising or lowering the risk? Today it does */
    if (r.harm) return r.lo == null || r.lo > 1 ? 1 : 0;
    return r.hi == null || r.hi < 1 ? -1 : 0;
  }
  function updown(k, rows) {
    var n = rows.length, up = 0, down = 0;
    if (!n) return T('sc_none_counted');
    rows.forEach(function (r) { var s = says(r); if (s > 0) up++; else if (s < 0) down++; });
    var odd = n - up - down;
    var tail = up === n ? [T1(k + '_allup', n)] : down === n ? [T1(k + '_alldown', n)] : odd === n ? [T1(k + '_unclear', n, {n: n})] :
      [up ? T1(k + '_up', up, {n: up}) : '', down ? T1(k + '_down', down, {n: down}) : '', odd ? T(k + '_unclear', {n: odd}) : ''];
    return [T1(k + '_sum', n, {n: n})].concat(tail.filter(Boolean)).join(lang === 'zh' ? '' : ' ');
  }
  function grades(rows) {                            /* how many links carry each grade */
    var n = GRADE.map(function () { return 0; }), fig = el('figure', 'sc-bars sc-grades'), max;
    rows.forEach(function (r) { n[r.g]++; });
    max = Math.max.apply(null, n);
    fig.appendChild(el('figcaption', 'sc-cap', T('sc_grade_chart')));
    n.forEach(function (x, g) {
      var row = el('div', 'sc-bar' + (x ? '' : ' is-none')), track = el('span', 'sc-bar-t'), seg = el('span', 'sc-bar-s ' + GRADE[g]);
      seg.style.width = (100 * x / max) + '%';
      track.setAttribute('aria-hidden', 'true');
      add(row, el('span', 'sc-bar-l', T('lbl_' + GRADE[g])), add(track, seg), el('span', 'sc-bar-n', String(x)));
      fig.appendChild(row);
    });
    return fig;
  }
  function chronic(art, k, hd, t, id, rows, related) {   /* k: sc_r for a risk factor, sc_d for a disease */
    add(art, intro([hd, el('p', 'sc-sum', updown(k, rows))], rows.length ? grades(rows) : null), net(t, id));
    if (rows.length) add(art, add(section(T('sc_fp_h')), forest(rows)));
    if (related.length) add(art, add(section(T('sc_rel'), T('sc_rel_note' + k.slice(2))), forest(related, !!rows.length)));
  }
  function cardR(id) {
    var r = D.R[id], rows = chronicRows(0, 'D'), art = el('article', 'sc-card'), iarc = crossOfR(id);
    chronic(art, 'sc_r', head(T('sc_kind_r'), [{t: r[1]}], r[0]), 'r', id, rows(id), rows(id, 1));
    if (iarc.length) add(art, add(section(T('sc_r_iarc'), T('sc_r_iarc_note')), chips(iarc.sort(orderE).map(function (e) { return eChip(e); }))));
    art.appendChild(actions([[tool('chronic', 'r', id), T('sc_open_chronic')]]));
    return art;
  }
  function cardD(id) {
    var d = D.D[id], rows = chronicRows(1, 'R'), art = el('article', 'sc-card');
    chronic(art, 'sc_d', head(T('sc_kind_d'), [{t: d[1]}], d[0]), 'd', id, rows(id), rows(id, 1));
    art.appendChild(actions([[tool('chronic', 'd', id), T('sc_open_chronic')]]));
    return art;
  }
  function cardV(it) {                                /* evaluated, no cancer site named: the index entry holds it all */
    var art = el('article', 'sc-card'), g = it[4];
    add(art, head(T('sc_kind_v'), [{t: grp(g), sw: GKEY[g]}], it[2]),
        el('p', 'sc-sum', T('sc_v_sum', {vol: it[5][0], year: it[5][1], g: grp(g)}) + ' ' + T('lbl_' + GKEY[g] + '_says')),
        el('p', 'sc-note', T('sc_v_note')));
    art.appendChild(actions([[tools + '/cancer/?lang=' + lang + '&q=' + ES.enc(it[2]), T('sc_open_cancer')]]));
    return art;
  }

  /* ---------- the page ---------- */
  function find(t, id) {
    for (var i = 0; i < IDX.length; i++) {
      var it = IDX[i].it;
      if (it[0] !== t) continue;
      if (t === 'v' ? it[2] === id : t === 'j' ? jid(it[1]) === jid(id) : it[1] === id) return it;
    }
    return null;
  }
  function render(it) {
    var node = render1(it), acts = node && node.querySelector('.sc-acts');
    if (acts) node.insertBefore(el('p', 'sc-disc', T(it[0] === 'r' || it[0] === 'd' ? 'sc_card_note_ch' : 'sc_card_note')), acts);
    return node;
  }
  function render1(it) {
    var t = it[0], id = t === 'j' ? jid(it[1]) : it[1];
    if (t === 'c' && D.C[id]) return cardC(id);
    if (t === 'e' && D.E[id]) return cardE(id);
    if (t === 'j' && D.J[id]) return cardJ(id);
    if (t === 'r' && D.R[id]) return cardR(id);
    if (t === 'd' && D.D[id]) return cardD(id);
    if (t === 'v') return cardV(it);
    return null;
  }
  /* a job by its id in every language: /fr/work/welder.html -> welder */
  function jid(s) { return s.replace(/^.*\/work\/|\.html$/g, ''); }
  function others(res, skip) {
    var box = el('section', 'sc-others'), n = 0, labels = ['search_group_cancer', 'search_group_work', 'search_group_chronic', 'search_group_site'];
    box.appendChild(el('h3', 'sc-h3', T(skip ? 'sc_others' : 'sc_matches')));
    res.forEach(function (g) {
      var rows = g.r.filter(function (r) { return r.o.it !== skip; });
      if (!rows.length) return;
      box.appendChild(el('p', 'sc-sub', T(labels[g.g])));
      var ul = el('ul', 'sc-olist');
      rows.forEach(function (r) {
        var it = r.o.it, li = el('li');
        li.appendChild(link(it[0] === 's' ? it[1] : ES.cardHref(card, it), it[2]));
        if (it[0] === 'e' || it[0] === 'v') li.appendChild(el('span', 'sc-chip-m', T('lbl_' + GKEY[it[4]])));
        else if (it[4]) li.appendChild(el('span', 'sc-chip-m', it[4]));
        ul.appendChild(li);
        n++;
      });
      box.appendChild(ul);
    });
    return n ? box : null;
  }

  function run() {
    var p = new URLSearchParams(location.search), q = (p.get('q') || '').trim(), k = p.get('k') || '', it = null, keyed, res;
    var inp = document.querySelector('[data-search] input[name=q]');
    if (inp && q) inp.value = q;
    out.textContent = '';
    msg.textContent = '';
    document.title = title0;
    var c = k.indexOf(':');
    if (c > 0) it = find(k.slice(0, c), k.slice(c + 1));
    if (!q && !it) { hero.classList.remove('has-card'); msg.textContent = T('sc_empty'); return; }
    keyed = !!it;
    if (it && !q) { q = it[2]; if (inp) inp.value = q; }       /* a link that names only the entry (the language switch) */
    res = q ? ES.search(IDX, q, 28) : null;
    if (!it && res && res.best) it = res.best.o.it;      /* the ranking of the box decides: the first row is the card */
    var node = it && render(it);
    hero.classList.toggle('has-card', !!node);
    if (node) {
      if (res && res.via && !keyed) out.appendChild(el('p', 'sc-note sc-via', T('sc_fuzzy', {q: q, r: res.via})));
      out.appendChild(node);
      document.title = it[2] + ' \u00b7 ' + T('sc_title_tail');
    } else {
      it = null;
      if (!res || !res.length) {
        msg.textContent = T('sc_none', {q: q}) + ' ' + T('sc_none_note');
        var sg = el('div', 'sc-suggest');
        sg.appendChild(el('p', 'sc-sub', T('sc_suggest')));
        sg.appendChild(chips([4, 1, 3, 2].map(function (i) {
          var w = T('search_ex' + i);
          return {t: w, href: card + '?q=' + ES.enc(w)};
        })));
        out.appendChild(sg);
      }
    }
    var o = res && others(res, it);
    if (o) out.appendChild(o);
    /* the other languages open on the same entry, or on the same words */
    Array.prototype.forEach.call(document.querySelectorAll('.langs a'), function (a) {
      a.href = a.getAttribute('href').replace(/[?#].*$/, '') + (node ? '?k=' + it[0] + ':' + ES.enc(it[0] === 'v' ? it[2] : jid(it[1])) : '?q=' + ES.enc(q));
    });
    if (node && keyed) { var h = document.getElementById('sc-title'); if (h) h.focus({preventScroll: true}); }
  }

  /* links to another card are drawn in place: no page load, and Back returns to the card before. A click with a
     modifier key keeps its usual meaning (a new tab) */
  var title0 = document.title, hero = document.querySelector('.sc-hero');
  if (location.search) hero.classList.add('has-card');      /* before the data are in, so that the page does not jump */
  root.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href]');
    if (!a || !D || ev.defaultPrevented || ev.button || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;
    if (a.origin !== location.origin || a.pathname.replace(/\.html$/, '') !== location.pathname.replace(/\.html$/, '') || !a.search) return;
    ev.preventDefault();
    history.pushState(null, '', a.href);
    run();
    root.scrollIntoView({block: 'start'});
  });
  window.addEventListener('popstate', function () { if (D) run(); });

  msg.textContent = T('sc_loading');
  Promise.all([
    ES.getIndex(base + lang + '.json'),
    fetch(base + 'cards-' + lang + '.json').then(function (r) { if (!r.ok) throw 0; return r.json(); })
  ]).then(function (v) {
    IDX = v[0].idx;
    D = v[1];
    msg.textContent = '';
    run();
  }, function () { msg.textContent = T('sc_failed'); });
})();
