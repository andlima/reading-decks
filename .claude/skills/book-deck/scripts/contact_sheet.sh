#!/usr/bin/env bash
# Tile the PNGs that shoot.sh wrote into 2x2 contact sheets, so a whole deck can
# be reviewed in a few images instead of one Read per slide.
#
# Usage: contact_sheet.sh <shots-dir> [sheet-prefix]
# Writes <shots-dir>/<prefix>-sheet-NN.png (prefix defaults to "deck"), four
# slides per sheet at half size (960x540 each), in slide order. Needs ImageMagick.
# Look closely at a single full-size PNG when a sheet shows something doubtful.
set -euo pipefail
dir=$(realpath "$1"); prefix=${2:-deck}
mapfile -t pngs < <(ls "$dir"/*.png | grep -v -- '-sheet-' | sort)
[ ${#pngs[@]} -gt 0 ] || { echo "no PNGs in $dir" >&2; exit 1; }
rm -f "$dir/$prefix"-sheet-*.png
n=0
for ((i = 0; i < ${#pngs[@]}; i += 4)); do
  printf -v out "%s/%s-sheet-%02d.png" "$dir" "$prefix" "$n"
  magick montage "${pngs[@]:i:4}" -tile 2x2 -geometry 960x540+4+4 -background '#888' "$out"
  echo "$out"; n=$((n + 1))
done
