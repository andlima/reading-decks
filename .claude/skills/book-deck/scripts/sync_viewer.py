#!/usr/bin/env python3
"""Copy the shared viewer (controls, keys, fit, speaker notes, slide list) from
templates/deck.html into every deck, so decks never drift apart again.

Usage: sync_viewer.py [--check] [<deck.html> ...]
  With no deck arguments, every deck under the repo root (any top-level *.html
  in a book folder, except index.html) is processed.
  --check   change nothing; list decks whose viewer differs from the template
            and exit 1 if there are any.

Two blocks are managed, both delimited in the template:
  <style id="viewer-extra">...</style>   chrome rules shared by every deck
                                          (inserted before </head> if missing)
  <script>(function () { ... const stage = ... })();</script>
                                          the viewer script itself
Deck-specific parts stay untouched: the theme CSS, the HUD markup (build_index.py
fills its decknav slot), KaTeX bootstrap, and a language switch
(templates/languages.html), which talks to the viewer through the
'decklanguage' event. Decks without the template's viewer script (the Pageau
parts 1-4 built from Slides artifacts) are reported and skipped.
"""
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
ROOT = SKILL.parent.parent.parent
TEMPLATE = SKILL / 'templates' / 'deck.html'

STYLE_RE = re.compile(r'<style id="viewer-extra">.*?</style>\n?', re.S)
SCRIPT_RE = re.compile(
    r"<script>\s*\(function \(\) \{\s*(?://[^\n]*\n\s*)?const stage = document\.querySelector\('\.stage'\);.*?\}\)\(\);\s*</script>\n?",
    re.S)


def blocks(text):
    style, script = STYLE_RE.search(text), SCRIPT_RE.search(text)
    return (style.group(0) if style else None), (script.group(0) if script else None)


def decks():
    for book in sorted(p for p in ROOT.iterdir() if p.is_dir() and not p.name.startswith('.')):
        yield from sorted(f for f in book.glob('*.html') if f.name != 'index.html')


def main(argv):
    check = '--check' in argv
    paths = [Path(a) for a in argv if a != '--check'] or list(decks())
    style, script = blocks(TEMPLATE.read_text())
    if not (style and script):
        sys.exit(f'{TEMPLATE}: viewer-extra style or viewer script not found')
    stale = []
    for p in paths:
        text = p.read_text()
        old_style, old_script = blocks(text)
        if old_script is None:
            print(f'skip   {p}: no template viewer script (older markup)')
            continue
        new = text.replace(old_script, script, 1)
        if old_style is None:
            new = new.replace('</head>', style + '</head>', 1)
        else:
            new = new.replace(old_style, style, 1)
        if new == text:
            print(f'ok     {p}')
            continue
        stale.append(p)
        if check:
            print(f'stale  {p}')
        else:
            p.write_text(new)
            print(f'synced {p}')
    if check and stale:
        sys.exit(1)


if __name__ == '__main__':
    main(sys.argv[1:])
