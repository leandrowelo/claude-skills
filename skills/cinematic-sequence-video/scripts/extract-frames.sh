#!/bin/bash
# extract-frames.sh <clip.mp4> <outdir> [--reverse]
# Writes <outdir>/1920/f_001.webp… (16 fps, quality 80), <outdir>/960/f_001.webp… (10 fps),
# <outdir>/poster.jpg (first frame) and prints the counts for the HTML attributes.
# --reverse plays the take backwards (a descent becomes an ascent: the wide frame rests).
# Needs ffmpeg (FFMPEG env or on PATH).
set -e
FF="${FFMPEG:-ffmpeg}"
IN="$1"; OUT="$2"; REV=""; [ "$3" = "--reverse" ] && REV="reverse,"
mkdir -p "$OUT/1920" "$OUT/960"; rm -f "$OUT/1920"/*.webp "$OUT/960"/*.webp
"$FF" -hide_banner -loglevel error -y -i "$IN" -vf "${REV}fps=16,scale=1920:1080:flags=lanczos" -c:v libwebp -quality 80 -compression_level 6 -pix_fmt yuv420p "$OUT/1920/f_%03d.webp"
"$FF" -hide_banner -loglevel error -y -i "$IN" -vf "${REV}fps=10,scale=960:540:flags=lanczos" -c:v libwebp -quality 80 -compression_level 6 -pix_fmt yuv420p "$OUT/960/f_%03d.webp"
"$FF" -hide_banner -loglevel error -y -i "$OUT/1920/f_001.webp" -q:v 3 -pix_fmt yuvj420p "$OUT/poster.jpg"
N1=$(ls "$OUT/1920" | grep -c webp); N2=$(ls "$OUT/960" | grep -c webp)
echo "data-seq-count=\"$N1\" data-seq-count-m=\"$N2\""
du -sh "$OUT/1920" "$OUT/960"
