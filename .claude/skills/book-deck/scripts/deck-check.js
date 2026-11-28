// Deck layout checker. Load this script in a deck page, then run `await deckCheck()`.
// It walks every slide (via the #sN hash), and reports, per slide:
//   svgOverlap  - two SVG <text> labels whose boxes intersect
//   svgClip     - an SVG <text> label that leaves its <svg> box (gets cut off)
//   htmlOverlap - two HTML text blocks whose boxes intersect
//   overflowX   - an element whose content is wider than its box (horizontal clipping)
//   scrolls     - the slide needs vertical scrolling at this viewport (info, not a defect)
window.deckCheck = async function (opts) {
  opts = opts || {};
  var tol = opts.tolerance == null ? 1.5 : opts.tolerance;
  var slides = Array.prototype.slice.call(document.querySelectorAll('.slide'));
  var sleep = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };
  // Two boxes collide when their intersection covers more than a quarter of the smaller box.
  // Stacked lines of a two-line caption touch by a pixel or two; that is not a collision.
  var inter = function (a, b) {
    var w = Math.min(a.right, b.right) - Math.max(a.left, b.left);
    var h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
    if (w <= tol || h <= tol) return null;
    var small = Math.min(a.width * a.height, b.width * b.height);
    return (w * h > 0.25 * small) ? { w: Math.round(w), h: Math.round(h) } : null;
  };
  var vis = function (r) { return r.width > 0 && r.height > 0; };
  var label = function (el) { return (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40); };
  var report = [];
  for (var i = 0; i < slides.length; i++) {
    location.hash = 's' + (i + 1);
    await sleep(opts.wait || 120);
    var s = slides[i], issues = [];
    // 1. SVG text vs text, and text leaving the svg box
    s.querySelectorAll('svg').forEach(function (svg) {
      var sr = svg.getBoundingClientRect();
      if (!vis(sr)) return;
      var texts = Array.prototype.slice.call(svg.querySelectorAll('text')).map(function (t) { return { el: t, r: t.getBoundingClientRect() }; }).filter(function (t) { return vis(t.r); });
      texts.forEach(function (t) {
        if (t.r.left < sr.left - tol || t.r.right > sr.right + tol || t.r.top < sr.top - tol || t.r.bottom > sr.bottom + tol)
          issues.push({ type: 'svgClip', a: label(t.el), by: Math.round(Math.max(sr.left - t.r.left, t.r.right - sr.right, sr.top - t.r.top, t.r.bottom - sr.bottom)) });
      });
      for (var a = 0; a < texts.length; a++) for (var b = a + 1; b < texts.length; b++) {
        var x = inter(texts[a].r, texts[b].r);
        if (x) issues.push({ type: 'svgOverlap', a: label(texts[a].el), b: label(texts[b].el), by: x.w + 'x' + x.h });
      }
    });
    // 2. HTML text blocks overlapping each other (ignores ancestor/descendant pairs)
    var blocks = Array.prototype.slice.call(s.querySelectorAll('h1,h2,h3,p,figcaption,li,button,.lbl,td,th')).map(function (e) { return { el: e, r: e.getBoundingClientRect() }; }).filter(function (e) { return vis(e.r) && label(e.el); });
    for (var a2 = 0; a2 < blocks.length; a2++) for (var b2 = a2 + 1; b2 < blocks.length; b2++) {
      var A = blocks[a2], B = blocks[b2];
      if (A.el.contains(B.el) || B.el.contains(A.el)) continue;
      var x2 = inter(A.r, B.r);
      if (x2) issues.push({ type: 'htmlOverlap', a: label(A.el), b: label(B.el), by: x2.w + 'x' + x2.h });
    }
    // 3. horizontal overflow inside any element of the slide
    s.querySelectorAll('*').forEach(function (e) {
      if (e.closest('svg')) return;
      var cs = getComputedStyle(e);
      if (cs.overflowX === 'auto' || cs.overflowX === 'scroll') return;
      if (e.scrollWidth > e.clientWidth + 2 && e.clientWidth > 0) issues.push({ type: 'overflowX', a: (e.className && e.className.baseVal === undefined ? e.className : e.tagName.toLowerCase()) + ': ' + label(e), by: e.scrollWidth - e.clientWidth });
    });
    var scrolls = s.scrollHeight > s.clientHeight + 4;
    report.push({ slide: i + 1, where: s.dataset.where || '', scrolls: scrolls, issues: issues });
  }
  location.hash = 's1';
  var totals = report.reduce(function (n, r) { return n + r.issues.length; }, 0);
  return { viewport: window.innerWidth + 'x' + window.innerHeight, slides: slides.length, totalIssues: totals, scrolling: report.filter(function (r) { return r.scrolls; }).map(function (r) { return r.slide; }), problems: report.filter(function (r) { return r.issues.length; }) };
};
