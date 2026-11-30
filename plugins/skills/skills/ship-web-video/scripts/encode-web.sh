#!/usr/bin/env bash
set -euo pipefail
m=$1 out=$2 name=$3 pt=${4:-0} budget=${5:-3MB}
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$out"; log=${TMPDIR:-/tmp}/vp9-$$
ffmpeg -y -loglevel error -i "$m" -c:v libvpx-vp9 -b:v 1000k -minrate 300k -maxrate 1800k -crf 31 -row-mt 1 -tile-columns 2 \
  -deadline good -cpu-used 1 -pix_fmt yuv420p -an -pass 1 -passlogfile "$log" -f null /dev/null
ffmpeg -y -loglevel error -i "$m" -c:v libvpx-vp9 -b:v 1000k -minrate 300k -maxrate 1800k -crf 31 -row-mt 1 -tile-columns 2 \
  -deadline good -cpu-used 1 -pix_fmt yuv420p -an -pass 2 -passlogfile "$log" "$out/$name.webm"
ffmpeg -y -loglevel error -i "$m" -c:v libx264 -preset slow -crf 21 -maxrate 2200k -bufsize 4400k -pix_fmt yuv420p \
  -profile:v high -an -movflags +faststart "$out/$name.mp4"
ffmpeg -y -loglevel error -ss "$pt" -i "$out/$name.mp4" -frames:v 1 "$out/$name-poster.png"
ffmpeg -y -loglevel error -i "$out/$name-poster.png" -q:v 3 "$out/$name-poster.jpg"
if command -v cwebp >/dev/null; then cwebp -quiet -q 86 "$out/$name-poster.png" -o "$out/$name-poster.webp"; else ffmpeg -y -loglevel error -i "$out/$name-poster.png" -quality 86 "$out/$name-poster.webp"; fi
"$here/size-check.sh" "$budget" "$out/$name.webm" "$out/$name.mp4"
