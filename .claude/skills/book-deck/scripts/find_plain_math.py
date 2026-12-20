#!/usr/bin/env python3
"""Find maths still written as plain text in decks that typeset formulas with KaTeX.

Usage: find_plain_math.py [--numbers] <deck.html> [more decks...]

Reads the visible text of each slide (speaker notes, h2 headings and eyebrows
are skipped on purpose: they must stay plain text), blanks out what is already
inside \\( \\) or \\[ \\], and reports elements that still look like maths:
Unicode sub/superscripts, math symbols, Greek letters, p(A|B) and A|B forms,
f(x) calls, x = 1 relations, n_b subscripts, primes and N − M differences.

Plain numeric fractions in prose (1/3, 2/5) are left alone unless --numbers is
given: in running text they read fine as text. Each hit is a candidate, not an
error; chart labels and words such as "Median ± interquartile" may stay plain.
Always exits 0; it is a review aid, not a gate.
"""
import html
import re
import sys
from pathlib import Path

PATTERNS = [
    r"[ᵢⱼₖₘₙₐ₀-₉⁰-⁹ᵐʳᵏᴺⁿ⁻]",                # Unicode sub/superscripts
    r"[≤≥≠≡⇒⇔¬Σ∏∫→≈±×√∞⟨⟩∈⊂∪∩↔↑]",          # math symbols
    r"[σδεΩλπμθ]",                           # Greek letters
    r"\b[A-Za-z]\s*[=<>]\s*[\w(]",            # x = 1, f > 0.1
    r"\b[A-Za-z]{1,3}\([^)]*\|[^)]*\)",       # p(A|B)
    r"\b[A-Z]{1,4}\|[A-Z]",                   # A|B, ABC|D
    r"\b[A-Za-z]\([^)]{1,12}\)",              # f(x), F(x, y)
    r"\b[a-zA-Z]_\w",                         # n_b
    r"\b[a-zA-Z]′",                           # r′
    r"\b[a-zA-Z]\s?[−+]\s?[a-zA-Z0-9]\b",     # N − M
]
FRACTION = r"\b\d+/\d+\b"
MATH = re.compile(r"\\\(.*?\\\)|\\\[.*?\\\]", re.S)


def visible_blocks(section: str):
    section = re.sub(r"<(aside|script|style|svg|h2)\b.*?</\1>", " ", section, flags=re.S | re.I)
    section = re.sub(r'<p class="eyebrow">.*?</p>', " ", section, flags=re.S)
    for _, inner in re.findall(r"<(p|li|td|th|h3|div)\b[^>]*>(.*?)</\1>", section, re.S):
        # Drop tags but not a bare '<' that is text: a tag starts with a letter or '/'.
        t = html.unescape(re.sub(r"</?[A-Za-z][^>]*>", "", inner))
        yield " ".join(MATH.sub("⟦M⟧", t).split())


def scan(path: Path, numbers: bool) -> int:
    pat = re.compile("|".join(PATTERNS + ([FRACTION] if numbers else [])))
    src = path.read_text(encoding="utf-8")
    stage = re.search(r'<div class="stage">(.*?)</div>\s*<div class="nav', src, re.S)
    slides = re.findall(r"<section\b.*?</section>", stage.group(1) if stage else src, re.S)
    found = 0
    for i, s in enumerate(slides, 1):
        seen = set()
        for t in visible_blocks(s):
            hits = sorted({m.group(0) for m in pat.finditer(t)})
            if hits and t not in seen:
                seen.add(t)
                found += 1
                print(f"{path.name} slide {i}: {', '.join(hits)}\n    {t[:180]}")
    return found


if __name__ == "__main__":
    args = sys.argv[1:]
    numbers = "--numbers" in args
    decks = [Path(a) for a in args if a != "--numbers"]
    if not decks:
        sys.exit(__doc__)
    total = sum(scan(d, numbers) for d in decks)
    print(f"{total} candidate element(s)" if total else "no plain-text maths found")
