#!/usr/bin/env bash
# Screenshot slides of a single-file deck with headless Chromium for layout checks.
#
# Usage: shoot.sh <deck.html> <out-dir> [slide numbers...]   (default: every slide)
# Another language (decks with the language switch): DECK_LANG=pt-BR shoot.sh ... (or es-419)
# Dark mode (themes with a prefers-color-scheme block, such as pageau): DARK=1 shoot.sh ...
#
# Serves the deck's directory on localhost (Chromium will not open file:// decks
# reliably) and saves <out-dir>/<deck>-NN.png at 1920x1080. Inside Claude Code's
# sandbox Chromium aborts (seccomp denies AF_UNIX), so run this with the sandbox
# disabled. Then Read the PNGs and look for clipped text, overflow past the
# footer band, and dark slides with unreadable lists.
set -euo pipefail
deck=$(realpath "$1"); out=$(realpath -m "$2"); shift 2
dir=$(dirname "$deck"); name=$(basename "$deck" .html)
mkdir -p "$out"
total=$(grep -c '<section\b' "$deck" || true)
slides=("$@"); [ ${#slides[@]} -eq 0 ] && slides=($(seq 1 "$total"))
port=$(( 20000 + RANDOM % 20000 ))
python3 -m http.server "$port" --bind 127.0.0.1 --directory "$dir" >/dev/null 2>&1 &
srv=$!; trap 'kill $srv 2>/dev/null' EXIT
sleep 0.4
for n in "${slides[@]}"; do
  printf -v f "%s/%s-%02d.png" "$out" "$name" "$n"
  chromium --headless=new --disable-gpu --hide-scrollbars --window-size=1920,1080 \
    ${DARK:+--blink-settings=preferredColorScheme=0} --virtual-time-budget=2500 --screenshot="$f" \
    "http://127.0.0.1:$port/$name.html${DECK_LANG:+?lang=$DECK_LANG}#$n" >/dev/null 2>&1
  echo "$f"
done
