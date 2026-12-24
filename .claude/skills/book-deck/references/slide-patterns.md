# Slide patterns and layout budgets

The template is a fixed 1920x1080 stage scaled to the window, so px values are
stage pixels and screenshots at 1920x1080 show exactly what viewers see.
Padding is 128px with a 160px bottom band for `.footer`.

## Deck shape

12 to 20 slides. Typical spine:
cover (dark) → roadmap → 8 to 14 content slides → comments or synthesis →
sources (alt) → next (dark).

Content slide types, all in the template CSS:
- **Cards row**: `.row` of 3 or 4 `.card`s, optional `.arrow` between. `.card.hi`
  for the one that matters, `.card.tl` for the second accent.
- **Two columns**: `.row.center` with a `.col.grow` of text and either a
  `figure` (glyph) or a `.col` of `.eqbox`es.
- **Steps**: `.steps` of `.step` (`.n` number + `.b` text) for an argument that
  runs in order.
- **Flow**: `.node`s joined by `.arrow`s; `.node.hi` for the destination.
- **Table**: plain `table` with `tr.hd` header and `tr.band` for alternate rows.
- **Chart**: `.chart` of `.g` groups, each a `.bar` with inline `height:` and a
  `.v` value label; `.xl` x-labels and `.legend` below. Series colours are
  `--chart-1` / `--chart-2` only (the dataviz validator rejects the navy and
  teal as series colours).
- **Quote**: `.quote` or `.statement` plus a `.small` attribution. One or two
  sentences, never a paragraph.

Every slide: `.head` with `.eyebrow` (section reference) and `h2`, a `.footer`
with the citation (author, section, page), and an `<aside>` with speaker notes
in our words.

## Mathematics (KaTeX)

Decks load KaTeX (pinned, SRI-checked, from jsDelivr). The template already
has it; delete that block for a book with no maths. Write formulas as TeX:
`\[ … \]` inside a `.eq` paragraph for a display equation, `\( … \)` for
math inside captions, cards, tables and notes. Plain
Unicode math (`P(A|B) = M/N`, `xᵐ`, `Σ`) looks broken next to typeset math,
so convert every formula on a slide, not just the boxed ones.

- Keep TeX out of `<aside>` (the notes panel shows plain text; lint fails),
  `h2` and eyebrows, card eyebrows included (the slide list and headers are
  plain text, and eyebrows are upper-cased, which turns `n+2` into `N+2`).
  Use Unicode there or move the formula into the card body; lint warns.
- Never give a slide a `section id` that the template's controls already use
  (`counter`, for one): the duplicate blanks the slide; lint fails.
- Negation is `\lnot A`, as Chapter 1 of the Jaynes decks announces; `|` stays
  a bare `|` so `p(A|BC)` is set tight as in the book.
- Typeset math is wider and taller than the Garamond it replaces. Two
  equations on one line of a `.eq` will not wrap and push the next column off
  the stage: stack them as `\[…\]\[…\]` or use `aligned`. Use `\tfrac`,
  `\sum\nolimits` and `\textstyle` when a display formula makes a box
  too tall.
- A bare name such as `A` or `B` in running text may stay plain; anything with
  a relation, function, subscript or operator goes in `\( \)`.
- Write `<` inside TeX as `&lt;` (lint warns on a raw one). KaTeX reads the
  decoded text, so the output is the same, and the HTML stays well formed.
- Plain numbers in prose (1/3 defective, 2/5 > 1/3 in a sentence), chart
  legends and words such as "Median ± interquartile" may stay plain;
  typeset legends tend to wrap.
- Lint counts each formula as one word. `find_plain_math.py` finds what is
  left; screenshot every slide with math.

## Budgets that avoid fix passes

- With the eyebrow + h2 header, a slide fits one row of three or four cards plus
  one short `.note`. Two rows of cards with 4+ lines of 27px text overflow the
  footer band; keep bottom-row cards to 3 lines or replace the note with a
  `.small` paragraph.
- Under about 200 visible words per slide. `check_deck.py` warns at 240; the
  verified Jaynes decks run 150 to 240.
- `.lead` and `.statement` on the cover need an explicit `width` (1300px /
  1400px) or they run the full stage.
- Dark slides: lists and paragraphs use `--ink-on-dark`; the template already
  does this, do not hard-code colours in slides.
- Never hard-code colours in slide markup; use the theme variables so a theme
  swap re-skins the deck.

## Diagrams

Redraw the book's diagrams as our own schematics: `<symbol>` definitions in the
hidden `<svg>` at the top of the body (circles, lines, text, `currentColor`),
used with `<svg class="glyph"><use href="#g-id"/></svg>` inside a `figure` with a
`figcaption`. This is the Pageau convention and keeps diagrams theme-aware and
re-usable across slides. Never trace or embed the author's artwork; describe it
in `notes.md` and draw the idea. The `pageau` theme has fills for these
(`--heaven`, `--earth`, `--ring`, `--axis`, `--surface`) that follow dark slides
and dark mode. Draw arrowheads as polygons, not `<marker>`s: a marker takes its
colours from where it is defined, not from the slide that uses it.

## Verifying

`scripts/shoot.sh deck.html <out-dir> [N...]` screenshots slides via headless
Chromium on a localhost server (sandbox must be disabled for Chromium). Read the
PNGs and look for clipped text, content under the footer band, and empty space
that suggests a missing element. The Chrome extension cannot open file:// URLs
and loses tab access on local pages, so do not use it for this.

## Line charts

Inline SVG in a `figure`: `<polyline>` per series with `.lbl`-style text labels,
axes as `<line>`s. Series colours `--chart-1`, `--chart-2`, and `#7A5AA6` as a
third (all pass the dataviz validator). Used for Jaynes Fig. 4.1 and the
evidence walk in chapter 4.

## Layout check for the responsive Pageau decks (parts 1 to 4)

Those decks are fluid, not a fixed stage, so screenshots alone miss collisions.
`scripts/deck-check.js` walks every slide (via the `#sN` hash) and reports SVG
labels that leave their box (`svgClip`), SVG or HTML text blocks that collide
(`svgOverlap`, `htmlOverlap`) and content wider than its container
(`overflowX`); `scrolls` is informational. Serve the book folder over HTTP,
open the deck, then in the browser console:

```js
const s = document.createElement('script'); s.src = '/path/to/deck-check.js';
await new Promise(r => { s.onload = r; document.head.appendChild(s) });
await deckCheck();
```

Run at desktop width and in a 430px iframe; aim for `totalIssues: 0`. Keep SVG
labels short, and give every `<svg>` `overflow: visible` so a stray label spills
instead of being cut. Fixed-stage decks made from the template do not need this.
