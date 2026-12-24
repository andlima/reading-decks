#!/usr/bin/env python3
"""Scaffold a single-file study deck from the template.

Usage:
  new_deck.py <book-dir> <unit-slug> --title "..." --eyebrow "..." --book "..." --citation "..." [--theme jaynes|pageau|didache|tob|<path.css>]

Writes <book-dir>/<unit-slug>.html with the chosen theme inlined and the
placeholder slides (cover, roadmap, concept, sources, next) ready to edit.
Refuses to overwrite an existing deck.
"""
import argparse
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATES = HERE.parent / "templates"


def load_theme(name: str) -> tuple[str, str]:
    p = Path(name) if name.endswith(".css") else TEMPLATES / "themes" / f"{name}.css"
    if not p.exists():
        sys.exit(f"theme not found: {p}")
    css = p.read_text(encoding="utf-8")
    m = re.match(r"\s*/\*\s*fonts:\s*(.*?)\*/", css, re.S)
    hrefs = [h.strip() for h in m.group(1).split("|")] if m else []
    links = "\n".join(f'<link rel="stylesheet" href="{html.escape(h)}">' for h in hrefs if h)
    s = re.search(r"/\*\s*style:\s*([\w-]+)\s*\*/\n?", css)
    css = css.strip()
    if s:  # a shared layout style goes first, so the theme's own rules win
        style = TEMPLATES / "styles" / f"{s.group(1)}.css"
        if not style.exists():
            sys.exit(f"style not found: {style}")
        css = style.read_text(encoding="utf-8").strip() + "\n" + css
    return css, links


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("book_dir")
    ap.add_argument("unit_slug", help="e.g. ch04-hypothesis-testing or part4-time-and-space")
    ap.add_argument("--title", required=True, help="deck title, shown on the cover and in the tab")
    ap.add_argument("--eyebrow", required=True, help="cover eyebrow, e.g. 'E. T. Jaynes · Probability Theory · Chapter 4'")
    ap.add_argument("--book", required=True, help="short book name for comments and footers")
    ap.add_argument("--citation", required=True, help="full citation for the sources slide")
    ap.add_argument("--theme", default="jaynes")
    a = ap.parse_args()

    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", a.unit_slug):
        sys.exit("unit slug must be lowercase letters, digits and hyphens")
    out = Path(a.book_dir) / f"{a.unit_slug}.html"
    if out.exists():
        sys.exit(f"refusing to overwrite {out}")
    out.parent.mkdir(parents=True, exist_ok=True)

    theme, links = load_theme(a.theme)
    page = (TEMPLATES / "deck.html").read_text(encoding="utf-8")
    for k, v in {
        "{{THEME}}": theme,
        "{{THEME_NAME}}": Path(a.theme).stem,
        "{{FONT_LINKS}}": links,
        "{{TITLE}}": html.escape(a.title),
        "{{EYEBROW}}": html.escape(a.eyebrow),
        "{{BOOK}}": html.escape(a.book),
        "{{CITATION}}": html.escape(a.citation),
    }.items():
        page = page.replace(k, v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", page)
    if left:
        sys.exit(f"unfilled placeholders: {sorted(set(left))}")
    out.write_text(page, encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
