/* EpiDetective site search: progressive enhancement of [data-search].
   Without this script the form is a GET to the cancer tool (q, lang).
   Index: assets/search/<page language>.json, fetched on the first focus
   (scripts/build_search_index.py). Every string comes from data-* attributes.
   A cancer, exposure, job, risk factor or disease opens its card on the search
   page (data-card, assets/search-card.js); Enter without a chosen row opens the
   search page on the words typed. window.EpiSearch lends the index and the
   ranking to that page, so the first row of the list and the card that Enter
   opens are the same entry. After a change here run node scripts/check_search.mjs. */
(function () {
  'use strict';
  /* groups: 0 cancer tool, 1 Work and cancer, 2 chronic tool, 3 this site */
  var LANGS = ['en', 'zh', 'fr', 'es', 'ru'], MAX = 14, QUOTA = [6, 3, 4, 2], CACHE = {}, SITE = 3, LONGEST = 120;
  var GROUP = {e: 0, c: 0, v: 0, j: 1, r: 2, d: 2, s: 3};
  var SEG = {e: 'exposure', c: 'cancer', r: 'risk', d: 'disease'};
  var NS = [0, 10, 40, 50, 60], AS = [0, 8, 25, 30, 55], GS = [0, 0, 12, 14, 18], NEAR = [4, 3, 2, 0];
  /* how well an entry answers the query (fit): the level decides the order, the first row and the card */
  var NAME = 450, OPENS = 420, ALIAS = 400, INNAME = 300, INALIAS = 250, KIN = 240, UNLINKED = 245, PREFIX = 100;
  var CJK = /[\u2e80-\u9fff\uf900-\ufaff]/, CYR = /[\u0400-\u04ff]/;
  /* words that carry no meaning, and words of a question that name nothing ("does my phone cause cancer"): never searched alone */
  var STOP = 'and for are can does what how why with from that this les la le des du de un une pour que qui los las el una por con del al y se si en et au il est es sur dans avec sans и в на не ли от о с у к по за из';
  var GENERIC = 'cancer cause causing caused risk factor do did my me could is it its be an a as so if we he she no am pm up give you your link linked bad safe dangerous harmful carcinogen carcinogenic of to in on at or by get getting about food eat eating eaten drink drinking will mum mom mother father dad had have has family people thing stuff use using much many every day daily too chemical worker factory disease drug vaccine vaccines vaccination vaccin vacuna вакцина pregnancy pregnant birth baby home after before men women child children ce ou ne me te va causa causar causan riesgo risque grossesse enceinte embarazo беременность donne provoque provoca produce cancérogène cancerígeno рак рака вызывает опасно вредно можно риск';
  /* the question a Chinese query opens and ends with: 喝酒会得癌吗 -> 喝酒 */
  var ZH_HEAD = /^(会不会|是不是|是否|为什么|吃|喝)/;
  var ZH_TAIL = /(会不会|会|能|可能|容易)?(得癌症?|致癌|患癌|引起癌症|导致癌症|有害|伤身|有毒)?(吗|么|嘛|呢)?$/;

  function norm(s) {                       /* lower case, no accents, yo as ye, ligatures spelt out, full-width as ASCII, one apostrophe */
    return String(s).replace(/[\u2019\u2018\u02bc\u00b4`]/g, "'").toLowerCase().replace(/\u0451/g, '\u0435')
      .normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/\u0153/g, 'oe').replace(/\u00e6/g, 'ae');
  }
  /* one form for what people write in several ways, used on the index and on the query alike: x-ray / x ray, HPV16 / HPV 16,
     alzheimer's / alzheimers, l'amiante / amiante, the pill / pill, plurals in -s, British / American. For matching only, never shown */
  function fold(s) {
    s = norm(String(s).replace(/\bthe\s+(?=\S)/gi, ''));      /* before the accents go: thé chaud keeps its first word */
    if (/[^a-z ]/.test(s)) {
      s = s.replace(/'s(?![\p{L}\p{N}])/gu, '').replace(/(^|[^\p{L}\p{N}])(?:qu|[cdjlmnst])'(?=\p{L})/gu, '$1')
        .replace(/[^\p{L}\p{N}]+/gu, ' ').replace(/([a-z])(?=\d)|(\d)(?=[a-z])/g, '$& ').trim();
    }
    if (/aem|oe[ds]|oeliac|rhoea|aed|aesth|[bdilmp]our|mould|fibre|sulph|minium|tyre|iz[aei]/.test(s)) {
      s = s.replace(/aem/g, 'em').replace(/(^| )oe(?=[ds])/g, '$1e').replace(/coeliac/g, 'celiac').replace(/rhoea/g, 'rhea').replace(/aed/g, 'ed')
        .replace(/aesth/g, 'esth').replace(/(tum|col|lab|vap|od|behavi)our/g, '$1or').replace(/mould/g, 'mold').replace(/fibre/g, 'fiber')
        .replace(/sulph/g, 'sulf').replace(/aluminium/g, 'aluminum').replace(/(^| )tyre/g, '$1tire').replace(/iz(?=[aei])/g, 'is');
    }
    return s.replace(/([a-z]{2}[a-hj-rtv-z])s(?= |$)/g, '$1').replace(/ {2,}/g, ' ');
  }
  function set(s) { var o = Object.create(null); s.split(' ').forEach(function (w) { o[fold(w)] = o[w] = 1; }); return o; }
  function enc(s) {
    return encodeURIComponent(s).replace(/[!'()*]/g, function (c) { return '%' + c.charCodeAt(0).toString(16).toUpperCase(); });
  }
  function fill(s, o) { return s.replace(/\{(\w+)\}/g, function (m, k) { return o.hasOwnProperty(k) ? o[k] : m; }); }
  function el(tag, cls, txt) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (txt) e.textContent = txt;
    return e;
  }

  /* 4 equal, 3 starts with, 2 starts a word, 1 inside (6+ letters, or Chinese), 0 none */
  function tier(h, q, cjk) {
    var i = h.indexOf(q);
    if (i < 0) return 0;
    if (!i) return h === q ? 4 : 3;
    if (h.indexOf(' ' + q) >= 0) return 2;
    return q.length > 5 || cjk ? 1 : 0;
  }
  function says(w) { return !STOP[w]; }
  function whole(h, q) { return (' ' + h + ' ').indexOf(' ' + q + ' ') >= 0; }
  function bag(h, toks) { return toks.every(function (t) { return tier(h, t, 0) > 1; }); }
  /* the same word with another ending (enfermera / enfermero, легких / легкого): never enfermera / enfermedad, свинец / свинина */
  function kin(a, b) {
    var i = 0, cyr = CYR.test(a);
    function tail(s) { return s.length - i < 3 || cyr && /^(ого|его|ому|ему|ыми|ими|ами|ями)$/.test(s.slice(i)); }
    while (i < a.length && a.charAt(i) === b.charAt(i)) i++;
    return a === b || i > 3 && tail(a) && tail(b);
  }

  function score(o, q, toks, cjk, ends) {              /* o.N: names (full, without brackets); o.a: aliases; o.g: group words */
    var s = 0, g = 0, m = 0, w = 0, x = false, within = false, t, v, j;
    function lift(k) { if (k > w) w = k; }
    for (j = 0; j < o.N.length; j++) {
      t = tier(o.N[j][0], q, cjk);
      v = Math.max(t > 2 ? NS[t] : 0, NS[tier(o.N[j][1], q, cjk)]);     /* whole name, or the name without brackets */
      if (v > m) m = v;
      if (v === 60) { x = true; lift(NAME); }
      else if (v && whole(o.N[j][1], q)) { within = true; lift(o.N[j][1].indexOf(q) ? INNAME : OPENS); }
      else if (toks.length > 1 && toks.every(function (y) { return whole(o.N[j][1], y); })) lift(INNAME);      /* truck driver: Truck and bus driver */
      else if (v > 39) lift(PREFIX + v);
    }
    s = m;
    for (j = 0; j < o.a.length; j++) {
      t = tier(o.a[j], q, cjk);
      if (AS[t] > s) s = AS[t];
      if (t === 4) { x = true; lift(within ? ALIAS + 10 : ALIAS); }
      else if (t && whole(o.a[j], q)) lift(INALIAS);
    }
    if (!s && toks.length > 1) {                        /* every word of the query starts a word of one name or alias */
      s = o.N.some(function (n) { return bag(n[1], toks); }) ? 28 : o.a.some(function (a) { return bag(a, toks); }) ? 20 : 0;
      if (s) lift(PREFIX);
    }
    if (!s && ends) {                                   /* the words of one name or alias with other endings: all of it or how the name starts, else some */
      o.N.map(function (n) { return n[1]; }).concat(o.a).forEach(function (h, i) {
        var hw = h.split(' ').filter(says);
        if (!ends.every(function (e) { return hw.some(function (y) { return kin(y, e); }); })) return;
        s = 15;
        if (hw.length === ends.length || i < o.N.length && ends.every(function (e, n) { return kin(hw[n], e); })) lift(KIN);
      });
    }
    if (o.g.length && q.length > (cjk ? 1 : 2)) {       /* group words (a disease's body system): a match below every name and alias */
      for (j = 0; j < o.g.length; j++) { v = GS[tier(o.g[j], q, cjk)]; if (v > g) g = v; }
      if (!g && toks.length > 1 && o.g.some(function (y) { return bag(y, toks); })) g = 10;
    }
    /* w: how well it answers; f: the same for the order, where an agent evaluated without a cancer site comes after the
       linked ones unless the query is its name (cisplatin), and a page of the site that only mentions the word after both */
    return s || g ? {s: s > g ? s : g, m: m, x: x, w: w, f: o.t === 'v' && w < NAME ? Math.min(w, UNLINKED) : o.t === 's' && !x ? Math.min(w, PREFIX) : w, o: o} : null;
  }
  /* a tie on a name goes to the job (firefighter), any other to the agent (乙肝 names the virus); then the entry with most links */
  function type(r) { return (r.f === NAME ? 'cjedrvs' : 'cejdrvs').indexOf(r.o.t); }
  function cmp(a, b) {
    return b.f - a.f || type(a) - type(b) || b.s - a.s || b.o.k - a.o.k || a.o.n.length - b.o.n.length;
  }

  /* edit distance with transpositions, given up past `lim` */
  function dist(a, b, lim) {
    if (Math.abs(a.length - b.length) > lim) return lim + 1;
    var d = [], i, j;
    for (i = 0; i <= a.length; i++) { d[i] = [i]; }
    for (j = 0; j <= b.length; j++) d[0][j] = j;
    for (i = 1; i <= a.length; i++) {
      var low = lim + 1;
      for (j = 1; j <= b.length; j++) {
        var c = a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1;
        d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + c);
        if (i > 1 && j > 1 && a.charAt(i - 1) === b.charAt(j - 2) && a.charAt(i - 2) === b.charAt(j - 1)) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
        if (d[i][j] < low) low = d[i][j];
      }
      if (low > lim) return lim + 1;
    }
    return d[a.length][b.length];
  }

  /* may the best match open its card, or does the page only list what it found? A name, the start of a name, another
     name or the same word with another ending may, unless many entries share it (chemotherapy). A word inside a name may
     while few entries of one kind have it (cirrhosis; never vegetables, which would open pickled vegetables). One word
     inside an alias may not: soy is not soy sauce, an officer is not a fire brigade officer */
  function sure(r, hits, q, cjk) {
    var same = hits.filter(function (h) { return h.w === r.w && (h.o.t !== 'v' || r.o.t === 'v'); }),
        ties = same.filter(function (h) { return h.o.t === r.o.t; }).length;
    if (r.w === NAME || r.w === KIN) return true;
    if (r.x) return ties < 4;
    if (GENERIC[q]) return false;
    if (r.w === OPENS) return ties < 9;
    if (r.w === INALIAS) return ties < 5 && q.split(' ').filter(function (t) { return says(t) && !GENERIC[t]; }).length > 1;
    if (r.w === INNAME && (r.o.t === 'v' || same.length > ties)) return false;
    return r.w >= PREFIX && ties < 5 && q.length > (cjk ? 1 : 3);
  }

  /* groups in order, at most `max` rows: quotas first, then the spare rows by group order.
     .best: the entry whose card answers the query, always the first row */
  function find(idx, q, max, loose) {
    var cjk = CJK.test(q), toks = q.split(' ').filter(function (t) { return t.length > 2 && says(t); }),
        ends = loose ? q.split(' ').filter(says) : null, by = [[], [], [], []], hits = [], lead = 0,
        top, mate, best = null, order, take = [0, 0, 0, 0], left, scale, out;
    max = max || MAX;
    left = max;
    scale = max / MAX;
    idx.forEach(function (o) {
      var r = score(o, q, toks, cjk, ends && ends.length ? ends : null);
      if (!r) return;
      by[GROUP[o.t]].push(r);
      if (o.t !== 's') hits.push(r); else if (r.x && o.k) lead = 1;      /* a page that answers exactly this word */
    });
    by.forEach(function (g) { g.sort(cmp); });
    top = hits.sort(cmp)[0];
    if (top && top.o.t === 'r' && !(top.m === 60)) {     /* the agent IARC evaluated goes before its own chronic counterpart (lead, alcohol) */
      hits.some(function (h) { return h.w >= INALIAS && h.o.x.indexOf(top.o.it[1]) >= 0 && (mate = h); });
    }
    if (top && !(lead && top.w < ALIAS) && sure(top, hits, q, cjk)) best = mate || top;
    if (best) {
      out = by[GROUP[best.o.t]];
      out.splice(out.indexOf(best), 1);
      out.unshift(best);
    }
    function rank(g) { return !by[g].length ? -1 : best && by[g][0] === best ? 999 : by[g][0].f + NEAR[g] / 10; }
    order = [0, 1, 2, 3].sort(function (a, b) { return (lead && !best && (b === SITE) - (a === SITE)) || rank(b) - rank(a) || a - b; });
    order.forEach(function (g) { take[g] = Math.min(by[g].length, Math.round(QUOTA[g] * scale)); left -= take[g]; });
    order.forEach(function (g) { var k = Math.min(by[g].length - take[g], left); take[g] += k; left -= k; });
    out = order.filter(function (g) { return take[g]; }).map(function (g) { return {g: g, r: by[g].slice(0, take[g])}; });
    out.best = best;
    return out;
  }

  /* the longest names and aliases that stand whole in a question: 甲醛会导致白血病吗 -> 甲醛, "can alcohol cause breast cancer"
     -> alcohol. A cause goes before an outcome, whose card it lists; a page of the site comes last. A word that is not
     itself a name never stands for the phrase (celiac disease, office worker, beta carotene) */
  /* an organ that stands for its cancer ("kidney") next to another word of its own: the query is about something else
     (kidney stones, breast lump), so the page lists what it found and opens no card */
  function organ(idx, s, l, r, cjk) {
    function other(w) { return w && !GENERIC[w] && !STOP[w]; }
    return !/[^cs]/.test(idx.exact[s].k) && s.indexOf(' ') < 0 && idx.organ(s, cjk) && (cjk ? l || r : other(l) || other(r));
  }
  function inside(idx, q) {
    var cjk = CJK.test(q), u = cjk ? q.split('') : q.split(' '), got = [], n, i, s, e;
    function cut(i) { return i > 0 && i < u.length && /[a-z0-9]/.test(u[i - 1]) && /[a-z0-9]/.test(u[i]); }
    for (n = Math.min(u.length, 12); n > 0; n--) {
      for (i = 0; i + n <= u.length; i++) {
        s = u.slice(i, i + n).join(cjk ? '' : ' ');
        e = idx.exact[s];
        if (!e || s.length < 2 || cjk && (cut(i) || cut(i + n))) continue;
        if (!cjk && s.split(' ').every(function (w) { return GENERIC[w] || STOP[w] || /^\d+$/.test(w); })) continue;
        if (!/[^s]/.test(e.k) && (cjk ? n < 4 : n < 2)) continue;                  /* one word of a page's words says too little */
        if (got.some(function (g) { return i < g.i + g.n && g.i < i + n; })) continue;
        got.push({i: i, n: n, q: s, t: e.t, p: !/[^s]/.test(e.k) ? 2 : /[cd]/.test(e.k) ? 1 : 0, list: organ(idx, s, u[i - 1], u[i + n], cjk)});
      }
    }
    return got.sort(function (a, b) { return a.p - b.p || b.q.length - a.q.length || a.i - b.i; })[0];
  }

  /* a mistyped word: one edit from 6 letters, two from 8, the first letter as typed; a word that is itself a name goes first */
  function nearest(idx, w) {
    var lim = w.length > 7 ? 2 : 1, best = '', bd = 99;
    Object.keys(idx.vocab).forEach(function (x) {
      if (x.charAt(0) !== w.charAt(0)) return;
      var k = dist(w, x, lim);
      if (k > lim) return;
      if (!idx.exact[x]) k += lim;
      if (k < bd) { bd = k; best = x; }
    });
    return best;
  }

  /* nothing found under the words as typed: the names inside a question, the same words with other endings, then a
     mistyped word put right. .via holds the words that found the result, for the line that says so */
  function search(idx, q, max) {
    var r = find(idx, q, max), p, t, l, fixed;
    if (r.length) return r;
    function by(p) { t = find(idx, p.q, max); t.via = p.t; if (p.list) t.best = null; return t; }
    if (CJK.test(q)) {
      p = q.replace(ZH_TAIL, '');
      if (p && p !== q && (idx.exact[p] || idx.exact[p.replace(ZH_HEAD, '')])) {
        if (!idx.exact[p]) p = p.replace(ZH_HEAD, '');
        return by({q: p, t: idx.exact[p].t});
      }
    }
    if ((p = inside(idx, q))) return by(p);
    p = q.split(' ').filter(function (w) { return says(w) && !GENERIC[w]; }).join(' ');
    if (p && p !== q && find(idx, p, max).best) return by({q: p, t: p});
    p = CJK.test(q) ? q.replace(ZH_TAIL, '').replace(ZH_HEAD, '') : '';      /* 喝茶 -> 茶 */
    if (p && p !== q && find(idx, p, max).length) return by({q: p, t: p});
    if (idx.lang !== 'en' && (l = find(idx, q, max, true)).best) return l;
    fixed = q.split(' ').slice(0, 12).map(function (w) {
      return w.length < 6 || CJK.test(w) || idx.vocab[w] || GENERIC[w] || STOP[w] ? w : nearest(idx, w) || w;
    }).join(' ');
    if (fixed !== q) {
      t = find(idx, fixed, max);
      if (t.best && (t.best.x || t.best.w === OPENS)) { t.via = idx.exact[fixed] ? idx.exact[fixed].t : fixed; return t; }
      if ((p = inside(idx, fixed))) return by(p);
    }
    return l && l.length ? l : r;
  }

  /* the index of one language, fetched once and prepared for search(): {idx, paths} */
  function getIndex(u) {
    return (CACHE[u] = CACHE[u] || fetch(u).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
      var exact = Object.create(null), vocab = Object.create(null);
      var idx = d.items.map(function (it) {
        var a = [], gw = [], N = [], seen = Object.create(null);
        function note(f, text) {                          /* exact: every name and alias as folded, with the text to show for it */
          var e = exact[f] = exact[f] || {t: text, k: ''};
          e.k += it[0];
          f.split(' ').forEach(function (w) { if (w.length > 3) vocab[w] = 1; });
        }
        function alias(t) {
          var f = fold(t);
          if (f && !seen[f]) { seen[f] = 1; a.push(f); note(f, t.trim()); }
        }
        function name(t) {                                /* text in brackets is an alias */
          var f = fold(t), bare = t.replace(/[(\uff08]([^)\uff09]*)[)\uff09]/g, function (m, g) { alias(g); return ' '; }).replace(/\s+/g, ' ').trim(),
              c = fold(bare) || f;
          N.push([f, c]);
          note(c, bare || t);
        }
        name(it[2]);
        it[3].forEach(function (x) {                      /* "=" marks another name, "~" a group word */
          var c = x.charAt(0);
          if (c === '=') name(x.slice(1)); else if (c === '~') gw.push(fold(x.slice(1))); else alias(x);
        });
        return {it: it, t: it[0], N: N, n: N[0][1], a: a, g: gw, k: typeof it[5] === 'number' ? it[5] : 0, x: it[6] || []};
      });
      idx.exact = exact;
      idx.organ = function (s, cjk) {                     /* only a part of cancers' names, never a whole one (leukaemia) */
        var names = []; idx.forEach(function (o) { if (o.t === 'c') o.N.forEach(function (n) { names.push(n[1]); }); });
        return names.indexOf(s) < 0 && names.some(function (n) { return cjk ? n.indexOf(s) >= 0 : whole(n, s); });
      };
      idx.vocab = vocab;
      idx.lang = (/(\w+)\.json/.exec(u) || [])[1];
      return {paths: d.routes === 'path', idx: idx};
    }, function (e) { delete CACHE[u]; throw e; }));
  }
  /* the card of an index entry: search.html?q=<name>&k=<type>:<id> (a v entry has no id: its name stands in) */
  function cardHref(card, it) {
    return card + (card.indexOf('?') < 0 ? '?' : '&') + 'q=' + enc(it[2]) + '&k=' + it[0] + ':' + enc(it[0] === 'v' ? it[2] : it[1]);
  }
  /* groups of matches, null for a query too short to search */
  function ask(idx, text, max) {
    var q = fold(String(text).slice(0, LONGEST));
    return q.length < (CJK.test(q) ? 1 : 2) ? null : search(idx, q, max);
  }
  STOP = set(STOP);
  GENERIC = set(GENERIC);
  window.EpiSearch = {enc: enc, cardHref: cardHref, getIndex: getIndex, search: ask};

  function init(root) {
    var form = root.querySelector('form'), inp = root.querySelector('input[name=q]'),
        list = root.querySelector('[role=listbox]'), msg = root.querySelector('[role=status]'),
        lang = (root.getAttribute('data-lang') || document.documentElement.lang || 'en').slice(0, 2).toLowerCase(),
        tools = root.getAttribute('data-tools') || 'https://tools.epidetective.com',
        base = root.getAttribute('data-index') || '/assets/search/',
        card = root.getAttribute('data-card') || '',
        idx, paths, busy, opts = [], on = -1;
    if (!form || !inp || !list || !msg) return;
    if (LANGS.indexOf(lang) < 0) lang = 'en';
    function A(k) { return root.getAttribute('data-' + k) || ''; }

    function href(it) {
      var t = it[0], id = it[1];
      if (t === 's') return id;
      if (card) return cardHref(card, it);
      if (t === 'j') return id;
      if (t === 'v') return tools + '/cancer/?lang=' + lang + '&q=' + enc(it[2]);
      var tool = t === 'e' || t === 'c' ? 'cancer' : 'chronic';
      return paths ? tools + '/' + tool + '/' + t + '/' + enc(id) + '?lang=' + lang
                   : tools + '/' + tool + '/?lang=' + lang + '#' + SEG[t] + '=' + enc(id);
    }
    function meta(it) {
      var t = it[0], m = [];
      if (t === 'e' || t === 'v') m.push(A('lbl-' + String(it[4]).toLowerCase()));
      else if (it[4]) m.push(it[4]);
      if (t === 'v') m.push(fill(A('lbl-eval'), {vol: it[5][0], year: it[5][1]}));
      else if ((t === 'c' || t === 'r' || t === 'd') && it[5]) m.push(fill(A('lbl-links'), {n: it[5]}));
      else if (t === 'j' && it[5] && A('lbl-agents')) m.push(fill(A('lbl-agents'), {n: it[5]}));
      return m.filter(Boolean).join(' \u00b7 ');
    }

    function mark(i) {
      if (on >= 0 && opts[on]) { opts[on].classList.remove('is-active'); opts[on].setAttribute('aria-selected', 'false'); }
      on = i;
      if (i < 0) return inp.removeAttribute('aria-activedescendant');
      opts[i].classList.add('is-active');
      opts[i].setAttribute('aria-selected', 'true');
      inp.setAttribute('aria-activedescendant', opts[i].id);
      opts[i].scrollIntoView({block: 'nearest'});
    }
    function setOpen(b) {
      list.hidden = !b;
      inp.setAttribute('aria-expanded', b ? 'true' : 'false');
      if (!b) mark(-1);
    }
    function clear() { list.textContent = ''; opts = []; setOpen(false); }

    function show(res) {
      var n = 0, total = 0;
      res.forEach(function (g) { total += g.r.length; });
      list.textContent = '';
      opts = [];
      on = -1;
      inp.removeAttribute('aria-activedescendant');
      if (res.via && A('fuzzy')) {                      /* the rows answer other words than the ones typed: say so, and aloud (msg is the live region) */
        msg.classList.add('vh');
        msg.textContent = fill(A('fuzzy'), {q: inp.value.trim(), r: res.via});
        list.appendChild(el('div', 'search-via', msg.textContent)).setAttribute('role', 'presentation');
      }
      res.forEach(function (g) {
        var box = el('div'), h = el('div', 'search-gh', A(['group-cancer', 'group-work', 'group-chronic', 'group-site'][g.g]) || A('group-cancer'));
        h.id = list.id + '-g' + g.g;
        box.setAttribute('role', 'group');
        box.setAttribute('aria-labelledby', h.id);
        box.appendChild(h);
        g.r.forEach(function (r) {
          var it = r.o.it, a = el('a', 'search-opt'), m = meta(it);
          a.id = list.id + '-o' + n;
          a.href = href(it);
          a.tabIndex = -1;
          a.setAttribute('role', 'option');
          a.setAttribute('aria-selected', 'false');
          a.setAttribute('aria-posinset', ++n);
          a.setAttribute('aria-setsize', total);
          a.appendChild(el('span', 'search-n', it[2]));
          if (m) a.appendChild(el('span', 'search-m', m));
          box.appendChild(a);
          opts.push(a);
        });
        list.appendChild(box);
      });
      setOpen(true);
    }

    function update() {
      var res;
      msg.textContent = '';
      msg.classList.remove('vh');
      if (!inp.value.trim()) return clear();
      if (!idx) { load(); msg.textContent = A('loading'); return; }      /* after a failed fetch the next letter tries again */
      res = ask(idx, inp.value);
      if (!res) return clear();
      if (!res.length) { clear(); msg.textContent = A('none'); return; }
      show(res);
    }

    function load() {
      if (idx || busy) return;
      busy = 1;
      getIndex(base + lang + '.json').then(function (d) {
        paths = d.paths;
        idx = d.idx;
        busy = 0;
        if (document.activeElement === inp) update(); else msg.textContent = '';
      }, function () { busy = 0; msg.textContent = ''; });
    }

    inp.addEventListener('focus', function () { load(); if (opts.length) setOpen(true); });
    inp.addEventListener('blur', function () { setOpen(false); });
    inp.addEventListener('input', function (e) { if (!e.isComposing) update(); });
    inp.addEventListener('compositionend', update);
    inp.addEventListener('keydown', function (e) {
      var k = e.key, n = opts.length;
      if (e.isComposing) return;
      if (k === 'ArrowDown' || k === 'ArrowUp') {
        if (!n) return;
        e.preventDefault();
        if (list.hidden) setOpen(true);
        mark(on < 0 ? (k === 'ArrowDown' ? 0 : n - 1) : (on + (k === 'ArrowDown' ? 1 : n - 1)) % n);
      } else if (k === 'Escape') {
        if (!list.hidden) { setOpen(false); e.preventDefault(); }
        else if (inp.value) { inp.value = ''; update(); e.preventDefault(); }
      }
    });
    list.addEventListener('mousedown', function (e) { e.preventDefault(); });
    list.addEventListener('click', function () { setOpen(false); });
    form.addEventListener('submit', function (e) {
      if (!inp.value.trim()) return e.preventDefault();
      if (card && on < 0) {                                 /* Enter or the button, no row chosen: the search page */
        e.preventDefault();
        setOpen(false);
        location.assign(card + (card.indexOf('?') < 0 ? '?' : '&') + 'q=' + enc(inp.value.trim()));
      } else if (opts.length) {                             /* the active row, else the first */
        e.preventDefault();
        var go = opts[on < 0 ? 0 : on].href;
        setOpen(false);
        location.assign(go);
      }
    });
    root.addEventListener('click', function (e) {
      var c = e.target.closest && e.target.closest('[data-q]');
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;      /* an example opened in a new tab is a plain link */
      if (c && root.contains(c)) { e.preventDefault(); inp.value = c.getAttribute('data-q'); inp.focus(); update(); }
    });
    document.addEventListener('click', function (e) { if (!root.contains(e.target)) setOpen(false); });
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-search]'), init);
})();
