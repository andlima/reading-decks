#!/usr/bin/env python3
"""Copy the shared viewer (controls, keys, fit, speaker notes, slide list) from
templates/deck.html, the slide CSS from the same file, and each deck's theme from
templates/themes/, into every deck, so decks never drift apart again.

Usage: sync_viewer.py [--check] [<deck.html> ...]
  With no deck arguments, every deck under the repo root (any top-level *.html
  in a book folder, except index.html) is processed.
  --check   change nothing; list decks that differ from the templates
            and exit 1 if there are any.

Five parts are managed:
  the THEME block                         from the line
                                          /* ===== THEME: <name> (...) ===== */
                                          to the SLIDE CONTENT comment; <name>
                                          picks templates/themes/<name>.css. A
                                          marker without a name is named from
                                          the theme's description comment. A
                                          theme with a "style: <name>" comment
                                          brings templates/styles/<name>.css.
  the slide CSS                           from the SLIDE CONTENT comment to the
                                          end of that <style>. A deck whose
                                          comment says "kept per deck" (Jaynes
                                          1-4) keeps its own.
  the Google Fonts <link> lines           rebuilt from the theme's fonts comment
  <style id="viewer-extra">...</style>   chrome rules shared by every deck
                                          (inserted before </head> if missing)
  <script>(function () { ... const stage = ... })();</script>
                                          the viewer script itself
Deck-specific parts stay untouched: a <style id="deck-extra"> block (CSS only one
deck needs, placed after viewer-extra), the HUD markup (build_index.py
fills its decknav slot), KaTeX bootstrap, and a language switch
(templates/languages.html), which talks to the viewer through the
'decklanguage' event. Decks without the template's viewer script (the Pageau
parts 3-4 built from Slides artifacts) are reported and skipped.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from new_deck import load_theme  # noqa: E402

SKILL = Path(__file__).resolve().parent.parent
ROOT = SKILL.parent.parent.parent
TEMPLATE = SKILL / 'templates' / 'deck.html'
THEMES = SKILL / 'templates' / 'themes'

STYLE_RE = re.compile(r'<style id="viewer-extra">.*?</style>\n?', re.S)
SCRIPT_RE = re.compile(
    r"<script>\s*\(function \(\) \{\s*(?://[^\n]*\n\s*)?const stage = document\.querySelector\('\.stage'\);.*?\}\)\(\);\s*</script>\n?",
    re.S)


THEME_RE = re.compile(
    r'(/\* ===== THEME(?:: ([\w-]+))?[^\n]*\*/\n)(.*?)(\n\n/\* ===== SLIDE CONTENT)', re.S)
SLIDE_RE = re.compile(r'/\* ===== SLIDE CONTENT([^\n]*)\*/\n.*?(?=</style>)', re.S)
FONT_LINKS_RE = re.compile(
    r'(?:<link rel="stylesheet" href="https://fonts\.googleapis\.com/[^"]*">\n)+')


def theme_name(m):
    """The theme a THEME block uses: named in its marker, else found by description."""
    if m.group(2):
        return m.group(2)
    for css in sorted(THEMES.glob('*.css')):
        lines = css.read_text().strip().splitlines()
        if len(lines) > 1 and lines[1] in m.group(3):
            return css.stem
    return None


def sync_theme(text, p):
    """Return text with the deck's theme block and font links copied from its theme."""
    m = THEME_RE.search(text)
    if not m:
        return text, None
    name = theme_name(m)
    if name is None or not (THEMES / f'{name}.css').exists():
        print(f'warn   {p}: theme block names no known theme')
        return text, None
    css, links = load_theme(name)
    marker = f'/* ===== THEME: {name} (templates/themes/{name}.css; scripts/sync_viewer.py copies it) ===== */\n'
    text = text[:m.start()] + marker + css + m.group(4) + text[m.end():]
    if links:
        text = FONT_LINKS_RE.sub(lambda _: links + '\n', text, count=1)
    return text, name


def sync_slide_css(text, slide_css):
    """Return text with the template's slide CSS, and whether the deck keeps its own."""
    m = SLIDE_RE.search(text)
    if not m or 'kept per deck' in m.group(1):
        return text, True
    return text[:m.start()] + slide_css + text[m.end():], False


def blocks(text):
    style, script = STYLE_RE.search(text), SCRIPT_RE.search(text)
    return (style.group(0) if style else None), (script.group(0) if script else None)


def decks():
    for book in sorted(p for p in ROOT.iterdir() if p.is_dir() and not p.name.startswith('.')):
        yield from sorted(f for f in book.glob('*.html') if f.name != 'index.html')


def main(argv):
    check = '--check' in argv
    paths = [Path(a) for a in argv if a != '--check'] or list(decks())
    template = TEMPLATE.read_text()
    style, script = blocks(template)
    slide = SLIDE_RE.search(template)
    if not (style and script and slide):
        sys.exit(f'{TEMPLATE}: slide CSS, viewer-extra style or viewer script not found')
    stale = []
    for p in paths:
        text = p.read_text()
        old_style, old_script = blocks(text)
        if old_script is None:
            print(f'skip   {p}: no template viewer script (older markup)')
            continue
        new, theme = sync_theme(text, p)
        new, own_css = sync_slide_css(new, slide.group(0))
        new = new.replace(old_script, script, 1)
        if old_style is None:
            new = new.replace('</head>', style + '</head>', 1)
        else:
            new = new.replace(old_style, style, 1)
        tag = f' (theme {theme})' if theme else ' (no theme block)'
        if own_css:
            tag += ' (own slide CSS)'
        if new == text:
            print(f'ok     {p}{tag}')
            continue
        stale.append(p)
        if check:
            print(f'stale  {p}{tag}')
        else:
            p.write_text(new)
            print(f'synced {p}{tag}')
    if check and stale:
        sys.exit(1)


if __name__ == '__main__':
    main(sys.argv[1:])
