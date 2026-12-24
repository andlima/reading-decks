#!/usr/bin/env bash
# Click every button and chapter link of a deck in headless Chromium.
#
# Usage: check_controls.sh <deck.html>
#
# For each slide with [data-switch] buttons or links it checks that the button is
# reachable (not under the viewer's click zones), shows exactly its own panes,
# leaves the slide where it is, and that every state stays above the footer and
# inside the right margin; links must land on the slide they name. Prints
# "no problems" or a list, and exits 1 on problems. Run it with Claude Code's
# sandbox disabled, like shoot.sh.
set -euo pipefail
deck=$(realpath "$1"); tmp=$(mktemp -d); srv=
trap 'kill $srv 2>/dev/null; rm -rf "$tmp"' EXIT
cat > "$tmp/controls.js" <<'JS'
const out = [], bad = [];
const finish = m => { const p = document.createElement('pre'); p.id = 'RESULT'; p.textContent = out.concat(bad.length ? ['PROBLEMS:', ...bad] : ['no problems'], m).join('\n'); document.body.append(p); };
addEventListener('error', e => finish('ERROR ' + e.message));
const wait = ms => new Promise(r => setTimeout(r, ms));
const count = () => +document.getElementById('counter').textContent.split('/')[0];
const go = async n => { location.hash = '#' + n; await wait(50); };
const reach = e => { const r = e.getBoundingClientRect(); const h = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); return h && h.closest('button,a,.nav'); };
(async () => {
  await wait(1000);
  const slides = [...document.querySelectorAll('.stage > section')];
  for (const [i, s] of slides.entries()) {
    const btns = [...s.querySelectorAll('[data-switch]')], links = [...s.querySelectorAll('a[href]')];
    if (!btns.length && !links.length) continue;
    await go(i + 1);
    for (const b of btns) {
      const h = reach(b); if (h !== b) bad.push(`slide ${i + 1} button ${b.dataset.v} not reachable`); else h.click();
      await wait(20);
      const panes = [...document.querySelectorAll(`[data-pane="${b.dataset.switch}"]`)];
      const vis = panes.filter(p => getComputedStyle(p).display !== 'none');
      if (!vis.length || vis.some(p => p.dataset.v !== b.dataset.v) || vis.length !== panes.filter(p => p.dataset.v === b.dataset.v).length) bad.push(`slide ${i + 1} ${b.dataset.v}: wrong panes`);
      if (count() !== i + 1) bad.push(`slide ${i + 1}: click changed slide`);
      // anything past the footer line or the right margin in this state?
      const k = document.querySelector('.stage').getBoundingClientRect(), z = k.width / 1920;
      s.querySelectorAll('p:not(.footer),.card,.glyph,td').forEach(e => { const r = e.getBoundingClientRect(); if (r.width && ((r.bottom - k.top) / z > 978 || (r.right - k.left) / z > 1794)) bad.push(`slide ${i + 1} ${b.dataset.v}: ${e.tagName}.${e.getAttribute('class')} bottom=${Math.round((r.bottom - k.top) / z)} right=${Math.round((r.right - k.left) / z)}`); });
    }
    for (const a of links) { await go(i + 1); const h = reach(a), want = +a.getAttribute('href').slice(1); if (h !== a) { bad.push(`slide ${i + 1} link ${want} not reachable`); continue; } h.click(); await wait(50); if (count() !== want) bad.push(`link ${want} went to ${count()}`); }
    out.push(`slide ${i + 1}: ${btns.length} buttons, ${links.length} links tested`);
  }
  finish('DONE');
})();
JS
sed 's#^</body>#<script src="controls.js"></script></body>#' "$deck" > "$tmp/t.html"
port=$(( 20000 + RANDOM % 20000 ))
python3 -m http.server "$port" --bind 127.0.0.1 --directory "$tmp" >/dev/null 2>&1 & srv=$!
sleep 0.4
out=$(chromium --headless=new --disable-gpu --hide-scrollbars --window-size=1920,1080 \
  --virtual-time-budget=90000 --dump-dom "http://127.0.0.1:$port/t.html" 2>/dev/null \
  | sed -n '/id="RESULT"/,/<\/pre>/p' | sed 's/<[^>]*>//g')
echo "$out"
grep -q '^no problems' <<<"$out"
