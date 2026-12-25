#!/usr/bin/env bash
# Click PT-BR, ES and EN in decks that have the language switch, in headless Chromium.
#
# Usage: check_languages.sh <deck.html>...
#
# In each language it lists slides where text runs under the footer or past the
# right margin, where a .step label is wider than its column, and where diagram
# labels leave their drawing or touch each other. It also checks that going back
# to EN restores the English text. Exits 1 on problems. Run it with Claude
# Code's sandbox disabled, like shoot.sh.
set -euo pipefail
tmp=$(mktemp -d); srv=
trap 'kill $srv 2>/dev/null; rm -rf "$tmp"' EXIT
cat > "$tmp/check.js" <<'JS'
addEventListener('load', async () => {
  await document.fonts.ready; await new Promise(r => setTimeout(r, 600));
  const stage = document.querySelector('.stage'), bad = [];
  const button = l => [...document.querySelectorAll('.languages button')].find(b => b.lang === l);
  const box = e => { const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect(); };
  const look = lang => [...stage.children].forEach((slide, i) => {
    const on = slide.classList.contains('active'); slide.classList.add('active');
    const say = (what, e) => bad.push(`${lang} slide ${i + 1}: ${what}: ${e.textContent.trim().slice(0, 50)}`);
    const foot = slide.querySelector('.footer')?.getBoundingClientRect().top ?? innerHeight;
    for (const e of slide.querySelectorAll('p,td,li,h1,h2,div,figure')) {
      if (e.matches('.footer,.footer *')) continue;
      const r = e.getBoundingClientRect();
      if (r.height && (r.bottom > foot + 1 || r.right > innerWidth * 1794 / 1920)) { say('overflow', e); break; }
    }
    for (const e of slide.querySelectorAll('.step > .n')) {
      const next = e.nextElementSibling;
      if (next && box(e).right > next.getBoundingClientRect().left - 6 && box(e).top < next.getBoundingClientRect().bottom) say('label too wide', e);
    }
    // Diagrams are often <use> of a <symbol>, whose text cannot be measured: expand them for the check.
    const temp = [];
    for (const use of slide.querySelectorAll('svg use')) {
      const sym = document.querySelector(use.getAttribute('href')); if (sym?.tagName !== 'symbol') continue;
      const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
      if (sym.hasAttribute('viewBox')) s.setAttribute('viewBox', sym.getAttribute('viewBox'));
      for (const a of ['x', 'y', 'width', 'height']) if (use.hasAttribute(a)) s.setAttribute(a, use.getAttribute(a));
      s.innerHTML = sym.innerHTML; use.after(s); temp.push(s);
    }
    for (const svg of slide.querySelectorAll('svg')) {
      if (svg.parentElement.closest('svg')) continue;
      const s = svg.getBoundingClientRect(), t = [...svg.querySelectorAll('text')].map(e => [e, e.getBoundingClientRect()]);
      t.forEach(([e, r], k) => {
        if (!r.width) return;
        if (getComputedStyle(svg).overflow !== 'visible' && (r.left < s.left - 1 || r.right > s.right + 1)) say('diagram label cut', e);
        for (const [f, q] of t.slice(k + 1)) if (r.left < q.right + 10 && q.left < r.right + 10 && r.top < q.bottom - 6 && q.top < r.bottom - 6) say('diagram labels touch', f);
      });
    }
    temp.forEach(s => s.remove());
    if (!on) slide.classList.remove('active');
  });
  button('en').click(); const english = stage.textContent; look('en');
  for (const l of ['pt-BR', 'es-419']) { button(l).click(); if (stage.textContent === english) bad.push(l + ': nothing changed'); look(l); }
  button('en').click(); if (stage.textContent !== english) bad.push('EN does not come back');
  document.body.innerHTML = '<pre></pre>';
  document.body.firstChild.textContent = 'RESULT ' + (bad.join('\n  ') || 'ok') + '\nEND';
});
JS
port=$((20000 + RANDOM % 20000)); status=0
for f in "$@"; do
  python3 - "$f" "$tmp" <<'PY'
import sys
from pathlib import Path
deck, tmp = map(Path, sys.argv[1:])
head, tail = deck.read_text().rsplit("</body>", 1)
(tmp / deck.name).write_text(head + '<script src="check.js"></script></body>' + tail)
PY
done
python3 -m http.server $port --bind 127.0.0.1 --directory "$tmp" >/dev/null 2>&1 & srv=$!
sleep .5
for f in "$@"; do
  out=$(chromium --headless=new --disable-gpu --window-size=1920,1080 --virtual-time-budget=8000 --dump-dom "http://127.0.0.1:$port/$(basename "$f")" 2>/dev/null | sed -n '/RESULT/,/END/p' | sed 's/.*RESULT //; /^END/d')
  echo "$(basename "$f"): ${out:-no result}"
  [ "$out" = ok ] || status=1
done
exit $status
