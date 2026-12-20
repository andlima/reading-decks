# Reading a Kindle book on this machine

No book files exist on disk; everything is read by screenshot. Two routes, chosen
by whether the Cloud Reader will open the title. Try route A first.

## Deciding the route

Open https://read.amazon.com/kindle-library in a Chrome tab (Claude in Chrome
extension; the "Kindle app" launcher is just a web-app wrapper around this URL)
and click the book.
- It opens and pages turn: **route A** (reflowable edition, e.g. Jaynes).
- It refuses or shows "not available on this device": **route B** (print-replica
  edition, e.g. Pageau).

## Route A: Cloud Reader + Chrome extension

- Page text is DRM-rendered, not in the DOM: `get_page_text` returns nothing.
  Screenshot each spread (about one printed page per screen).
- The table of contents panel IS a DOM sidebar; its text extracts fine. Use it
  for `toc.md`.
- Page with the right-arrow control (about (1489, 366) at the usual window
  size). Batch 8 to 10 page turns per `browser_batch` call.
- Note the user's reading position first and restore it at the end ("Back to N"
  button appears after jumping).

## Route B: Waydroid Kindle app + adb

Setup already exists (see the machine-wide memory `waydroid-kindle-setup`).
- `waydroid session start`, then `waydroid show-full-ui`.
- `adb connect <container-ip>:5555` (`waydroid status` shows the IP, it can
  change).
- Make the Waydroid window portrait (float, about 660x830 logical) or
  print-replica pages skip screens on turns.
- Turn pages with `adb shell input tap 790 520` (next) / `tap 60 520` (previous)
  in that portrait window; capture with `adb exec-out screencap -p > page.png`.
- A page-turn tap that lands on a footnote link opens a footnote sheet and
  stalls the capture loop (identical screens repeat); check the tail for
  duplicates. Close the sheet with its × or by tapping the page, not with
  `keyevent 4`: Back leaves the book for Home, where a stray tap opens a
  different book. Return to a position through the TOC entry, not "Back to".
- TOC comes from the book's own printed Contents pages (print page numbers
  match the reader's "Page N of M").
- `waydroid shell` and container restarts need sudo; pacman installs and adb-key
  writes are refused by the auto-mode classifier. Ask the user for those.

## While reading

Write `notes.md` as you go (see SKILL.md step 2), not after. Screenshots are
working material: keep them in the scratchpad, never in the book folder.
