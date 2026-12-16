/* Work and cancer: progressive enhancement, vanilla, no requests except the search index
   (same origin). Without JavaScript every page is fully readable: the jurisdiction
   sections are all visible, the search box is absent from view of use, the private list
   shows a note. Nothing here sends data anywhere; the jurisdiction choice and the private
   list live in localStorage only (every access is wrapped: it can be blocked). */
(function () {
  "use strict";
  document.documentElement.classList.add("js");
  var LS = {
    get: function (k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { window.localStorage.setItem(k, v); } catch (e) { /* blocked */ } },
    del: function (k) { try { window.localStorage.removeItem(k); } catch (e) { /* blocked */ } }
  };
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function norm(s) { return String(s || "").toLowerCase().replace(/œ/g, "oe").replace(/æ/g, "ae").normalize("NFKD").replace(/[̀-ͯ]/g, "").replace(/[-‐-―−]+/g, " "); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }

  /* ---------- jurisdiction switch ---------- */
  var JK = "ed_work_jur", VALID = ["eu", "us", "cn", "other"];
  function applyJur(v) {
    $$(".jur-sec").forEach(function (s) { s.hidden = s.getAttribute("data-jur") !== v; });
    $$(".jur-prompt").forEach(function (p) { p.hidden = !!v; });
    $$(".jur-switch input").forEach(function (r) { r.checked = r.value === v; });
    document.documentElement.setAttribute("data-jur", v || "");
  }
  var sw = $$(".jur-switch");
  if (sw.length || $(".jur-sec")) {
    var cur = LS.get(JK);
    if (VALID.indexOf(cur) < 0) cur = "";
    var def = sw.length ? sw[0].getAttribute("data-default") : "";
    if (!cur && def && VALID.indexOf(def) >= 0) cur = def;     // Chinese pages preselect China
    sw.forEach(function (s) { s.hidden = false; });
    applyJur(cur);
    $$(".jur-switch input").forEach(function (r) {
      r.addEventListener("change", function () { if (r.checked) { LS.set(JK, r.value); applyJur(r.value); } });
    });
  }

  /* ---------- collapsible sections: open in the HTML, closed on a phone, open to print ---------- */
  var dets = $$("details.w-det");
  if (dets.length) {
    var narrow = window.matchMedia("(max-width: 899px)").matches, saved = [];
    if (narrow) dets.forEach(function (d) { d.open = false; });
    window.addEventListener("beforeprint", function () {
      saved = dets.map(function (d) { return d.open; });
      dets.forEach(function (d) { var sec = d.closest("section"); d.open = !(sec && sec.id === "sources"); });
    });
    window.addEventListener("afterprint", function () { dets.forEach(function (d, i) { d.open = saved[i]; }); });
    function openFor(h) { var t = h && document.getElementById(h.slice(1)); var d = t && t.closest && t.closest("details"); if (d) d.open = true; }
    window.addEventListener("hashchange", function () { openFor(location.hash); });
    openFor(location.hash);
  }

  /* ---------- job page: tap a cancer on the figure, see the agents it comes from ---------- */
  var jtbl = $(".j2-tbl"), jfl = $(".j2-filter");
  if (jtbl && jfl) {
    var jrows = $$(".j2-row", jtbl), jlabels = $$("a.bf-l");
    var showSite = function (site, name) {
      jrows.forEach(function (r) { r.hidden = !!site && (" " + (r.getAttribute("data-sites") || "") + " ").indexOf(" " + site + " ") < 0; });
      $$("tbody", jtbl).forEach(function (tb) { tb.hidden = !$$(".j2-row", tb).some(function (r) { return !r.hidden; }); });
      jlabels.forEach(function (l) { l.classList.toggle("on", !!site && l.getAttribute("data-site") === site); });
      jfl.hidden = !site;
      if (site) $("span", jfl).textContent = jfl.getAttribute("data-t") + " " + name;
    };
    jlabels.forEach(function (l) {
      l.addEventListener("click", function () { var t = $("text", l); showSite(l.getAttribute("data-site"), t ? t.textContent : ""); });
    });
    $(".j2-all", jfl).addEventListener("click", function () { showSite(""); });
  }
  var jts = $$("details.j2-t");
  if (jts.length) {
    var jsaved = [];
    window.addEventListener("beforeprint", function () { jsaved = jts.map(function (d) { return d.open; }); jts.forEach(function (d) { d.open = true; }); });
    window.addEventListener("afterprint", function () { jts.forEach(function (d, i) { d.open = jsaved[i]; }); });
  }
  $$(".j2-print").forEach(function (b) { b.hidden = false; b.addEventListener("click", function () { window.print(); }); });

  /* ---------- hub: the search box filters the job index ---------- */
  var box = $("#find.ix-search"), STEM = ["fr", "es", "ru"].indexOf(document.documentElement.lang) < 0;      // the -ing/-er stemming is English
  if (box) {
    var input = $("#wsearch", box), status = $(".ix-status"), data = null, loading = false;
    function shortPh(input) {
      var full = input.getAttribute("placeholder") || "", mq = window.matchMedia ? window.matchMedia("(max-width: 599px)") : null;
      function set() { input.setAttribute("placeholder", mq && mq.matches ? full.split(/[:：]/)[0].trim() : full); }
      set();
      if (mq) { if (mq.addEventListener) mq.addEventListener("change", set); else if (mq.addListener) mq.addListener(set); }
    }
    shortPh(input);
    var irows = $$(".ix-sec li"), isecs = $$(".ix-sec"), byHref = {};
    irows.forEach(function (li) { byHref[$("a", li).getAttribute("href")] = li; });
    var load = function (cb) {
      if (data) return cb();
      if (loading) return;
      loading = true;
      fetch(box.getAttribute("data-index")).then(function (r) { return r.json(); }).then(function (d) {
        d.forEach(function (e) { e._n = norm(e.n); e._k = (e.k || []).map(norm); });
        data = d; loading = false; cb();
      }).catch(function () { loading = false; });
    };
    var score = function (e, toks) {
      var total = 0;
      for (var i = 0; i < toks.length; i++) {
        var t = toks[i], best = 99;
        if (STEM && t.length > 5 && /(ing|ers?)$/.test(t) && !(e._n.indexOf(t) >= 0)) t = t.replace(/(ing|ers?)$/, "");   // welding -> weld
        if (e._n.indexOf(t) === 0) best = 0; else if (e._n.indexOf(t) > 0) best = 1;
        if (best > 1) for (var j = 0; j < e._k.length; j++) {
          var p = e._k[j].indexOf(t);
          if (p === 0 || (p > 0 && e._k[j].charAt(p - 1) === " ")) { best = Math.min(best, 2); }
          else if (p > 0) best = Math.min(best, 3);
        }
        if (best === 99) return -1;
        total += best;
      }
      return total;
    };
    /* a cancer typed in the box: its jobs, the agents behind each link with the evidence for this cancer, and the
       tasks or products where each agent is met. The words come from data-cx, the rows from the index ("l", "j"). */
    var cx = $("#cx"), CX = {}, CX_MAX = 8, jobByUrl = null;
    try { CX = JSON.parse(box.getAttribute("data-cx") || "{}"); } catch (e0) { cx = null; }
    // TODO(human): choose the order of the jobs under a cancer. a and b are {job, rows}: job.n is the job's name,
    // rows is [[row number, "e" | "s"], ...] ("e" = established link, "s" = suspected). Return a negative number
    // to put a first. As it stands: jobs with an established link first, then the jobs with more agents, then by name.
    var cxOrder = function (a, b) {
      var est = function (x) { return x.rows.some(function (r) { return r[1] === "e"; }) ? 0 : 1; };
      return est(a) - est(b) || b.rows.length - a.rows.length || a.job.n.localeCompare(b.job.n, document.documentElement.lang);
    };
    var cxDraw = function (list) {
      if (!cx) return;
      cx.textContent = "";
      cx.hidden = !list.length;
      if (!list.length) return;
      if (!jobByUrl) { jobByUrl = {}; data.forEach(function (e) { if (e.t === "job") jobByUrl[e.u] = e; }); }
      list.slice(0, CX_MAX).forEach(function (c) {
        var jobs = c.j.map(function (p) { return { job: jobByUrl[p[0]], rows: p[1] }; }).filter(function (x) { return x.job && x.job.l; }).sort(cxOrder);
        var d = el("details", "cx-c"), sm = el("summary"), note = el("p", "sub cx-note", CX.note + " "), more = c.u ? el("a", null, CX.table) : null, ul = el("ul", "cx-jobs");
        d.open = list.length === 1;
        sm.appendChild(el("span", "cx-n", c.n));
        sm.appendChild(el("span", "cx-m", (jobs.length === 1 && CX.jobs_one || CX.jobs).replace("{n}", jobs.length)));
        if (more) { more.href = c.u; note.appendChild(more); }
        jobs.forEach(function (x) {
          var li = el("li"), ja = el("a", "cx-job", x.job.n), ags = el("ul", "cx-ags");
          ja.href = x.job.u; li.appendChild(ja);
          x.rows.slice().sort(function (r1, r2) { return (r1[1] === "e" ? 0 : 1) - (r2[1] === "e" ? 0 : 1); }).forEach(function (r) {
            var row = x.job.l[r[0]], ali = el("li", r[1] === "e" ? "est" : "sus"), where = [];
            ali.appendChild(el("span", "mk " + row[1]));
            ali.appendChild(el("span", "cx-a", row[0]));
            ali.appendChild(el("span", "cx-ev", r[1] === "e" ? CX.est : CX.sus));
            if (row[2].length) where.push([CX.tasks, row[2].join(CX.sep || "; ")]);
            if (row[3].length) where.push([CX.products, row[3].join(CX.sep || "; ")]);
            if (!where.length && row[4]) where.push(["", row[4]]);
            where.forEach(function (w2) {
              var sp = el("span", "cx-w");
              if (w2[0]) sp.appendChild(el("span", "k", w2[0] + " "));
              sp.appendChild(document.createTextNode(w2[1])); ali.appendChild(sp);
            });
            ags.appendChild(ali);
          });
          li.appendChild(ags); ul.appendChild(li);
        });
        d.appendChild(sm); d.appendChild(note); d.appendChild(ul); cx.appendChild(d);
      });
      if (list.length > CX_MAX) {
        var pm = el("p", "sub cx-more", CX.more.replace("{n}", list.length - CX_MAX) + " "), all = el("a", null, CX.all);
        all.href = "work/cancers.html"; pm.appendChild(all); cx.appendChild(pm);
      }
    };
    var hint = function (e, toks) {
      for (var j = 0; j < e.k.length; j++) { var k = norm(e.k[j]); if (toks.every(function (t) { return k.indexOf(t) >= 0; }) && norm(e.n).indexOf(toks[0]) < 0) return e.k[j]; }
      return "";
    };
    var apply = function (q) {
      var toks = norm(q).split(/\s+/).filter(Boolean), n = 0, agents = [], cancers = [];
      status.textContent = "";
      if (!toks.length) {
        irows.forEach(function (li) { li.hidden = false; $(".ix-hint", li).textContent = ""; });
        isecs.forEach(function (s2) { s2.hidden = false; });
        cxDraw([]);
        return;
      }
      irows.forEach(function (li) { li.hidden = true; $(".ix-hint", li).textContent = ""; });
      data.forEach(function (e) {
        var sc = score(e, toks);
        if (sc < 0) return;
        if (e.t === "agent") { agents.push(e); return; }
        if (e.t === "cancer") { e._s = sc; cancers.push(e); return; }
        var li = byHref[e.u];
        if (li) { li.hidden = false; n++; $(".ix-hint", li).textContent = hint(e, toks); }
      });
      // the best match first, then the cancer with more jobs; the jobs of every matching cancer stay in the index
      cancers.sort(function (a, b) { return a._s - b._s || b.j.length - a.j.length; });
      cancers.forEach(function (c) { c.j.forEach(function (p) { var li = byHref[p[0]]; if (li && li.hidden) { li.hidden = false; n++; } }); });
      cxDraw(cx ? cancers : []);
      isecs.forEach(function (s2) { s2.hidden = !$$("li", s2).some(function (li) { return !li.hidden; }); });
      status.appendChild(document.createTextNode(n ? (n === 1 && box.getAttribute("data-count-one") || box.getAttribute("data-count")).replace("{n}", n) : box.getAttribute("data-none")));
      if (agents.length) {
        status.appendChild(document.createTextNode(" · " + box.getAttribute("data-agents") + ":"));
        agents.slice(0, 5).forEach(function (e) { var a = el("a", null, e.n); a.href = e.u; status.appendChild(a); });
      }
      if (cx && cancers.length) {
        status.appendChild(document.createTextNode(" · " + CX.cancers + " " + cancers.slice(0, 3).map(function (c) { return c.n; }).join(CX.sep || "; ") + (cancers.length > 3 ? " …" : "")));
      }
    };
    input.addEventListener("input", function () { load(function () { apply(input.value); }); });
    $$(".search-chip", box).forEach(function (b) {
      b.addEventListener("click", function () { input.value = b.getAttribute("data-q"); input.focus(); load(function () { apply(input.value); }); });
    });
    input.addEventListener("keydown", function (ev) {
      if (ev.key === "Enter") {
        var first = irows.filter(function (li) { return !li.hidden; })[0], ans = cx && !cx.hidden && $("summary", cx);
        if (ans && input.value.trim()) { ev.preventDefault(); ans.focus(); ans.scrollIntoView({ block: "nearest" }); }
        else if (first && input.value.trim()) { ev.preventDefault(); window.location.href = $("a", first).href; }
      } else if (ev.key === "Escape") { input.value = ""; if (data) apply(""); }
    });
    if (input.value) load(function () { apply(input.value); });
  }

  /* ---------- the private list for the doctor ---------- */
  var app = $("#pl-app");
  if (app) {
    var JOBS = JSON.parse($("#pl-jobs-data").textContent), STR = JSON.parse($("#pl-str").textContent);
    var byName = {}; Object.keys(JOBS).forEach(function (id) { byName[norm(JOBS[id].n)] = id; (JOBS[id].s || []).forEach(function (x) { if (!byName[norm(x)]) byName[norm(x)] = id; }); });
    var LK = "ed_work_list", KK = "ed_work_keep", items = [];
    var form = $("#pl-form"), olist = $("#pl-items"), empty = $("#pl-empty"), keep = $("#pl-keep"), nojs = $("noscript", app);
    keep.checked = LS.get(KK) === "1";
    if (keep.checked) { try { items = JSON.parse(LS.get(LK) || "[]"); if (!Array.isArray(items)) items = []; } catch (e) { items = []; } }
    function save() { if (keep.checked) LS.set(LK, JSON.stringify(items)); else LS.del(LK); }
    function line(parent, label, text) { if (!text) return; var p = el("p", "sub"); p.appendChild(el("span", "k", label + " ")); p.appendChild(document.createTextNode(text)); parent.appendChild(p); }
    function draw() {
      olist.textContent = "";
      empty.hidden = items.length > 0;
      items.forEach(function (it, i) {
        var li = el("li"), h = el("b", null, it.job); li.appendChild(h);
        var j = it.id && JOBS[it.id];
        if (j && j.a.length) { li.appendChild(document.createTextNode(" ")); var a = el("a", null, "(" + STR.job_page + ")"); a.href = j.u; a.className = "pl-link"; li.appendChild(a); }
        line(li, STR.years_l, [it.from, it.to].filter(Boolean).join(" – "));
        line(li, STR.tasks_l, it.tasks); line(li, STR.products_l, it.products); line(li, STR.prot_l, it.prot);
        if (j && j.a.length) {
          li.appendChild(el("p", "k", STR.agents_h));
          var ul = el("ul", "pl-agents"); j.a.forEach(function (g) { var l = el("li"), x = el("a", null, g[0]); x.href = g[2]; l.appendChild(x); l.appendChild(document.createTextNode(" — " + g[1])); ul.appendChild(l); });
          li.appendChild(ul); li.appendChild(el("p", "sub", STR.general));
        } else { li.appendChild(el("p", "sub", STR.none_listed)); }
        var rm = el("button", "pl-rm", STR.remove); rm.type = "button"; rm.setAttribute("data-i", i); li.appendChild(rm);
        olist.appendChild(li);
      });
    }
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var f = form.elements, name = f.job.value.trim(); if (!name) return;
      items.push({ job: name, id: byName[norm(name).trim()] || null, from: f.from.value.trim(), to: f.to.value.trim(), tasks: f.tasks.value.trim(), products: f.products.value.trim(), prot: f.prot.value.trim() });
      save(); draw(); form.reset(); f.job.focus();
    });
    olist.addEventListener("click", function (ev) { var b = ev.target.closest(".pl-rm"); if (b) { items.splice(+b.getAttribute("data-i"), 1); save(); draw(); } });
    $("#pl-clear").addEventListener("click", function () { if (!items.length || window.confirm(STR.confirm)) { items = []; LS.del(LK); draw(); } });
    $("#pl-printbtn").addEventListener("click", function () { window.print(); });
    keep.addEventListener("change", function () { LS.set(KK, keep.checked ? "1" : "0"); save(); });
    if (nojs) nojs.hidden = true;
    form.hidden = false; draw();
  }
})();

/* === agent pages: start === */
/* agents index: the search box filters the rows (the hub's script filters jobs, so this page has its own) */
(function () {
  "use strict";
  var box = document.querySelector("#find.ag-search");
  if (!box) return;
  function norm(s) { return String(s || "").toLowerCase().replace(/œ/g, "oe").replace(/æ/g, "ae").normalize("NFKD").replace(/[̀-ͯ]/g, "").replace(/[-‐-―−]+/g, " "); }
  var input = box.querySelector("#wsearch"), status = document.querySelector(".ix-status"), data = null, loading = false;
  function shortPh(input) {
    var full = input.getAttribute("placeholder") || "", mq = window.matchMedia ? window.matchMedia("(max-width: 599px)") : null;
    function set() { input.setAttribute("placeholder", mq && mq.matches ? full.split(/[:：]/)[0].trim() : full); }
    set();
    if (mq) { if (mq.addEventListener) mq.addEventListener("change", set); else if (mq.addListener) mq.addListener(set); }
  }
  shortPh(input);
  var secs = Array.prototype.slice.call(document.querySelectorAll(".ix-sec")), rows = {};
  secs.forEach(function (s) { Array.prototype.forEach.call(s.querySelectorAll("li"), function (li) { rows[li.querySelector("a").getAttribute("href")] = li; }); });
  function load(cb) {
    if (data) return cb();
    if (loading) return;
    loading = true;
    fetch(box.getAttribute("data-index")).then(function (r) { return r.json(); }).then(function (d) {
      data = {};
      d.forEach(function (e) { if (e.t === "agent") data[e.u.replace(/^work\//, "")] = [norm(e.n)].concat((e.k || []).map(norm)); });
      loading = false; cb();
    }).catch(function () { loading = false; });
  }
  var best = null;
  function apply(q) {
    var toks = norm(q).split(/\s+/).filter(Boolean), n = 0, full = toks.join(" "), bestR = 9;
    best = null;
    status.textContent = "";
    Object.keys(rows).forEach(function (h) {
      var names = data[h] || [], ok = toks.every(function (t) { return names.some(function (x) { return x.indexOf(t) >= 0; }); });
      rows[h].hidden = toks.length > 0 && !ok;
      if (!rows[h].hidden) {
        n++;
        var nm = names[0] || "", r = !toks.length ? 3 : nm === full ? 0 : nm.indexOf(full) === 0 ? 1 : toks.every(function (t) { return nm.indexOf(t) >= 0; }) ? 2 : 3;
        if (r < bestR) { bestR = r; best = h; }
      }
    });
    secs.forEach(function (s) { s.hidden = !Array.prototype.some.call(s.querySelectorAll("li"), function (li) { return !li.hidden; }); });
    if (toks.length) status.textContent = n ? (n === 1 && box.getAttribute("data-count-one") || box.getAttribute("data-count")).replace("{n}", n) : box.getAttribute("data-none");
  }
  input.addEventListener("input", function () { load(function () { apply(input.value); }); });
  Array.prototype.forEach.call(box.querySelectorAll(".search-chip"), function (b) {
    b.addEventListener("click", function () { input.value = b.getAttribute("data-q"); input.focus(); load(function () { apply(input.value); }); });
  });
  input.addEventListener("keydown", function (ev) {
    if (ev.key === "Enter") {
      var first = best || Object.keys(rows).filter(function (h) { return !rows[h].hidden; })[0];
      if (first && input.value.trim()) { ev.preventDefault(); window.location.href = first; }
    } else if (ev.key === "Escape") { input.value = ""; if (data) apply(""); }
  });
})();
/* === agent pages: end === */

/* === reference pages: start === */
/* Patients page: while the agent pages are not published, the list shows an agent's name without a link. */
(function () {
  "use strict";
  var ol = document.getElementById("pl-items");
  if (!ol || !window.MutationObserver) return;
  function fix() {
    Array.prototype.forEach.call(ol.querySelectorAll(".pl-agents a"), function (a) {
      if (!a.getAttribute("href")) { var s = document.createElement("span"); s.textContent = a.textContent; a.parentNode.replaceChild(s, a); }
    });
  }
  new MutationObserver(fix).observe(ol, { childList: true, subtree: true });
  fix();
})();
/* === reference pages: end === */
