# Publishing checklist (copyright-safe study decks)

Decks are commentary and study notes. They must never work as a substitute for
reading the book. Copyright protects the author's wording and artwork, not
ideas, mathematics or structure; short attributed quotation for commentary is
fair use (US) and the quotation right under Brazilian law (Lei 9.610 art. 46
III). This is the user's chosen policy, agreed 2026-11-28.

## Rules (check_deck.py enforces the mechanical ones)

1. **Own words.** Paraphrase and synthesize; no sentence-by-sentence condensing.
   A deck stays a small fraction of the chapter's length (lint warns above 6500
   words including notes).
2. **Quotes short and marked.** One or two sentences, in curly quotes or
   `.quote`, attributed on the slide. Lint warns above 40 words, fails above 60.
   No verbatim exercises or problem statements.
3. **No page images.** No `<img>`, no data: URIs, no Kindle screenshots. Lint
   fails on any.
4. **Own diagrams.** Schematic SVG glyphs of the idea; never traced artwork.
5. **Sources slide** (`section id="sources"`, lint fails without it): full
   citation, "unofficial study notes, not affiliated with the author or
   publisher", a nudge to buy the book, licence line: our text CC BY-NC-SA 4.0,
   quoted passages remain the author's.
6. **Non-commercial.** No ads, sponsorship or paywall anywhere the decks are
   hosted.
7. **Only decks, index pages, READMEs and notes go public.** `toc.md` and
   `notes.md` are fine (own words). Screenshots, raw extractions, `archive/`
   and `tools/` folders never enter the repo (`.gitignore` at the root).
   Artifact URLs, local paths and personal details stay in project memory,
   not in READMEs.
8. **External resources** only from Google Fonts, plus KaTeX from jsDelivr
   at a pinned version with SRI hashes (agreed 2026-12-20, for the maths).
   Everything else inline. Without network the formulas show as raw TeX.

## Where decks live publicly

- **claude.ai artifact**: publish the HTML file as a plain artifact (not the
  Slides type). Republish to the same URL on edits (read it first if this
  session has not published it). Record the URL in the book's README.
- **GitHub Pages** (the main channel since 2026-11-28): repo
  `andlima/reading-decks`, site https://andlima.github.io/reading-decks/ ,
  served from the `main` branch root with `.nojekyll`. To publish: run
  `build_index.py`, `check_all.py`, commit on the worktree branch, `git push origin HEAD:main`; the build takes about a minute. The `check decks` workflow runs `check_all.py` on the push; check that it passed (`gh run list -L 1`). Only
  push when the user asks. `.gitignore` keeps archives, tools and images out.

## If a rights holder objects

Worst realistic case is a DMCA notice through GitHub or Anthropic. Take the
deck down, then review whether a rule above was broken.
