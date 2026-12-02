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
  function norm(s) { return String(s || "").toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, ""); }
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

  /* ---------- hub search ---------- */
  var box = $("#find.w-search");
  if (box) {
    var input = $("#wsearch", box), list = $("#wsearch-list", box), msg = $(".search-msg", box);
    var data = null, loading = false, active = -1, root = box.getAttribute("data-root") || "";
    function load(cb) {
      if (data) return cb();
      if (loading) return;
      loading = true; msg.textContent = box.getAttribute("data-loading");
      fetch(box.getAttribute("data-index")).then(function (r) { return r.json(); }).then(function (d) {
        d.forEach(function (e) { e._n = norm(e.n); e._k = (e.k || []).map(norm); });
        data = d; loading = false; msg.textContent = ""; cb();
      }).catch(function () { loading = false; msg.textContent = ""; });
    }
    function score(e, toks) {
      var total = 0;
      for (var i = 0; i < toks.length; i++) {
        var t = toks[i], best = 99;
        if (t.length > 5 && /(ing|ers?)$/.test(t) && !(e._n.indexOf(t) >= 0)) t = t.replace(/(ing|ers?)$/, "");   // welding -> weld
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
    }
    function hint(e, toks) {
      for (var j = 0; j < e.k.length; j++) { var k = norm(e.k[j]); if (toks.every(function (t) { return k.indexOf(t) >= 0; }) && norm(e.n).indexOf(toks[0]) < 0) return e.k[j]; }
      return "";
    }
    function render(q) {
      list.textContent = ""; active = -1;
      var toks = norm(q).split(/\s+/).filter(Boolean);
      if (!toks.length) { list.hidden = true; input.setAttribute("aria-expanded", "false"); msg.textContent = ""; return; }
      var groups = { job: [], agent: [] };
      data.forEach(function (e) { var s = score(e, toks); if (s >= 0) groups[e.t].push([s, e]); });
      ["job", "agent"].forEach(function (g) { groups[g].sort(function (a, b) { return a[0] - b[0] || a[1].n.localeCompare(b[1].n); }); });
      var any = false;
      [["job", 8, "data-jobs"], ["agent", 5, "data-agents"]].forEach(function (g) {
        var hits = groups[g[0]].slice(0, g[1]);
        if (!hits.length) return;
        any = true;
        var h = el("li", null, box.getAttribute(g[2])); h.setAttribute("role", "presentation"); list.appendChild(h);
        hits.forEach(function (h2) {
          var e = h2[1], li = el("li"), a = el("a"); li.setAttribute("role", "presentation");
          a.href = root + e.u; a.setAttribute("role", "option");
          var left = el("span", null, e.n), hn = hint(e, toks);
          a.appendChild(left);
          var right = el("span", "rs", hn || e.s || ""); a.appendChild(right);
          li.appendChild(a); list.appendChild(li);
        });
      });
      list.hidden = !any; input.setAttribute("aria-expanded", any ? "true" : "false");
      msg.textContent = any ? "" : box.getAttribute("data-none");
    }
    input.addEventListener("input", function () { load(function () { render(input.value); }); });
    input.addEventListener("focus", function () { load(function () { if (input.value) render(input.value); }); });
    $$(".search-chip", box).forEach(function (b) {
      b.addEventListener("click", function () { input.value = b.getAttribute("data-q"); input.focus(); load(function () { render(input.value); }); });
    });
    input.addEventListener("keydown", function (ev) {
      var links = $$("a", list);
      if (ev.key === "ArrowDown" || ev.key === "ArrowUp") {
        if (!links.length) return; ev.preventDefault();
        active = ev.key === "ArrowDown" ? Math.min(active + 1, links.length - 1) : Math.max(active - 1, 0);
        links.forEach(function (a, i) { a.setAttribute("aria-selected", i === active ? "true" : "false"); });
        links[active].scrollIntoView({ block: "nearest" });
      } else if (ev.key === "Enter") {
        var t = links[active >= 0 ? active : 0]; if (t) { ev.preventDefault(); window.location.href = t.href; }
      } else if (ev.key === "Escape") { list.hidden = true; input.setAttribute("aria-expanded", "false"); }
    });
    document.addEventListener("click", function (ev) { if (!box.contains(ev.target)) { list.hidden = true; input.setAttribute("aria-expanded", "false"); } });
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
        if (j) { li.appendChild(document.createTextNode(" ")); var a = el("a", null, "(" + STR.job_page + ")"); a.href = j.u; a.className = "pl-link"; li.appendChild(a); }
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
