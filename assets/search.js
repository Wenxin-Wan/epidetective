/* EpiDetective site search: progressive enhancement of [data-search].
   Without this script the form is a GET to the cancer tool (q, lang).
   Index: assets/search/<page language>.json, fetched on the first focus
   (scripts/build_search_index.py). Every string comes from data-* attributes.
   A cancer, exposure, job, risk factor or disease opens its card on the search
   page (data-card, assets/search-card.js); Enter without a chosen row opens the
   search page on the words typed. window.EpiSearch lends the index and the
   ranking to that page. */
(function () {
  'use strict';
  /* groups: 0 cancer tool, 1 Work and cancer, 2 chronic tool, 3 this site */
  var LANGS = ['en', 'zh', 'fr', 'es', 'ru'], MAX = 14, QUOTA = [6, 3, 4, 2], CACHE = {}, SITE = 3;
  var GROUP = {e: 0, c: 0, v: 0, j: 1, r: 2, d: 2, s: 3}, RANK = 'cevjdrs';
  var SEG = {e: 'exposure', c: 'cancer', r: 'risk', d: 'disease'};
  var NS = [0, 10, 40, 50, 60], AS = [0, 8, 25, 30, 55], GS = [0, 0, 12, 14, 18], NEAR = [4, 3, 2, 0];
  var STOP = /^(the|and|for|are|can|does|what|how|why|with|from|that|this|les|des|une|pour|que|qui|los|las|una|por|con|del|sur|dans|avec|sans|est)$/;
  var WORD = /[\p{L}\p{N}]/u, CJK = /[\u2e80-\u9fff\uf900-\ufaff]/;
  /* words of a question that name nothing ("does my phone cause cancer"): dropped when the whole query finds nothing */
  var GENERIC = /^(cancer|cancers|cause|causes|causing|caused|risk|risks|does|do|did|my|me|can|could|is|are|it|its|give|gives|you|your|link|linked|bad|safe|dangerous|harmful|carcinogen|carcinogens|carcinogenic|of|to|in|on|at|or|by|get|getting|from|about|food|foods|eat|eating|eaten|drink|drinking|will|mum|mom|mother|father|dad|had|have|has|family|people|thing|things|stuff|use|using|much|many|every|day|daily|too|cancer|cancerigene|cancerogene|est|ce|que|la|le|el|los|es|рак|ли|вызывает|опасно)$/;
  var ZH_HEAD = /^(会不会|是不是|是否|为什么|吃|喝)/;
  /* the question a Chinese query ends with: 喝酒会得癌吗 -> 喝酒 */
  var ZH_TAIL = /(会不会|会|能|可能|容易)?(得癌症?|致癌|患癌|引起癌症|导致癌症|有害|伤身|有毒)?(吗|么|嘛|呢|？|\?)?$/;

  function norm(s) {                       /* lower case, no accents, yo as ye, ligatures spelt out, one kind of apostrophe */
    return String(s).toLowerCase().replace(/\u0451/g, '\u0435').normalize('NFD').replace(/[\u0300-\u036f]/g, '')
      .replace(/\u0153/g, 'oe').replace(/\u00e6/g, 'ae').replace(/[\u2019\u2018\u00b4`]/g, "'");
  }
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

  /* 4 equal, 3 starts with, 2 starts a word, 1 inside (4+ characters, or Chinese), 0 none */
  function tier(h, q, cjk) {
    var i = h.indexOf(q);
    if (i < 0) return 0;
    if (!i) return h === q ? 4 : 3;
    for (; i >= 0; i = h.indexOf(q, i + 1)) if (!WORD.test(h.charAt(i - 1))) return 2;
    return q.length > 3 || cjk ? 1 : 0;
  }
  function bag(h, toks) { return toks.every(function (t) { return tier(h, t, 0) > 1; }); }

  function score(o, q, toks, cjk, stem) {              /* o.N: names (full, without brackets); o.a: aliases; o.g: group words */
    var s, g = 0, m = 0, x = false, t, v, j;
    for (j = 0; j < o.N.length; j++) {
      t = tier(o.N[j][0], q, cjk);
      v = Math.max(t > 2 ? NS[t] : 0, NS[tier(o.N[j][1], q, cjk)]);     /* whole name, or the name without brackets */
      if (v > m) m = v;
      if (v === 60) x = true;
    }
    s = m;
    for (j = 0; j < o.a.length; j++) {
      t = tier(o.a[j], q, cjk);
      if (AS[t] > s) s = AS[t];
      if (t === 4) x = true;
    }
    if (!s && toks.length > 1) {                        /* every word of the query starts a word of one name or alias */
      s = o.N.some(function (n) { return bag(n[1], toks); }) ? 28 : o.a.some(function (a) { return bag(a, toks); }) ? 20 : 0;
    }
    if (!s && stem) {                                   /* word endings: the query minus its last two letters starts a word */
      s = o.N.some(function (n) { return tier(n[1], stem, 0) > 1; }) || o.a.some(function (a) { return tier(a, stem, 0) > 1; }) ? 15 : 0;
    }
    if (o.g.length && q.length > (cjk ? 1 : 2)) {       /* group words (a disease's body system): a match below every name and alias */
      for (j = 0; j < o.g.length; j++) { v = GS[tier(o.g[j], q, cjk)]; if (v > g) g = v; }
      if (!g && toks.length > 1 && o.g.some(function (w) { return bag(w, toks); })) g = 10;
      if (!g && stem && o.g.some(function (w) { return tier(w, stem, 0) > 1; })) g = 8;
    }
    return s || g ? {s: s > g ? s : g, d: s > 0, m: m, x: x, o: o} : null;
  }
  function cmp(a, b) {
    return b.s - a.s || b.m - a.m || RANK.indexOf(a.o.t) - RANK.indexOf(b.o.t) || b.o.k - a.o.k || a.o.n.length - b.o.n.length;
  }

  /* groups in order, at most MAX rows: quotas first, then the spare rows by group order */
  function whole(h, w) { return (' ' + h.replace(/[^\p{L}\p{N}]+/gu, ' ') + ' ').indexOf(' ' + w + ' ') >= 0; }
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
  /* the word of the index nearest a mistyped one: 1 edit up to 7 letters, 2 from 8 */
  function nearest(idx, w) {
    var lim = w.length > 7 ? 2 : 1, best = null, bd = lim + 1;
    if (!idx.vocab) {
      var seen = {};
      idx.forEach(function (o) {
        o.N.map(function (n) { return n[1]; }).concat(o.a).forEach(function (s) {
          s.split(/[^\p{L}\p{N}]+/u).forEach(function (x) { if (x.length > 3) seen[x] = 1; });
        });
      });
      idx.vocab = Object.keys(seen);
    }
    idx.vocab.forEach(function (x) { var k = dist(w, x, lim); if (k < bd) { bd = k; best = x; } });
    return best;
  }
  /* nothing found: the query without its question words, its longest word alone, a Chinese phrase cut
     down, then a mistyped word put right. The result carries .via, the words that found it */
  function search(idx, q, max) {
    var r = search1(idx, q, max);
    if (!r || r.length) return r;
    var cands = [], i, words = [];
    if (CJK.test(q)) {
      /* the head of the phrase only, at least half of it: 装修工人 -> 装修, never 腌制食品 -> 食品 */
      var s = q.replace(ZH_TAIL, '') || q, s2 = s.replace(ZH_HEAD, '');
      if (s !== q) cands.push(s);
      if (s2 && s2 !== s) cands.push(s2);
      s = s2 || s;
      for (i = s.length; i >= Math.max(2, Math.ceil(s.length / 2)); i--) cands.push(s.slice(0, i));
    } else {
      words = q.split(' ').filter(function (w) { return w.length > 1 && !STOP.test(w) && !GENERIC.test(w); });
      if (words.length) cands.push(words.join(' '));
      words.slice().sort(function (a, b) { return b.length - a.length; }).forEach(function (w) { cands.push(w); });
      words.filter(function (w) { return w.length > 3; }).forEach(function (w) {
        var n = nearest(idx, w);
        if (n) cands.push(words.length > 1 ? q.replace(w, n) : n, n);
      });
    }
    /* a shortened query counts only when it stands whole in a name or alias (cabin crew must not find cabinet makers) */
    function strong(t, c) {
      return t.some(function (g) {
        return g.r.some(function (r) {
          return r.d && (CJK.test(c) || r.o.N.some(function (n) { return whole(n[1], c); }) || r.o.a.some(function (a) { return whole(a, c); }));
        });
      });
    }
    for (i = 0; i < cands.length; i++) {
      if (!cands[i] || cands[i] === q) continue;
      var t = search1(idx, cands[i], max);
      if (t && t.length && strong(t, cands[i])) { t.via = cands[i]; return t; }
    }
    return r;
  }
  function search1(idx, q, max) {
    var cjk = CJK.test(q), toks = q.split(' ').filter(function (t) { return t.length > 2 && !STOP.test(t); }),
        by, lead, n;
    max = max || MAX;
    function run(stem) {
      by = [[], [], [], []];
      lead = n = 0;
      idx.forEach(function (o) {
        var r = score(o, q, toks, cjk, stem);
        if (r) {
          by[GROUP[o.t]].push(r);
          if (r.d) n++;                                  /* a name or an alias matched */
          if (r.x && o.t === 's' && o.k) lead = 1;       /* a page that answers exactly this word */
        }
      });
    }
    if (q.length < (cjk ? 1 : 2)) return null;
    run('');
    if (!n && !cjk && q.length > 5) run(q.slice(0, -2));  /* no name or alias found: try the query without its ending */
    var order, take = [0, 0, 0, 0], left = max, scale = max / MAX;
    by.forEach(function (g) { g.sort(cmp); });
    function rank(g) { return (by[g].length ? by[g][0].s : 0) + NEAR[g]; }          /* best hit, nudged to the tools' order */
    order = [0, 1, 2, 3].sort(function (a, b) { return (lead && (b === SITE) - (a === SITE)) || rank(b) - rank(a) || a - b; });
    order.forEach(function (g) { take[g] = Math.min(by[g].length, Math.round(QUOTA[g] * scale)); left -= take[g]; });
    order.forEach(function (g) { var k = Math.min(by[g].length - take[g], left); take[g] += k; left -= k; });
    return order.filter(function (g) { return take[g]; }).map(function (g) { return {g: g, r: by[g].slice(0, take[g])}; });
  }

  /* the index of one language, fetched once and prepared for search(): {idx, paths} */
  function getIndex(u) {
    return (CACHE[u] = CACHE[u] || fetch(u).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
      return {paths: d.routes === 'path', idx: d.items.map(function (it) {
        var a = [], gw = [], N = [];
        function name(t) {                                /* text in brackets is an alias */
          var f = norm(t), c = f.replace(/[(\uff08]([^)\uff09]*)[)\uff09]/g, function (m, g) { a.push(g.trim()); return ' '; });
          N.push([f, c.replace(/\s+/g, ' ').trim() || f]);
        }
        name(it[2]);
        it[3].forEach(function (x) {                      /* "=" marks another name, "~" a group word */
          var c = x.charAt(0);
          if (c === '=') name(x.slice(1)); else if (c === '~') gw.push(norm(x.slice(1))); else a.push(norm(x));
        });
        return {it: it, t: it[0], N: N, n: N[0][1], a: a, g: gw, k: typeof it[5] === 'number' ? it[5] : 0};
      })};
    }, function (e) { delete CACHE[u]; throw e; }));
  }
  /* the card of an index entry: search.html?q=<name>&k=<type>:<id> (a v entry has no id: its name stands in) */
  function cardHref(card, it) {
    return card + (card.indexOf('?') < 0 ? '?' : '&') + 'q=' + enc(it[2]) + '&k=' + it[0] + ':' + enc(it[0] === 'v' ? it[2] : it[1]);
  }
  window.EpiSearch = {
    norm: norm, enc: enc, cardHref: cardHref, getIndex: getIndex,
    search: function (idx, text, max) { var q = norm(text).replace(/\s+/g, ' ').trim(); return q ? search(idx, q, max) : null; }
  };

  function init(root) {
    var form = root.querySelector('form'), inp = root.querySelector('input[name=q]'),
        list = root.querySelector('[role=listbox]'), msg = root.querySelector('[role=status]'),
        lang = (root.getAttribute('data-lang') || document.documentElement.lang || 'en').slice(0, 2).toLowerCase(),
        tools = root.getAttribute('data-tools') || 'https://tools.epidetective.com',
        base = root.getAttribute('data-index') || '/assets/search/',
        card = root.getAttribute('data-card') || '',
        idx, paths, busy, failed, opts = [], on = -1;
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
      var q = norm(inp.value).replace(/\s+/g, ' ').trim(), res;
      msg.textContent = '';
      if (!q) return clear();
      if (!idx) { if (!failed) { load(); msg.textContent = A('loading'); } return; }
      res = search(idx, q);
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
        update();
      }, function () { busy = 0; failed = 1; msg.textContent = ''; });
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
      if (c && root.contains(c)) { e.preventDefault(); inp.value = c.getAttribute('data-q'); inp.focus(); update(); }
    });
    document.addEventListener('click', function (e) { if (!root.contains(e.target)) setOpen(false); });
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-search]'), init);
})();
