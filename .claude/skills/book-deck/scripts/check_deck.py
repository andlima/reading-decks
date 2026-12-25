#!/usr/bin/env python3
"""Lint single-file study decks before publishing.

Usage: check_deck.py <deck.html> [more decks...]   (exit 1 if any deck FAILs)

Checks the publishing rules (publishing.md) and the layout budgets (slide-patterns.md):
  FAIL  raster images or data: URIs (page screenshots are never allowed)
  FAIL  any quoted passage longer than QUOTE_FAIL words
  FAIL  no sources slide (section id="sources")
  FAIL  external resources other than Google Fonts and pinned, SRI-checked KaTeX on jsDelivr
  FAIL  TeX delimiters without KaTeX loaded, or TeX in speaker notes
  FAIL  leftover {{PLACEHOLDER}} or template filler text
  FAIL  duplicate id (a slide id equal to a control id such as "counter" blanks the slide)
  WARN  TeX inside an eyebrow (eyebrows are upper-cased, which garbles the maths)
  WARN  quoted passage longer than QUOTE_WARN words
  WARN  a raw '<' inside TeX (write &lt;; plain-text maths: find_plain_math.py)
  WARN  a slide with more than SLIDE_WORDS visible words (overflow risk)
  WARN  deck outside SLIDES_MIN..SLIDES_MAX slides, or over DECK_WORDS words
  WARN  a slide without speaker notes (<aside>)
"""
import html
import re
import sys
from pathlib import Path

from translate_deck import untranslated

QUOTE_WARN, QUOTE_FAIL = 40, 60
SLIDE_WORDS, DECK_WORDS = 240, 6500
SLIDES_MIN, SLIDES_MAX = 8, 24
FILLER = ["Speaker notes: what to say over this slide", "One or two sentences saying what this unit",
          "A short attributed quotation, one or two sentences at most", "Explain the idea in our words."]


def text(fragment: str) -> str:
    fragment = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", fragment, flags=re.S | re.I)
    return html.unescape(re.sub(r"<[^>]+>", " ", fragment))


def words(s: str) -> int:
    return len(s.split())


def quotes(fragment: str) -> list[str]:
    """Quoted passages: curly-quoted spans in the visible text, plus <blockquote> bodies.
    Straight quotes are ignored on purpose: they appear in markup attributes."""
    found = re.findall(r"“([^”]{20,}?)”", text(fragment), flags=re.S)
    found += [text(b) for b in re.findall(r"<blockquote\b.*?</blockquote>", fragment, flags=re.S | re.I)]
    return [re.sub(r"\s+", " ", q).strip() for q in found]


def check(path: Path) -> bool:
    src = path.read_text(encoding="utf-8")
    fails, warns = [], []
    stage = re.search(r'<div class="stage">(.*?)</div>\s*<div class="nav', src, re.S)
    body = stage.group(1) if stage else src
    slides = re.findall(r"<section\b.*?</section>", body, flags=re.S | re.I)
    if not slides:
        print(f"{path}: FAIL no <section> slides found")
        return False

    if re.search(r"<img\b|<picture\b|data:image/|url\(\s*['\"]?data:", src, re.I):
        fails.append("raster image or data: URI present (no page screenshots in decks)")
    for host in set(re.findall(r"(?:src|href)=[\"']https?://([^/\"']+)", src, re.I)):
        if host not in {"fonts.googleapis.com", "fonts.gstatic.com", "cdn.jsdelivr.net"}:
            fails.append(f"external resource from {host}")
    for tag in re.findall(r"<(?:script|link)\b[^>]*cdn\.jsdelivr\.net[^>]*>", src, re.I):
        if not re.search(r"cdn\.jsdelivr\.net/npm/katex@\d+\.\d+\.\d+/", tag) or "integrity=" not in tag:
            fails.append("jsDelivr allowed only for KaTeX at a pinned version with an integrity (SRI) hash")
    if "\\(" in body or "\\[" in body:
        if "katex.min.js" not in src:
            fails.append("TeX delimiters \\( or \\[ in slides but KaTeX is not loaded")
        for a in re.findall(r"<aside\b.*?</aside>", body, flags=re.S | re.I):
            if "\\(" in a or "\\[" in a:
                fails.append("TeX inside speaker notes (<aside>): notes are shown as plain text, use Unicode there")
                break
        raw_lt = [m.group(0) for m in re.finditer(r"\\\(.*?\\\)|\\\[.*?\\\]", body, re.S) if "<" in m.group(0)]
        if raw_lt:
            warns.append(f"raw '<' inside TeX, write &lt;: {raw_lt[0][:50]}")
    if re.search(r"\{\{[A-Z_]+\}\}", src):
        fails.append("unfilled {{PLACEHOLDER}}")
    for f in FILLER:
        if f in src:
            fails.append(f"template filler text left in: “{f[:40]}…”")
    ids = re.findall(r'\bid="([^"]+)"', re.sub(r"<svg\b.*?</svg>", " ", src, count=1, flags=re.S))
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        fails.append(f"duplicate id(s) {', '.join(dup)}: rename the slide's section id")
    eyebrow_tex = [m for m in re.findall(r'<p class="eyebrow">(.*?)</p>', body, re.S) if "\\(" in m]
    if eyebrow_tex:
        warns.append(f"TeX inside an eyebrow (upper-cased, garbles maths): {eyebrow_tex[0][:50]}")
    if not re.search(r'<section[^>]+id="sources"', src):
        fails.append('no sources slide (section id="sources")')

    total, no_notes = 0, []
    for i, s in enumerate(slides, 1):
        visible = re.sub(r"<aside\b.*?</aside>", " ", s, flags=re.S | re.I)
        visible = text(re.sub(r"<(div|p)\b[^>]*\shidden>.*?</\1>", " ", visible, flags=re.S | re.I))  # panes shown on click
        visible = re.sub(r"\\\(.*?\\\)|\\\[.*?\\\]", " math ", visible, flags=re.S)  # a formula counts as one word
        w = words(visible)
        total += w
        if w > SLIDE_WORDS:
            warns.append(f"slide {i}: {w} visible words (budget {SLIDE_WORDS}); overflow likely")
        if not re.search(r"<aside\b", s, re.I):
            no_notes.append(str(i))
        for q in quotes(s):
            qw = words(q)
            if qw > QUOTE_FAIL:
                fails.append(f"slide {i}: quotation of {qw} words: “{q[:60]}…”")
            elif qw > QUOTE_WARN:
                warns.append(f"slide {i}: quotation of {qw} words; keep quotes to a sentence or two")
    if no_notes:
        warns.append(f"no speaker notes on {len(no_notes)} slide(s): {', '.join(no_notes)}")
    aside_words = sum(words(text(a)) for a in re.findall(r"<aside\b.*?</aside>", body, flags=re.S | re.I))
    if not SLIDES_MIN <= len(slides) <= SLIDES_MAX:
        warns.append(f"{len(slides)} slides (expected {SLIDES_MIN} to {SLIDES_MAX})")
    if total + aside_words > DECK_WORDS:
        warns.append(f"{total + aside_words} words incl. notes (budget {DECK_WORDS}); is this a summary or a rewrite?")

    left = untranslated(src)
    if left:
        fails.append(f"{len(left)} texts lack PT-BR / ES (translate_deck.py check lists them), first: {left[0][:60]}")

    status = "FAIL" if fails else ("WARN" if warns else "OK")
    print(f"{path}: {status}  {len(slides)} slides, {total} visible words + {aside_words} in notes")
    for m in fails:
        print(f"  FAIL  {m}")
    for m in warns:
        print(f"  warn  {m}")
    return not fails


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ok = all([check(Path(p)) for p in sys.argv[1:]])
    sys.exit(0 if ok else 1)
