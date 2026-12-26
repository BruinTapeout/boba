/* boba Regressions page. Reads the nightly summaries that infra/regress/publish.py
   pushes to the boba-results repo, and draws them. No libraries: plain DOM and SVG.
   Every name and message from the data goes in with textContent, never innerHTML. */
(function () {
  "use strict";

  var SVGNS = "http://www.w3.org/2000/svg";
  var NIGHTS = 30;
  var MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");

  function h(tag, attrs) {
    var e = document.createElement(tag);
    setAttrs(e, attrs);
    for (var i = 2; i < arguments.length; i++) add(e, arguments[i]);
    return e;
  }
  function s(tag, attrs) {
    var e = document.createElementNS(SVGNS, tag);
    setAttrs(e, attrs);
    return e;
  }
  function setAttrs(e, attrs) {
    for (var k in attrs || {}) {
      if (attrs[k] == null) continue;
      if (k === "text") e.textContent = attrs[k];
      else e.setAttribute(k, attrs[k]);
    }
  }
  function add(e, kid) {
    if (kid == null || kid === false) return;
    if (Array.isArray(kid)) kid.forEach(function (k) { add(e, k); });
    else e.append(kid.nodeType ? kid : document.createTextNode(String(kid)));
  }

  function day(id) {
    var p = String(id).split(/[-.]/);
    return MON[+p[1] - 1] + " " + +p[2] + (p[3] ? " (" + p[3] + ")" : "");
  }
  function when(iso) {
    try {
      return new Intl.DateTimeFormat("en-US", { timeZone: "America/Los_Angeles", month: "short", day: "numeric",
        hour: "numeric", minute: "2-digit" }).format(new Date(iso)) + " PT";
    } catch (e) { return iso; }
  }
  function pct(v) { return v == null ? "—" : (Math.round(v * 10) / 10).toFixed(v >= 99.95 || v === 0 ? 0 : 1) + "%"; }
  function mean(xs) {
    xs = xs.filter(function (v) { return v != null; });
    return xs.length ? xs.reduce(function (a, b) { return a + b; }, 0) / xs.length : null;
  }

  function getJSON(url) {
    return fetch(url, { cache: "no-cache" }).then(function (r) {
      if (!r.ok) throw new Error(r.status + " " + url);
      return r.json();
    });
  }

  /* ---------- derived numbers ---------- */

  function nightTotals(run) {
    var t = 0, p = 0, code = [], func = [];
    Object.keys(run.bundles).forEach(function (k) {
      var b = run.bundles[k];
      t += b.total; p += b.passed;
      if (b.code != null) code.push(b.code);
      if (b.functional != null) func.push(b.functional);
    });
    return { id: run.id, total: t, passed: p, rate: t ? 100 * p / t : null, code: mean(code), functional: mean(func),
      commit: run.commit };
  }

  function bundleRows(latest, nights, bundles) {
    var known = {};
    bundles.forEach(function (b) { known[b.slug] = b; });
    return Object.keys(latest.bundles).map(function (slug) {
      var b = latest.bundles[slug], tests = b.tests || [];
      var passed = tests.filter(function (t) { return t.status === "pass"; }).length;
      var meta = known[slug] || { slug: slug, name: slug, group: "Other", page: null };
      var trend = nights.map(function (n) {
        var x = n.bundles[slug];
        return x ? { rate: x.total ? 100 * x.passed / x.total : null, code: x.code, functional: x.functional } : null;
      });
      var cov = b.coverage || {};
      return { meta: meta, total: tests.length, passed: passed, failed: tests.length - passed,
        rate: tests.length ? 100 * passed / tests.length : null, code: cov.code, functional: cov.functional, trend: trend };
    });
  }

  /* ---------- pieces ---------- */

  function icon(kind) {
    var g = s("svg", { width: 14, height: 14, viewBox: "0 0 16 16", "aria-hidden": "true", class: "rg-icon rg-icon-" + kind });
    g.append(s("circle", { cx: 8, cy: 8, r: 7 }));
    if (kind === "crit") g.append(s("path", { d: "M5.5 5.5l5 5m0-5l-5 5" }));
    else g.append(s("path", { d: "M4.8 8.3l2.2 2.2 4.2-4.6" }));
    return g;
  }

  function delta(now, before, unit, since) {
    if (now == null || before == null) return null;
    var d = Math.round((now - before) * 10) / 10;
    if (d === 0) return h("span", { class: "rg-delta", text: "no change vs " + since });
    var up = d > 0;
    return h("span", { class: "rg-delta " + (up ? "rg-up" : "rg-down"),
      text: (up ? "▲ +" : "▼ ") + d.toFixed(1) + unit + " vs " + since });
  }

  function tile(label, value, sub, extra) {
    return h("div", { class: "rg-tile" }, h("span", { class: "rg-tile-label", text: label }),
      h("b", { class: "rg-tile-value" }, value), sub ? h("span", { class: "rg-tile-sub", text: sub }) : null, extra);
  }

  function lineKey(cls) { return h("span", { class: "rg-key " + cls, "aria-hidden": "true" }); }

  function dataTable(heads, rows) {
    return h("details", { class: "rg-data" }, h("summary", { text: "Show data" }),
      h("div", { class: "rg-scroll" }, h("table", { class: "rg-table" },
        h("thead", {}, h("tr", {}, heads.map(function (t) { return h("th", { text: t }); }))),
        h("tbody", {}, rows.map(function (r) { return h("tr", {}, r.map(function (c) { return h("td", { text: c }); })); })))));
  }

  /* A line chart on a 0-100% scale with a crosshair tooltip. One y-axis only. */
  function lineChart(cfg) {
    var wrap = h("div", { class: "rg-plot", tabindex: "0", "aria-label": cfg.aria + ". Use the arrow keys to step through nights." });
    var tip = h("div", { class: "rg-tip", role: "status" });
    tip.hidden = true;
    var svg = null, idx = null, geo = null;

    function draw() {
      var W = Math.max(300, wrap.clientWidth), H = 220, m = { l: 40, r: cfg.series.length > 1 ? 124 : 56, t: 12, b: 28 };
      var n = cfg.xs.length, pw = W - m.l - m.r, ph = H - m.t - m.b;
      var x = function (i) { return m.l + (n <= 1 ? pw : i * pw / (n - 1)); };
      var y = function (v) { return m.t + (1 - v / 100) * ph; };
      geo = { x: x, y: y, m: m, W: W, n: n };
      var g = s("svg", { width: W, height: H, viewBox: "0 0 " + W + " " + H, role: "img", "aria-label": cfg.aria });
      [0, 25, 50, 75, 100].forEach(function (v) {
        g.append(s("line", { x1: m.l, x2: W - m.r, y1: y(v), y2: y(v), class: v === 0 ? "rg-base" : "rg-grid" }));
        g.append(s("text", { x: m.l - 8, y: y(v) + 4, "text-anchor": "end", class: "rg-tick", text: v + "%" }));
      });
      [0, Math.floor((n - 1) / 2), n - 1].filter(function (v, i, a) { return v >= 0 && a.indexOf(v) === i; })
        .forEach(function (i) {
          g.append(s("text", { x: x(i), y: H - 8, "text-anchor": n <= 1 ? "end" : i === 0 ? "start" : i === n - 1 ? "end" : "middle",
            class: "rg-tick", text: day(cfg.xs[i]) }));
        });
      if (cfg.target != null) {
        g.append(s("line", { x1: m.l, x2: W - m.r, y1: y(cfg.target), y2: y(cfg.target), class: "rg-ref" }));
        g.append(s("text", { x: W - m.r + 8, y: y(cfg.target) + 4, class: "rg-ref-label", text: "Target " + cfg.target + "%" }));
      }
      var ends = [];
      cfg.series.forEach(function (se) {
        var d = "", pen = false, last = null;
        se.vals.forEach(function (v, i) {
          if (v == null) { pen = false; return; }
          d += (pen ? "L" : "M") + x(i).toFixed(1) + " " + y(v).toFixed(1);
          pen = true; last = i;
        });
        if (d) g.append(s("path", { d: d, class: "rg-line " + se.cls }));
        if (last != null) {
          g.append(s("circle", { cx: x(last), cy: y(se.vals[last]), r: 4, class: "rg-dot " + se.cls }));
          ends.push({ y: y(se.vals[last]), x: x(last), text: (cfg.series.length > 1 ? se.name + " " : "") + pct(se.vals[last]) });
        }
      });
      var apart = ends.length < 2 || Math.abs(ends[0].y - ends[1].y) >= 16;
      if (apart) ends.forEach(function (e) {
        g.append(s("text", { x: e.x + 10, y: e.y + 4, class: "rg-end", text: e.text }));
      });
      var hair = s("line", { y1: m.t, y2: H - m.b, class: "rg-hair" });
      hair.style.display = "none";
      g.append(hair);
      var dots = cfg.series.map(function (se) {
        var c = s("circle", { r: 4, class: "rg-dot " + se.cls });
        c.style.display = "none";
        g.append(c);
        return c;
      });
      var hit = s("rect", { x: m.l - 6, y: m.t, width: pw + 12, height: ph, class: "rg-hit" });
      g.append(hit);
      hit.addEventListener("pointermove", function (ev) {
        var r = g.getBoundingClientRect(), px = (ev.clientX - r.left) * (W / r.width);
        show(n <= 1 ? 0 : Math.max(0, Math.min(n - 1, Math.round((px - m.l) / (pw / (n - 1))))));
      });
      hit.addEventListener("pointerleave", hide);
      geo.hair = hair; geo.dots = dots;
      if (svg) svg.replaceWith(g); else wrap.prepend(g);
      svg = g;
      if (idx != null) show(idx);
    }

    function show(i) {
      if (!geo) return;
      idx = i;
      var x = geo.x(i);
      geo.hair.setAttribute("x1", x); geo.hair.setAttribute("x2", x); geo.hair.style.display = "";
      cfg.series.forEach(function (se, k) {
        var v = se.vals[i], c = geo.dots[k];
        if (v == null) { c.style.display = "none"; return; }
        c.setAttribute("cx", x); c.setAttribute("cy", geo.y(v)); c.style.display = "";
      });
      tip.replaceChildren();
      add(tip, [h("div", { class: "rg-tip-head", text: day(cfg.xs[i]) }),
        cfg.series.map(function (se) {
          return h("div", { class: "rg-tip-row" }, lineKey(se.cls), h("b", { text: pct(se.vals[i]) }),
            h("span", { text: se.name }));
        }),
        (cfg.extra ? cfg.extra(i) : []).map(function (t) { return h("div", { class: "rg-tip-note", text: t }); })]);
      tip.hidden = false;
      var left = x * (wrap.clientWidth / geo.W) + 14;
      if (left + tip.offsetWidth > wrap.clientWidth) left = Math.max(0, left - tip.offsetWidth - 28);
      tip.style.left = left + "px";
    }
    function hide() {
      idx = null; tip.hidden = true;
      if (geo) { geo.hair.style.display = "none"; geo.dots.forEach(function (c) { c.style.display = "none"; }); }
    }

    wrap.addEventListener("focus", function () { show(idx == null ? cfg.xs.length - 1 : idx); });
    wrap.addEventListener("blur", hide);
    wrap.addEventListener("keydown", function (ev) {
      if (ev.key !== "ArrowLeft" && ev.key !== "ArrowRight") return;
      ev.preventDefault();
      var i = idx == null ? cfg.xs.length - 1 : idx + (ev.key === "ArrowRight" ? 1 : -1);
      show(Math.max(0, Math.min(cfg.xs.length - 1, i)));
    });
    wrap.append(tip);
    requestAnimationFrame(draw);
    var w0 = 0;
    new ResizeObserver(function () { if (wrap.clientWidth !== w0) { w0 = wrap.clientWidth; draw(); } }).observe(wrap);
    return wrap;
  }

  /* A tiny trend line for a table cell: same 0-100% scale in every row. */
  function spark(series, title) {
    var W = 88, H = 24, n = series[0].vals.length;
    var x = function (i) { return 2 + (n <= 1 ? W - 4 : i * (W - 4) / (n - 1)); };
    var y = function (v) { return 2 + (1 - v / 100) * (H - 4); };
    var g = s("svg", { width: W, height: H, viewBox: "0 0 " + W + " " + H, role: "img", "aria-label": title, class: "rg-spark" });
    g.append(s("title", { text: title }));
    series.forEach(function (se) {
      var d = "", pen = false, last = null;
      se.vals.forEach(function (v, i) {
        if (v == null) { pen = false; return; }
        d += (pen ? "L" : "M") + x(i).toFixed(1) + " " + y(v).toFixed(1); pen = true; last = i;
      });
      if (d) g.append(s("path", { d: d, class: "rg-line rg-thin " + se.cls }));
      if (last != null) g.append(s("circle", { cx: x(last), cy: y(se.vals[last]), r: 2.5, class: "rg-dot rg-small " + se.cls }));
    });
    return g;
  }

  function trendText(name, vals, ids) {
    var pts = vals.map(function (v, i) { return v == null ? null : [v, ids[i]]; }).filter(Boolean);
    if (!pts.length) return name + ": no data";
    var a = pts[0], b = pts[pts.length - 1];
    return name + ": " + pct(a[0]) + " on " + day(a[1]) + ", " + pct(b[0]) + " on " + day(b[1]);
  }

  /* ---------- the page ---------- */

  function render(root, latest, history, bundles, sample) {
    var nights = history.runs.slice(-NIGHTS);
    var tot = nights.map(nightTotals);
    var now = tot[tot.length - 1], prev = tot.length > 1 ? tot[tot.length - 2] : null;
    var since = prev ? day(prev.id) : "";
    var ids = nights.map(function (n) { return n.id; });
    var target = parseFloat(root.dataset.coverageTarget);
    target = isFinite(target) ? target : null;
    var run = latest.run, failed = now.total - now.passed;
    var out = [];

    if (sample) out.push(h("div", { class: "rg-banner" }, h("b", { text: "Sample data. " }),
      "These numbers are made up, to preview this page. ", h("a", { href: location.pathname, text: "Show live results" })));

    out.push(h("p", { class: "rg-run" }, "Last run ", h("b", { text: when(run.finished) }), " · commit ",
      h("a", { href: "https://github.com/BruinTapeout/boba/commit/" + run.commit, text: String(run.commit).slice(0, 7) }),
      " · " + now.total + " tests in " + Object.keys(latest.bundles).length + " bundles"));

    out.push(h("div", { class: "rg-tiles" },
      tile("Tests passing", String(now.passed), "of " + now.total + " · " + pct(now.rate), delta(now.rate, prev && prev.rate, " pts", since)),
      tile("Tests failing", [failed ? icon("crit") : icon("good"), " " + failed], failed ? "need triage" : "all green", null),
      tile("Code coverage", pct(now.code), "average across bundles", delta(now.code, prev && prev.code, " pts", since)),
      tile("Functional coverage", pct(now.functional), "average across bundles", delta(now.functional, prev && prev.functional, " pts", since))));

    out.push(h("section", { class: "rg-card" }, h("h2", { text: "Pass rate" }),
      h("p", { class: "rg-sub", text: "Share of tests passing each night, last " + nights.length + " nights" }),
      lineChart({ xs: ids, aria: "Pass rate by night", series: [{ name: "Pass rate", cls: "rg-s1", vals: tot.map(function (t) { return t.rate; }) }],
        extra: function (i) { return [tot[i].passed + " of " + tot[i].total + " tests", "commit " + String(tot[i].commit).slice(0, 7)]; } }),
      dataTable(["Night", "Passing", "Tests", "Pass rate", "Commit"], tot.map(function (t) {
        return [day(t.id), String(t.passed), String(t.total), pct(t.rate), String(t.commit).slice(0, 7)];
      }))));

    out.push(h("section", { class: "rg-card" }, h("h2", { text: "Coverage" }),
      h("p", { class: "rg-sub", text: "Average across bundles that report coverage, last " + nights.length + " nights" }),
      h("div", { class: "rg-legend" }, lineKey("rg-s1"), h("span", { text: "Code" }), lineKey("rg-s2"), h("span", { text: "Functional" })),
      lineChart({ xs: ids, aria: "Code and functional coverage by night", target: target, series: [
        { name: "Code", cls: "rg-s1", vals: tot.map(function (t) { return t.code; }) },
        { name: "Functional", cls: "rg-s2", vals: tot.map(function (t) { return t.functional; }) }] }),
      dataTable(["Night", "Code", "Functional"], tot.map(function (t) { return [day(t.id), pct(t.code), pct(t.functional)]; }))));

    var rows = bundleRows(latest, nights, bundles);
    var order = {};
    bundles.forEach(function (b, i) { order[b.slug] = i; });
    var groups = [];
    rows.forEach(function (r) { if (groups.indexOf(r.meta.group) < 0) groups.push(r.meta.group); });
    var gorder = bundles.map(function (b) { return b.group; }).filter(function (g, i, a) { return a.indexOf(g) === i; }).concat("Other");
    groups.sort(function (a, b) { return gorder.indexOf(a) - gorder.indexOf(b); });

    var body = [];
    groups.forEach(function (gname) {
      body.push(h("tr", { class: "rg-group" }, h("th", { colspan: 8, scope: "rowgroup", text: gname })));
      rows.filter(function (r) { return r.meta.group === gname; })
        .sort(function (a, b) { return (order[a.meta.slug] || 0) - (order[b.meta.slug] || 0); })
        .forEach(function (r) {
          var rate = r.trend.map(function (t) { return t && t.rate; }),
            code = r.trend.map(function (t) { return t && t.code; }), func = r.trend.map(function (t) { return t && t.functional; });
          body.push(h("tr", {},
            h("th", { scope: "row" }, r.meta.page ? h("a", { href: "../" + r.meta.page, text: r.meta.name }) : r.meta.name),
            h("td", { class: "rg-num", text: String(r.total) }),
            h("td", { class: "rg-num" }, r.failed ? [icon("crit"), " " + r.failed] : "0"),
            h("td", { class: "rg-num", text: pct(r.rate) }),
            h("td", {}, spark([{ cls: "rg-s1", vals: rate }], trendText("Pass rate", rate, ids))),
            h("td", { class: "rg-num", text: pct(r.code) }),
            h("td", { class: "rg-num", text: pct(r.functional) }),
            h("td", {}, spark([{ cls: "rg-s1", vals: code }, { cls: "rg-s2", vals: func }],
              trendText("Code coverage", code, ids) + "; " + trendText("functional coverage", func, ids)))));
        });
    });
    out.push(h("section", { class: "rg-card" }, h("h2", { text: "By bundle" }),
      h("p", { class: "rg-sub", text: "Latest night per bundle. Trends cover the last " + nights.length + " nights on a 0–100% scale." }),
      h("div", { class: "rg-scroll" }, h("table", { class: "rg-table rg-bundles" },
        h("thead", {}, h("tr", {}, ["Bundle", "Tests", "Failing", "Pass rate", "Pass rate trend", "Code", "Functional", "Coverage trend"]
          .map(function (t, i) { return h("th", { scope: "col", class: i && i !== 4 && i !== 7 ? "rg-num" : null, text: t }); }))),
        h("tbody", {}, body)))));

    var missing = bundles.filter(function (b) { return !latest.bundles[b.slug]; });
    if (missing.length) out.push(h("p", { class: "rg-missing" }, h("b", { text: "No tests yet: " }),
      missing.map(function (b, i) { return [i ? ", " : "", h("a", { href: "../" + b.page, text: b.name })]; })));

    root.replaceChildren.apply(root, out);
  }

  function emptyState(root) {
    root.replaceChildren(h("div", { class: "rg-empty" },
      h("p", {}, h("b", { text: "No nightly results yet." }), " They appear here once the server publishes its first nightly run."),
      h("p", {}, h("a", { href: "?sample=1", text: "Preview this page with sample data" }))));
  }

  function init() {
    var root = document.getElementById("boba-regress");
    if (!root || root.dataset.ready) return;
    root.dataset.ready = "1";
    var sample = new URLSearchParams(location.search).has("sample");
    var base = new URL(sample ? root.dataset.sample : root.dataset.results, location.href);
    root.replaceChildren(h("p", { class: "rg-sub", text: "Loading results…" }));
    var bundles = getJSON(new URL(root.dataset.bundles, location.href)).catch(function () { return []; });
    Promise.all([getJSON(new URL("latest.json", base)), getJSON(new URL("history.json", base)), bundles])
      .then(function (r) {
        if (!r[1].runs || !r[1].runs.length) throw new Error("no runs");
        render(root, r[0], r[1], r[2], sample);
      })
      .catch(function () { emptyState(root); });
  }

  if (window.document$ && typeof window.document$.subscribe === "function") window.document$.subscribe(init);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
