#!/usr/bin/env python3
"""Check the themes: every shared variable defined, every text colour readable.

Usage: check_themes.py [-v] [<deck.html> ...]

For each templates/themes/*.css:
  - it defines every variable that templates/deck.html and its style
    (templates/styles/) use;
  - each text/background pair in PAIRS reaches 4.5:1, the WCAG AA contrast for
    normal text. Colours in PAIRS must be plain #RRGGBB values. A theme with a
    prefers-color-scheme: dark block (pageau) is checked again with those values
    on its light slides.
For each deck given: no var(--x) without a fallback names a variable the deck
never defines (a renamed theme variable leaves such orphans behind).

  -v   print every contrast ratio, not only the failures

Exits 1 on any problem. Chart colours are left to the dataviz validator.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from new_deck import TEMPLATES, load_theme  # noqa: E402

MINIMUM = 4.5
LIGHT = ('paper', 'paper-alt', 'card')
DARK = ('navy', 'card-on-dark')
# (text, backgrounds it is set on in the shared CSS)
PAIRS = [
    ('navy', LIGHT + ('accent-soft', 'accent-2-soft')),        # headings, card titles
    ('ink', LIGHT),                                            # .lead, tables
    ('ink-soft', LIGHT + ('accent-soft', 'accent-2-soft')),    # body text, highlighted cards
    ('muted', LIGHT),                                          # .small, captions, footers
    ('accent', LIGHT + ('accent-soft',)),                      # eyebrows, step numbers
    ('accent-2', ('paper', 'card')),                           # .teal
    ('paper', DARK + ('accent', 'accent-2')),                  # dark-slide headings, pills
    ('ink-on-dark', DARK),                                     # dark-slide body text
    ('muted-on-dark', DARK),                                   # dark-slide footers, captions
    ('accent-on-dark', DARK),                                  # dark-slide eyebrows
    ('navy', ('accent-on-dark',)),                             # .node.hi and .pill.or on dark
    ('chrome-fg', ('chrome-bg',)),                             # control bar
]


def strip_comments(css):
    return re.sub(r'/\*.*?\*/', '', css, flags=re.S)


def defined(text):
    return set(re.findall(r'(--[\w-]+)\s*:', text))


def used(text):
    """Variables used without a fallback; one with a fallback may be missing."""
    return set(re.findall(r'var\(\s*(--[\w-]+)\s*\)', re.sub(r'var\([^()]*,\s*var\([^()]*\)\s*\)', '', text)))


def luminance(colour):
    c = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * r + .7152 * g + .0722 * b


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + .05) / (lo + .05)


def check_theme(path, verbose):
    css = strip_comments(load_theme(path.stem)[0])
    problems = [f'{v} is not defined' for v in
                sorted(used(strip_comments((TEMPLATES / 'deck.html').read_text()) + css) - defined(css))]
    values = dict(re.findall(r'--([\w-]+)\s*:\s*([^;}]+?)\s*[;}]', re.search(r':root\s*\{.*?\}', css, re.S).group(0)))
    problems += check_pairs(path.stem, values, PAIRS, verbose)
    dark = re.search(r'@media \(prefers-color-scheme: dark\)\s*\{[^{}]*(\{.*?\})', css, re.S)
    if dark:  # .dark slides keep the normal values, so only the pairs on light slides change
        values |= dict(re.findall(r'--([\w-]+)\s*:\s*([^;}]+?)\s*[;}]', dark.group(1)))
        light = [(t, tuple(b for b in bs if b in LIGHT + ('accent', 'accent-2', 'accent-soft', 'accent-2-soft')))
                 for t, bs in PAIRS if not t.endswith('-on-dark')]
        problems += [f'dark mode: {p}' for p in check_pairs(f'{path.stem} (dark mode)', values, light, verbose)]
    return problems


def check_pairs(name, values, pairs, verbose):
    problems = []
    for text, backgrounds in pairs:
        for back in backgrounds:
            bad = [n for n in (text, back) if not re.fullmatch(r'#[0-9a-fA-F]{6}', values.get(n, ''))]
            if bad:
                problems += [f'--{n} must be a #RRGGBB colour' for n in bad if n in values]
                continue
            ratio = contrast(values[text], values[back])
            if ratio < MINIMUM:
                problems.append(f'--{text} on --{back} is {ratio:.2f}:1, needs {MINIMUM}:1')
            elif verbose:
                print(f'  {name}: --{text} on --{back} {ratio:.2f}')
    return list(dict.fromkeys(problems))


def main(argv):
    failed = False
    for path in sorted((TEMPLATES / 'themes').glob('*.css')):
        problems = check_theme(path, '-v' in argv)
        failed |= bool(problems)
        print(f'{"FAIL" if problems else "ok  "} theme {path.stem}')
        for p in problems:
            print(f'  {p}')
    for p in (a for a in argv if a != '-v'):
        text = Path(p).read_text()
        orphans = sorted(used(text) - defined(text))
        if orphans:
            failed = True
            print(f'FAIL {p}: undefined {", ".join(orphans)}')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main(sys.argv[1:])
