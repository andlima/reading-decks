#!/usr/bin/env python3
"""Add or refresh the PT-BR and ES text of a deck (data-pt / data-es) and its language switch.

Usage:
  translate_deck.py list  <deck.html> [<translations.txt>]   print the text that still needs a translation
  translate_deck.py apply <deck.html> <translations.txt>     write the translations into the deck
  translate_deck.py check <deck.html>...                     fail if a deck with the switch has untranslated text

The deck stays the only source of truth: <translations.txt> is a scratch file.
It holds blocks separated by blank lines, three lines each: the English text as
'list' prints it, then PT-BR, then ES. Inline markup (<em>, <strong>, <br>) is
kept in all three. A block for a piece of a ' · ' separated line (eyebrows,
footers) serves every line made only of known pieces and references.
Write references the English way in the translations too (Jn 15:12, TOB 19:4,
CCC 1617, pp. 5–8): 'apply' turns them into Jo 15,12 / Jn 15,12, TdC 19,4, CIC 1617.
"""
import html
import re
import sys
from pathlib import Path

BLOCKS = "p|h1|h2|td|th|li|aside|figcaption|div|text"
UNIT = re.compile(rf"<({BLOCKS}|span(?=[^>]*class=\"n\"))\b([^>]*)>((?:(?!</?(?:{BLOCKS}|svg|section|ul|table|tr)\b).)*)</\1>", re.S)
MARKED = re.compile(r"<(\w+)\b[^>]*\bdata-pt=[^>]*>.*?</\1>", re.S)
SLOT = "<!-- languages:start --><!-- languages:end -->"
TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "languages.html"

# English name or abbreviation: (PT-BR, ES), used when a number follows.
REFS = {
    "Genesis": ("Gênesis", "Génesis"), "Gen": ("Gn", "Gn"), "Exodus": ("Êxodo", "Éxodo"), "Ex": ("Ex", "Ex"),
    "Isaiah": ("Isaías", "Isaías"), "Hosea": ("Oseias", "Oseas"), "Hos": ("Os", "Os"), "Ezekiel": ("Ezequiel", "Ezequiel"),
    "Psalm": ("Salmo", "Salmo"), "Ps": ("Sl", "Sal"), "Song of Songs": ("Cântico dos Cânticos", "Cantar de los Cantares"),
    "Song": ("Ct", "Ct"), "Tobit": ("Tobias", "Tobías"), "Tob": ("Tb", "Tb"),
    "Wisdom": ("Sabedoria", "Sabiduría"), "Wisd": ("Sb", "Sb"), "Sir": ("Eclo", "Eclo"),
    "Lev": ("Lv", "Lv"), "Deut": ("Dt", "Dt"), "Josh": ("Js", "Jos"), "Sam": ("Sm", "S"), "Kings": ("Reis", "Reyes"),
    "Chr": ("Cr", "Cr"), "Job": ("Jó", "Job"), "Proverbs": ("Provérbios", "Proverbios"), "Prov": ("Pr", "Pr"),
    "Ecclesiastes": ("Eclesiastes", "Eclesiastés"), "Jer": ("Jr", "Jr"), "Ezek": ("Ez", "Ez"), "Nah": ("Na", "Na"),
    "Matthew": ("Mateus", "Mateo"), "Mark": ("Marcos", "Marcos"), "Mk": ("Mc", "Mc"), "Luke": ("Lucas", "Lucas"),
    "Lk": ("Lc", "Lc"), "John": ("João", "Juan"), "Jn": ("Jo", "Jn"), "Acts": ("At", "Hch"),
    "Romans": ("Romanos", "Romanos"), "Rom": ("Rm", "Rm"), "Corinthians": ("Coríntios", "Corintios"), "Cor": ("Cor", "Co"),
    "Galatians": ("Gálatas", "Gálatas"), "Gal": ("Gl", "Ga"), "Ephesians": ("Efésios", "Efesios"), "Eph": ("Ef", "Ef"),
    "Philippians": ("Filipenses", "Filipenses"), "Phil": ("Fl", "Flp"), "Colossians": ("Colossenses", "Colosenses"),
    "Hebrews": ("Hebreus", "Hebreos"), "Heb": ("Hb", "Hb"), "Peter": ("Pedro", "Pedro"), "Pet": ("Pd", "P"),
    "Revelation": ("Apocalipse", "Apocalipsis"), "Rev": ("Ap", "Ap"), "Chapter": ("Capítulo", "Capítulo"),
    "TOB": ("TdC", "TdC"), "CCC": ("CIC", "CIC"),
}
REF = re.compile(r"\b(" + "|".join(sorted(map(re.escape, REFS), key=len, reverse=True)) + r")(?=(?: |&nbsp;|\xa0)\d)")


def refs(s: str, lang: int) -> str:
    s = REF.sub(lambda m: REFS[m[1]][lang], s)
    s = re.sub(r"(\d:\d+), (\d+)(?![\d:])", r"\1.\2", s)  # Jn 6:63, 68 is Jo 6,63.68
    s = re.sub(r"(\d[ab]?):(\d)", r"\1,\2", s)
    s = re.sub(r"\b([12]) (?=(?:Cor|Co|Jo|Jn|Pd|P|Tm|Ts|Sm|S|Cr|Reis|Reyes) \d)", r"\1&nbsp;", s)  # keep "1 Jo" together
    return s.replace("pp. ", "p. ") if lang == 0 else s


def only_refs(s: str) -> bool:
    """True for text with nothing to translate beyond references and numbers."""
    rest = REF.sub("", re.sub(r"\bn\. |\bpp?\. |\bMt\b|\bIs\b", "", html.unescape(s)))
    return not re.search(r"[^\W\d_]", re.sub(r"(?<=\d)[ab]\b", "", rest))


def visible(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def split_stage(src: str) -> tuple[str, str, str]:
    a = src.index("<body")
    b = src.index('<div class="nav l"')
    return src[:a], src[a:b], src[b:]


def units(body: str):
    for m in UNIT.finditer(body):
        rest = MARKED.sub("", m[3])
        if "data-pt=" not in m[2] and re.search(r"[^\W\d_]", visible(rest)):
            yield m


def load(path: str) -> dict[str, tuple[str, str]]:
    table = {}
    for block in re.split(r"\n\s*\n", Path(path).read_text(encoding="utf-8").strip()):
        lines = block.split("\n")
        if len(lines) != 3:
            sys.exit(f"{path}: a block needs three lines (English, PT-BR, ES): {lines[0][:80]!r} has {len(lines)}")
        en, pt, es = map(norm, lines)
        tags = [sorted(re.findall(r"<[^>]+>", x)) for x in (en, pt, es)]
        if not tags[0] == tags[1] == tags[2]:
            sys.exit(f"{path}: the markup differs between languages: {en[:80]!r}")
        table[en] = (pt, es)
    return table


def lookup(en: str, table: dict) -> tuple[str, str] | None:
    if en in table:
        return tuple(refs(t, i) for i, t in enumerate(table[en]))
    out = ([], [])
    for piece in en.split(" · "):
        if piece in table:
            pair = table[piece]
        elif only_refs(piece):
            pair = (piece, piece)
        else:
            return None
        for i in (0, 1):
            out[i].append(refs(pair[i], i))
    return " · ".join(out[0]), " · ".join(out[1])


def pending(body: str, table: dict) -> list[str]:
    seen = {}
    for m in units(body):
        en = norm(m[3])
        if lookup(en, table) is None:
            seen.setdefault(en)
    return list(seen)


def apply(deck: Path, table: dict) -> None:
    head, body, tail = split_stage(deck.read_text(encoding="utf-8"))
    left = pending(body, table)
    if left:
        sys.exit(f"{deck}: {len(left)} texts without a translation, first: {left[0][:100]!r}")
    used = set()

    def mark(m: re.Match) -> str:
        if m not in found:
            return m[0]
        en = norm(m[3])
        used.add(en)
        pair = lookup(en, table)
        # Plain text is set through textContent, text with inline markup through innerHTML.
        pt, es = pair if "<" in en else map(html.unescape, pair)
        return f'<{m[1]}{m[2]} data-pt="{html.escape(pt)}" data-es="{html.escape(es)}">{m[3]}</{m[1]}>'

    class Found(list):
        def __contains__(self, m):
            return m.span() in self.spans
    found = Found(units(body))
    found.spans = {m.span() for m in found}
    body = UNIT.sub(mark, body)
    if "<!-- languages:start -->" not in tail:
        tail = tail.replace("</body>", SLOT + "\n</body>", 1)
    tail = re.sub(r"<!-- languages:start -->.*?<!-- languages:end -->",
                  lambda _: TEMPLATE.read_text(encoding="utf-8").strip(), tail, flags=re.S)
    deck.write_text(head + body + tail, encoding="utf-8")
    print(f"{deck}: {len(found)} elements translated")


def untranslated(src: str) -> list[str]:
    """Text without data-pt in a deck that has the language switch (also used by check_deck.py)."""
    if "<!-- languages:start -->" not in src:
        return []
    body = split_stage(src)[1]
    # Titles in <em> may stay in the original language.
    return [t for t in pending(body, {}) if not only_refs(visible(re.sub(r"<em>.*?</em>", "", MARKED.sub("", t))))]


def main() -> None:
    if len(sys.argv) < 3 or sys.argv[1] not in ("list", "apply", "check"):
        sys.exit(__doc__)
    mode, deck = sys.argv[1], Path(sys.argv[2])
    if mode == "check":
        bad = False
        for p in map(Path, sys.argv[2:]):
            left = untranslated(p.read_text(encoding="utf-8"))
            bad |= bool(left)
            print(f"{p}: {len(left)} untranslated" + "".join(f"\n  {t[:120]}" for t in left))
        sys.exit(bad)
    table = load(sys.argv[3]) if len(sys.argv) > 3 else {}
    if mode == "list":
        print("\n\n".join(pending(split_stage(deck.read_text(encoding="utf-8"))[1], table)))
    else:
        apply(deck, table)


if __name__ == "__main__":
    main()
