#!/usr/bin/env bash
# Render the PNGs GitHub needs (org avatar and repo social previews take raster images only).
set -euo pipefail
cd "$(dirname "$0")/../assets"
magick -background none avatar.svg -resize 500x500 avatar.png
for f in social/*.svg; do
  magick -background none "$f" "${f%.svg}.png"
done
for f in icons/*.svg; do
  magick -background none -density 288 "$f" -resize 128x128 "${f%.svg}.png"
done
