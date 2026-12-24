#!/usr/bin/env python3
"""Run every repo-wide check in one go; the GitHub workflow runs this on each push.

Usage: check_all.py [--maths]

  1. check_deck.py on every deck              (fails on any FAIL; warnings shown)
  2. sync_viewer.py --check                   (fails if a deck's viewer, slide CSS or theme
                                               differs from the templates)
  3. check_themes.py on every theme and deck  (fails if a theme lacks a shared variable
                                               or a text colour is under 4.5:1, or a
                                               deck uses a variable it never defines)
  4. build_index.py on a scratch copy         (fails if the index pages or a deck's
                                               decknav links are out of date, that
                                               is, someone forgot to run it)
  --maths  also lists, per deck, how many plain-text formula candidates
           find_plain_math.py sees. Information only: some hits are deliberate.

Exits 1 if any check fails. Changes nothing in the repo.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parents[3]
SKIP_DIRS = {'.git', '.claude', '.github', '__pycache__'}


def decks():
    for book in sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name not in SKIP_DIRS):
        yield from sorted(f for f in book.glob('*.html') if f.name != 'index.html')


def run(*args):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True)


def section(title):
    print(f'\n== {title}')


def lint(paths):
    section('check_deck.py')
    r = run(SCRIPTS / 'check_deck.py', *paths)
    for line in r.stdout.splitlines():
        if 'OK  ' not in line or 'WARN' in line:
            print(line.replace(str(ROOT) + '/', ''))
    ok = r.returncode == 0
    print(f'{len(paths)} decks: ' + ('no FAIL' if ok else 'FAIL above'))
    return ok


def viewer_and_themes():
    section('sync_viewer.py --check')
    r = run(SCRIPTS / 'sync_viewer.py', '--check')
    for line in r.stdout.splitlines():
        if line.startswith(('stale', 'warn')):
            print(line.replace(str(ROOT) + '/', ''))
    ok = r.returncode == 0
    print('viewer, slide CSS and themes in sync' if ok else 'run sync_viewer.py to fix the stale decks')
    return ok


def themes(paths):
    section('check_themes.py')
    r = run(SCRIPTS / 'check_themes.py', *paths)
    for line in (r.stdout + r.stderr).splitlines():
        if not line.startswith('ok  '):
            print(line.replace(str(ROOT) + '/', ''))
    ok = r.returncode == 0
    print('themes complete and readable' if ok else 'fix the themes or decks above')
    return ok


def index_fresh():
    section('build_index.py (dry run on a copy)')
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / 'repo'
        shutil.copytree(ROOT, copy, ignore=lambda d, names: [n for n in names if n in SKIP_DIRS])
        r = run(SCRIPTS / 'build_index.py', copy)
        if r.returncode:
            print(r.stdout + r.stderr)
            return False
        stale = [f.relative_to(copy) for f in sorted(copy.rglob('*.html'))
                 if f.read_bytes() != (ROOT / f.relative_to(copy)).read_bytes()]
    for f in stale:
        print(f'stale  {f}')
    print('index pages and deck nav up to date' if not stale else 'run build_index.py and commit the result')
    return not stale


def maths(paths):
    section('find_plain_math.py (information only)')
    for p in paths:
        last = run(SCRIPTS / 'find_plain_math.py', p).stdout.strip().splitlines()[-1]
        if not last.startswith('no '):
            print(f'{p.relative_to(ROOT)}: {last}')


def main(argv):
    paths = list(decks())
    results = [lint(paths), viewer_and_themes(), themes(paths), index_fresh()]
    if '--maths' in argv:
        maths(paths)
    print('\nall checks passed' if all(results) else '\nSOME CHECKS FAILED')
    sys.exit(0 if all(results) else 1)


if __name__ == '__main__':
    main(sys.argv[1:])
