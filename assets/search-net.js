/* The network under the card of search.html: one entry in the middle, everything it is linked to around it in
   named groups, and a panel that says what the evidence is.
     pointing at a dot   the panel shows that link
     choosing a dot      it moves to the middle and its own links open; the trail above leads back
     the key             each strength of evidence can be switched off
   Drawn from the same data as the card (assets/search/cards-<lang>.json). assets/search-card.js calls
   EpiNet(ctx, type, id), with its own helpers in ctx, and gets a <section> or null.
   The layout is computed, not simulated: one row per dot, so no two labels can meet, and the same entry
   always looks the same. */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var WIDE = 620;                                    /* stage width from which the links open on both sides */
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)');
  var pen = document.createElement('canvas').getContext('2d');

  function svg(tag, at, p) {
    var e = document.createElementNS(NS, tag);
    for (var k in at) e.setAttribute(k, at[k]);
    if (p) p.appendChild(e);
    return e;
  }

  window.EpiNet = function (ctx, t0, id0) {
    var D = ctx.D, T = ctx.T, T1 = ctx.T1, el = ctx.el, GRADE = ctx.GRADE, GKEY = ctx.GKEY, TAB = {e: 'E', c: 'C', r: 'R', d: 'D'};

    /* ---------- the data: what one entry is linked to ---------- */
    function rec(t, id) { return D[TAB[t]][id]; }
    function counted(key, id) {
      var all = D.K.filter(function (k) { return k[key] === id; }), c = all.filter(function (k) { return !k[7]; });
      return c.length ? c : all;                     /* only related outcomes: better those than an empty picture */
    }
    function node(t, id, grp, cls, rank, more) {
      var n = {t: t, id: id, key: t + ':' + id, name: rec(t, id)[0], grp: grp, cls: cls, rank: rank, deg: deg(t, id), dir: 0};
      for (var k in more) n[k] = more[k];
      return n;
    }
    function deg(t, id) {
      if (t === 'e' || t === 'c') { var i = t === 'e' ? 0 : 1; return D.L.filter(function (l) { return l[i] === id; }).length; }
      return counted(t === 'r' ? 0 : 1, id).length;
    }
    function links(t, id) {
      var out = [];
      if (t === 'e' || t === 'c') {
        D.L.forEach(function (l) {
          if (l[t === 'e' ? 0 : 1] !== id) return;
          var far = t === 'e' ? 'c' : 'e', fid = l[t === 'e' ? 1 : 0];
          out.push(node(far, fid, rec(far, fid)[far === 'c' ? 1 : 2], l[2] ? 'est' : 'sus', l[2] ? 0 : 1, {unv: l[3]}));
        });
        if (t === 'e') rec(t, id)[8].forEach(function (r) { out.push(node('r', r, T('sc_net_grp_r'), 'same', -1)); });
      } else {
        counted(t === 'r' ? 0 : 1, id).forEach(function (k) {
          var far = t === 'r' ? 'd' : 'r', fid = k[t === 'r' ? 1 : 0], row = {rr: k[4], lo: k[5], hi: k[6], g: k[2], harm: k[3]};
          out.push(node(far, fid, rec(far, fid)[1], GRADE[k[2]], k[2], {row: row, dir: ctx.says(row), size: Math.abs(Math.log(k[4] || 1))}));
        });
        if (t === 'r') Object.keys(D.E).forEach(function (e) {
          if (D.E[e][8].indexOf(id) >= 0) out.push(node('e', e, T('sc_net_grp_e'), 'same', -1));
        });
      }
      return out.sort(function (a, b) { return a.rank - b.rank || (b.size || 0) - (a.size || 0) || b.deg - a.deg || a.name.localeCompare(b.name, ctx.lang); });
    }
    if (!TAB[t0] || !rec(t0, id0)) return null;

    /* ---------- the frame ---------- */
    var start = node(t0, id0, '', '', 0), focus = start, trail = [start], off = {}, all = false, list = links(t0, id0);
    if (!list.length) return null;
    var box = el('section', 'sc-net'), top = el('div', 'sc-net-top'), body = el('div', 'sc-net-body'),
        path = el('nav', 'sc-net-trail'), panel = el('div', 'sc-net-panel'), stage = el('div', 'sc-net-stage'), foot = el('div', 'sc-net-foot');
    path.setAttribute('aria-label', T('sc_net_trail'));
    var h = el('h3', 'sc-h3', T('sc_net_h'));
    top.appendChild(h);
    [path, panel, stage, foot].forEach(function (x) { body.appendChild(x); });
    box.appendChild(top);
    box.appendChild(body);
    var S = svg('svg', {role: 'group'}, stage), gRings = svg('g', {'class': 'sc-net-rings', 'aria-hidden': 'true'}, S),
        gHeads = svg('g', {'class': 'sc-net-heads', 'aria-hidden': 'true'}, S),
        gEdges = svg('g', {'aria-hidden': 'true'}, S), gNodes = svg('g', {}, S);
    var live = {}, order = [], W = 0, H = 0, raf = 0, font = '';

    /* ---------- the layout ---------- */
    function wide() { return W >= WIDE; }
    function shown() {
      var on = list.filter(function (n) { return !off[n.cls]; }), cap = wide() ? 54 : 18;
      return {on: on, part: all || on.length <= cap + 3 ? on : on.slice(0, cap), over: on.length > cap + 3};
    }
    function groups(ns) {
      var by = {}, out = [];
      ns.forEach(function (n) {
        if (!by[n.grp]) out.push(by[n.grp] = {name: n.grp, ns: [], same: n.cls === 'same'});
        by[n.grp].ns.push(n);
      });
      return out.sort(function (a, b) { return a.same - b.same || b.ns.length - a.ns.length; });
    }
    function rows(gs) { return gs.reduce(function (s, g) { return s + g.ns.length + 1.7; }, 0); }
    /* the groups on two sides of about the same height; a group that outweighs all the others is cut in two */
    function sides(gs) {
      if (!wide()) return [[], gs];
      var big = gs[0], rest = rows(gs.slice(1));
      if (big && big.ns.length > 5 && big.ns.length > rest * 1.5 + 2) {
        var cut = Math.ceil((big.ns.length + rest) / 2);
        gs = [{name: big.name, ns: big.ns.slice(0, cut)}, {name: big.name, ns: big.ns.slice(cut)}].concat(gs.slice(1));
      }
      var L = [], R = [];
      gs.forEach(function (g) { (rows(R) <= rows(L) ? R : L).push(g); });
      return [L, R];
    }
    function fit(s, w, gap) {                        /* gap: the letter-spacing, which the canvas does not know */
      function long(x) { return pen.measureText(x).width + x.length * (gap || 0); }
      if (long(s) <= w) return s;
      while (s.length > 3 && long(s + '\u2026') > w) s = s.slice(0, -1);
      return s.replace(/[\s(,\u2013-]+$/, '') + '\u2026';
    }
    function wrap(s, w, max) {                       /* lines for the name in the middle; Chinese has no spaces to break at */
      var parts = /\s/.test(s) ? s.split(/\s+/) : s.split(''), sep = /\s/.test(s) ? ' ' : '', out = [], cur = '';
      parts.forEach(function (p) {
        var next = cur ? cur + sep + p : p;
        if (cur && pen.measureText(next).width > w) { out.push(cur); cur = p; } else cur = next;
      });
      out.push(cur);
      if (out.length > max) { out = out.slice(0, max); out[max - 1] += '\u2026'; }
      return out.map(function (l) { return fit(l, w); });
    }
    function radius(n) { return 3.5 + Math.min(6.5, Math.sqrt(n.deg) * 1.25); }

    /* ---------- drawing ---------- */
    function draw(from, move) {
      W = Math.round(stage.clientWidth);
      if (!W) return;
      font = font || getComputedStyle(stage).fontFamily;
      pen.font = '500 14px ' + font;
      var two = wide(), rowH = two ? 22 : 36, v = shown(), sd = sides(groups(v.part)), tall = Math.max(rows(sd[0]), rows(sd[1])) * rowH;
      H = Math.max(two ? 320 : 260, Math.round(tall + 36));
      var cx = two ? W / 2 : 34, cy = H / 2, next = {}, inner = two ? Math.min(96, W * 0.085) : 84, bulge = two ? Math.min(120, W * 0.1) : 30;
      S.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
      S.setAttribute('width', W);
      S.setAttribute('height', H);
      S.setAttribute('aria-label', T('sc_net_aria', {name: focus.name, n: v.on.length}));
      if (two) {                                     /* the middle gives way to the side with the longer names */
        var need = sd.map(function (gs) {
          return Math.min(W * 0.42, gs.reduce(function (m, g) { m = Math.max(m, g.name.length * 9.2); return g.ns.reduce(function (m2, n) { return Math.max(m2, pen.measureText(n.name).width + (n.dir ? 16 : 0)); }, m); }, 0));
        });
        cx -= Math.max(-W * 0.12, Math.min(W * 0.12, (need[1] - need[0]) / 2));
      }
      rings(cx, cy, two);

      next[focus.key] = {n: focus, x: cx, y: cy, r: two ? 17 : 14, mid: true};
      gHeads.textContent = '';
      order = [];
      sd.forEach(function (gs, s) {
        var dir = s ? 1 : -1, y = cy - rows(gs) * rowH / 2;
        function arc(yy) { var u = Math.min(1, Math.abs(yy - cy) / (H / 2)); return cx + dir * (inner + bulge * Math.sqrt(1 - u * u)); }
        gs.forEach(function (g) {
          y += rowH * 1.2;
          var hx = arc(y), room = (s ? W - hx : hx) - 16;
          pen.font = '600 11px ' + font;
          svg('text', {x: hx + dir * 14, y: y, 'text-anchor': s ? 'start' : 'end'}, gHeads).textContent = fit(g.name.toLocaleUpperCase(ctx.lang), room, 0.9);
          pen.font = '500 14px ' + font;
          y += rowH * 0.5;
          g.ns.forEach(function (n) {
            y += rowH / 2;
            var x = arc(y);
            next[n.key] = {n: n, x: x, y: y, r: radius(n), dir: dir, room: (s ? W - x : x) - 18 - (n.dir ? 16 : 0), side: s};
            order.push(n.key);
            y += rowH / 2;
          });
        });
      });

      /* dots that stay slide to their new place, new ones open from the dot that was chosen, the rest fold into the middle */
      var was = live, src = from && was[from] ? was[from] : {x: cx, y: cy}, quick = !move || (still && still.matches);
      live = {};
      Object.keys(next).forEach(function (k) {
        var a = was[k], b = next[k], o = a || make(k);
        o.x0 = a ? a.x : src.x; o.y0 = a ? a.y : src.y; o.r0 = a ? a.r : 2; o.o0 = a ? 1 : 0;
        o.x1 = b.x; o.y1 = b.y; o.r1 = b.r; o.o1 = 1;
        o.n = b.n; o.mid = b.mid;
        dress(o, b, two);
        live[k] = o;
        delete was[k];
      });
      order.forEach(function (k, i) { live[k].g.setAttribute('tabindex', i ? -1 : 0); gNodes.appendChild(live[k].g); });
      gNodes.appendChild(live[focus.key].g);
      var gone = Object.keys(was).map(function (k) { var o = was[k]; o.x0 = o.x; o.y0 = o.y; o.r0 = o.r; o.o0 = 1; o.x1 = cx; o.y1 = cy; o.r1 = 1; o.o1 = 0; return o; });
      cancelAnimationFrame(raf);
      Array.prototype.forEach.call(S.querySelectorAll('.is-gone'), function (g) { g.remove(); });
      gone.forEach(function (o) { o.g.setAttribute('class', 'sc-nd is-gone'); o.e.classList.add('is-gone'); });
      S.classList.remove('has-hot');
      var every = Object.keys(live).map(function (k) { return live[k]; }).concat(gone), t1 = null;
      function frame(now) {
        if (t1 === null) t1 = now;
        var p = quick ? 1 : Math.min(1, (now - t1) / 620), q = 1 - Math.pow(1 - p, 3), c = live[focus.key];
        every.forEach(function (o) {
          o.x = o.x0 + (o.x1 - o.x0) * q; o.y = o.y0 + (o.y1 - o.y0) * q; o.r = o.r0 + (o.r1 - o.r0) * q;
        });
        every.forEach(function (o) {
          var op = o.o1 ? o.o0 + (1 - o.o0) * q : Math.max(0, 1 - q * 2.2);
          o.g.setAttribute('transform', 'translate(' + o.x.toFixed(1) + ' ' + o.y.toFixed(1) + ')');
          o.g.style.opacity = op;
          o.c.setAttribute('r', o.r.toFixed(1));
          o.tx.style.opacity = o.o1 ? Math.max(0, q * 2 - 1) : 0;
          if (o === c) { o.e.setAttribute('d', ''); return; }
          var dx = o.x - c.x;
          o.e.setAttribute('d', 'M' + c.x.toFixed(1) + ' ' + c.y.toFixed(1) + 'C' + (c.x + dx * 0.55).toFixed(1) + ' ' + c.y.toFixed(1) + ' ' +
            (o.x - dx * 0.5).toFixed(1) + ' ' + o.y.toFixed(1) + ' ' + o.x.toFixed(1) + ' ' + o.y.toFixed(1));
          o.e.style.opacity = o.o1 ? q : op;
        });
        gHeads.style.opacity = Math.max(0, q * 2 - 1);
        if (p < 1) raf = requestAnimationFrame(frame);
        else {
          gone.forEach(function (o) { o.g.remove(); o.e.remove(); });
          every.forEach(function (o) { if (o.o1) { o.e.style.opacity = ''; o.g.style.opacity = ''; } });
        }
      }
      if (quick) frame(0); else raf = requestAnimationFrame(frame);
    }
    function make(k) {
      var o = {k: k, e: svg('path', {}, gEdges), g: svg('g', {}, gNodes)};
      o.hit = svg('rect', {'class': 'sc-nd-hit'}, o.g);
      o.c = svg('circle', {}, o.g);
      o.tx = svg('text', {}, o.g);
      o.tip = svg('title', {}, o.g);
      o.g.addEventListener('click', function () { if (!o.mid) walk(o.n); });
      o.g.addEventListener('pointerenter', function (ev) { if (ev.pointerType === 'mouse') hot(o); });
      /* keyboard focus only: a tap also gives focus, and a panel that grows above the picture moves the dot from under the finger */
      o.g.addEventListener('focus', function () { if (!o.mid && o.g.matches(':focus-visible')) hot(o); });
      o.g.addEventListener('blur', cool);
      return o;
    }
    function dress(o, b, two) {
      var n = o.n, prev = trail.length > 1 && trail[trail.length - 2].key === n.key;
      o.g.setAttribute('class', 'sc-nd is-' + n.t + (b.mid ? ' is-mid' : '') + (prev ? ' is-prev' : ''));
      o.e.setAttribute('class', 'sc-ed ' + n.cls + (n.unv ? ' is-unv' : '') + (prev ? ' is-prev' : ''));
      o.tx.textContent = '';
      o.tip.textContent = b.mid ? '' : n.name;
      if (b.mid) {
        pen.font = '600 16px ' + font;
        var ls = wrap(n.name, two ? 170 : 88, two ? 4 : 5), ax = two ? 0 : -24;
        ls.forEach(function (l, i) { svg('tspan', {x: ax, y: (two ? 37 : 34) + i * 18}, o.tx).textContent = l; });
        o.tx.setAttribute('text-anchor', two ? 'middle' : 'start');
        pen.font = '500 14px ' + font;
        ['role', 'tabindex', 'aria-label'].forEach(function (a) { o.g.removeAttribute(a); });
        o.g.setAttribute('aria-hidden', 'true');
        o.hit.setAttribute('width', 0);
        return;
      }
      var gap = 13, ls2 = two ? [fit(n.name, b.room)] : wrap(n.name, b.room, 2), s = ls2[ls2.length - 1];     /* one column has room for two lines */
      var w = Math.max.apply(null, ls2.map(function (l) { return pen.measureText(l).width; })) + (n.dir ? 16 : 0);
      o.tx.setAttribute('text-anchor', b.dir > 0 ? 'start' : 'end');
      o.tx.setAttribute('x', b.dir * gap);
      o.tx.setAttribute('y', ls2.length > 1 ? -3 : 4.5);
      if (ls2.length > 1) svg('tspan', {}, o.tx).textContent = ls2[0];
      var mark = n.dir ? (n.dir > 0 ? '\u2191' : '\u2193') : '';
      if (mark && b.dir < 0) svg('tspan', {'class': 'sc-nd-dir'}, o.tx).textContent = mark + '\u00a0';
      svg('tspan', ls2.length > 1 ? {x: gap, dy: 15.5} : {}, o.tx).textContent = s;
      if (mark && b.dir > 0) svg('tspan', {'class': 'sc-nd-dir'}, o.tx).textContent = '\u00a0' + mark;
      var hh = two ? 22 : 36;
      o.hit.setAttribute('x', b.dir > 0 ? -12 : -(gap + w + 4));
      o.hit.setAttribute('y', -hh / 2);
      o.hit.setAttribute('width', gap + w + 16);
      o.hit.setAttribute('height', hh);
      o.g.removeAttribute('aria-hidden');
      o.g.setAttribute('role', 'button');
      o.g.setAttribute('aria-label', [n.name, strength(n), n.row ? risk(n) : '', n.dir ? T(n.dir > 0 ? 'sc_net_up' : 'sc_net_down') : ''].filter(Boolean).join(', '));
    }
    /* contour lines around the middle, as on the site's map ground */
    function rings(cx, cy, two) {
      gRings.textContent = '';
      for (var i = 1; i <= 5; i++) {
        var d = '', rx = (two ? W * 0.085 : 44) * i, ry = Math.min(H * 0.1, 62) * i;
        for (var k = 0; k <= 72; k++) {
          var a = k / 72 * Math.PI * 2, f = 1 + 0.05 * Math.sin(3 * a + i * 0.7) + 0.035 * Math.sin(5 * a - i * 1.1);
          d += (k ? 'L' : 'M') + (cx + Math.cos(a) * rx * f).toFixed(1) + ' ' + (cy + Math.sin(a) * ry * f).toFixed(1);
        }
        svg('path', {d: d + 'Z'}, gRings);
      }
    }

    /* ---------- the panel ---------- */
    function strength(n) {
      return n.cls === 'same' ? T('sc_net_same') : T('lbl_' + n.cls);
    }
    function risk(n) {
      var r = n.row;
      return !r || r.rr == null ? '' : ctx.fmt(r.rr) + (r.lo != null && r.hi != null ? ' (' + ctx.fmt(r.lo) + '\u2013' + ctx.fmt(r.hi) + ')' : '');
    }
    function about(n, other) {                       /* n: the entry; other: the one it is linked to, or null for the card's own */
      var r = rec(n.t, n.id);
      panel.textContent = '';
      var k = el('p', 'sc-kind label', T('sc_kind_' + n.t)), m = el('span', 'sc-kind-m');
      if (n.t === 'e') m.appendChild(ctx.sw(GKEY[r[1]]));
      m.appendChild(document.createTextNode(n.t === 'e' ? ctx.grp(r[1]) : r[1]));
      k.appendChild(m);
      panel.appendChild(k);
      var hd = el('h4', 'sc-net-name', n.name);
      hd.tabIndex = -1;
      panel.appendChild(hd);
      if (other) {
        var b = el('div', 'sc-net-link ' + other.cls), s = el('p', 'sc-net-str');
        b.appendChild(el('p', 'sc-net-with', T('sc_net_with', {name: other.name})));
        s.appendChild(ctx.swl(other.cls));
        s.appendChild(document.createTextNode(strength(other) + (other.unv ? ' \u00b7 ' + T('sc_unverified') : '')));
        b.appendChild(s);
        var v = risk(other);
        if (v) b.appendChild(el('p', 'sc-net-rr', T('sc_net_rr', {v: v})));
        if (other.dir) b.appendChild(el('p', 'sc-net-rr', (other.dir > 0 ? '\u2191 ' : '\u2193 ') + T(other.dir > 0 ? 'sc_net_up' : 'sc_net_down')));
        if (other.cls !== 'same') b.appendChild(el('p', 'sc-net-says', T('lbl_' + other.cls + '_says')));
        panel.appendChild(b);
      }
      if (n.t === 'e' && r[3] && n.key !== start.key) panel.appendChild(el('p', 'sc-net-desc', r[3]));
      if (n.key !== start.key || other) {
        var sm = el('p', 'sc-net-sum');
        if (n.t === 'e') sm.appendChild(el('b', '', T('sc_e_cancers')));
        sm.appendChild(document.createTextNode(ctx.sum(n.t, n.id)));
        panel.appendChild(sm);
      }
      if (n.key !== start.key) {
        var a = el('a', 'sc-net-open', T('sc_net_open'));
        a.href = ctx.to(n.t, n.id, n.name);
        panel.appendChild(a);
      } else if (!other) {                            /* nothing chosen yet: how to use the picture */
        var mice = window.matchMedia && matchMedia('(hover: hover)').matches, ways = el('ul', 'sc-net-how');
        [mice ? 'sc_net_hover' : '', 'sc_net_note', 'sc_net_size'].forEach(function (w) { if (w) ways.appendChild(el('li', '', T(w))); });
        panel.appendChild(ways);
      }
    }
    /* the link as seen from the far end: the strength of n, the name of the entry it leads to */
    function seen(n, name) { return {name: name, cls: n.cls, unv: n.unv, row: n.row, dir: n.dir}; }
    function resting() {
      var p = trail.length > 1 ? trail[trail.length - 2] : null, e = p && list.filter(function (n) { return n.key === p.key; })[0];
      about(focus, e ? seen(e, p.name) : null);
    }
    function hot(o) {
      if (!live[o.k]) return;
      Array.prototype.forEach.call(S.querySelectorAll('.is-hot'), function (x) { x.classList.remove('is-hot'); });
      S.classList.add('has-hot');
      o.g.classList.add('is-hot');
      o.e.classList.add('is-hot');
      gEdges.appendChild(o.e);
      about(o.n, seen(o.n, focus.name));
    }
    function cool() {
      if (!S.classList.contains('has-hot')) return;
      S.classList.remove('has-hot');
      Array.prototype.forEach.call(S.querySelectorAll('.is-hot'), function (x) { x.classList.remove('is-hot'); });
      resting();
    }
    stage.addEventListener('pointerleave', function (ev) { if (ev.pointerType === 'mouse') cool(); });

    /* ---------- moving about ---------- */
    function walk(n, byKey) {
      var at = trail.map(function (x) { return x.key; }).indexOf(n.key);
      trail = at >= 0 ? trail.slice(0, at + 1) : trail.concat([n]);
      focus = at >= 0 ? trail[at] : n;
      list = links(focus.t, focus.id);
      all = false;
      if (list.every(function (x) { return off[x.cls]; })) off = {};
      draw(n.key, true);
      crumbs();
      resting();
      keys();
      if (byKey) panel.querySelector('.sc-net-name').focus({preventScroll: true});
      if (body.getBoundingClientRect().top < 0) body.scrollIntoView({block: 'start', behavior: still && still.matches ? 'auto' : 'smooth'});
    }
    function crumbs() {
      path.textContent = '';
      path.hidden = trail.length < 2;
      var ol = el('ol');
      trail.forEach(function (n, i) {
        var li = el('li'), last = i === trail.length - 1, b = el(last ? 'span' : 'button', '', n.name);
        if (last) b.setAttribute('aria-current', 'true');
        else { b.type = 'button'; b.addEventListener('click', function () { walk(n, true); }); }
        li.appendChild(b);
        ol.appendChild(li);
      });
      path.appendChild(ol);
    }
    /* the key doubles as the filter: one button per strength found among the links */
    function keys(held) {
      foot.textContent = '';
      var n = {}, seq = ['est', 'sus'].concat(GRADE), v = shown(), bar = el('div', 'sc-net-key');
      list.forEach(function (x) { n[x.cls] = (n[x.cls] || 0) + 1; });
      seq = seq.filter(function (c) { return n[c]; });
      bar.setAttribute('role', 'group');
      bar.setAttribute('aria-label', T('sc_net_filter'));
      seq.forEach(function (c) {
        var b = el('button', 'sc-net-k' + (off[c] ? ' is-off' : ''));
        b.type = 'button';
        b.setAttribute('aria-pressed', off[c] ? 'false' : 'true');
        b.appendChild(ctx.swl(c));
        b.appendChild(document.createTextNode(T('lbl_' + c) + ' '));
        b.appendChild(el('span', 'sc-chip-m', String(n[c])));
        b.addEventListener('click', function () {
          off[c] = !off[c];
          if (seq.every(function (x) { return off[x]; })) seq.forEach(function (x) { off[x] = x === c; });     /* never an empty picture: the others come back */
          draw(null, true);
          keys(c);
        });
        bar.appendChild(b);
        if (held === c) setTimeout(function () { b.focus({preventScroll: true}); }, 0);
      });
      foot.appendChild(bar);
      if (list.some(function (x) { return x.dir; })) foot.appendChild(el('p', 'sc-net-dirs', '\u2191 ' + T('sc_net_up') + '\u2003\u2193 ' + T('sc_net_down')));
      if (v.over) {
        var p = el('p', 'sc-net-part', all ? '' : T('sc_net_part', {m: v.part.length, n: v.on.length}) + ' '), b2 = el('button', 'sc-net-all', all ? T('sc_net_less') : T('sc_show_all', {n: v.on.length}));
        b2.type = 'button';
        b2.addEventListener('click', function () { all = !all; draw(null, true); keys(); foot.querySelector('.sc-net-all').focus({preventScroll: true}); });
        p.appendChild(b2);
        foot.appendChild(p);
      }
    }
    /* one tab stop for the picture; the arrow keys move inside it */
    S.addEventListener('keydown', function (ev) {
      var k = ev.target.closest && ev.target.closest('.sc-nd'), at = -1;
      if (!k) return;
      order.forEach(function (x, i) { if (live[x].g === k) at = i; });
      if (at < 0) return;
      var o = live[order[at]], to = null;
      if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); walk(o.n, true); return; }
      if (ev.key === 'ArrowDown') to = order[Math.min(order.length - 1, at + 1)];
      else if (ev.key === 'ArrowUp') to = order[Math.max(0, at - 1)];
      else if (ev.key === 'Home') to = order[0];
      else if (ev.key === 'End') to = order[order.length - 1];
      else if (ev.key === 'ArrowLeft' || ev.key === 'ArrowRight') {
        var right = ev.key === 'ArrowRight', c = live[focus.key].x1;
        to = order.filter(function (x) { return live[x].x1 > c === right; }).sort(function (a, b) { return Math.abs(live[a].y1 - o.y1) - Math.abs(live[b].y1 - o.y1); })[0];
      }
      if (!to) return;
      ev.preventDefault();
      order.forEach(function (x) { live[x].g.setAttribute('tabindex', x === to ? 0 : -1); });
      live[to].g.focus();
    });

    crumbs();
    resting();
    /* drawn once the card stands in the page and its width is known, then again at every new width */
    var seenW = 0;
    new ResizeObserver(function () {
      var w = Math.round(stage.clientWidth);
      if (!w || w === seenW) return;
      var first = !seenW;
      seenW = w;
      draw(null, first);
      keys();
    }).observe(stage);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { if (seenW) { font = ''; draw(null, false); } });
    return box;
  };
})();
