#!/usr/bin/env bash
set -euo pipefail
[ $# -ge 2 ] || { echo "usage: bash scripts/hold.sh <film> <seconds> [min dB, default 45]" >&2; exit 2; }
f=$1 hold=$2 min=${3:-45}
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
awk -v d="$dur" -v h="$hold" 'BEGIN{exit !(h>0 && h<d)}' || { echo "FAIL  hold ${hold}s: must be above 0 and under the film's ${dur}s" >&2; exit 2; }
t1=$(awk -v d="$dur" -v h="$hold" 'BEGIN{printf "%.3f", d-h}')
log=$(mktemp)
trap 'rm -f "$log"' EXIT
ffmpeg -hide_banner -loglevel error -ss "$t1" -i "$f" -sseof -0.25 -i "$f" -filter_complex \
  "[0:v]setpts=PTS-STARTPTS[a];[1:v]reverse,trim=end_frame=1,setpts=PTS-STARTPTS[b];[a][b]psnr=stats_file=$log" -f null -
awk -v t1="$t1" -v min="$min" -v hold="$hold" '
  { for (i = 1; i <= NF; i++) if ($i ~ /^psnr_avg:/) { v = substr($i, 10); db = (v == "inf") ? 1e9 : v + 0 } }
  { n++; if (n == 1 || db < low) { low = db; at = n } if (db < min && !bad) bad = n }
  END {
    if (n == 0) { print "FAIL  hold " hold "s: no frames read"; exit 1 }
    shown = (low >= 1e9) ? "inf" : sprintf("%.2f", low)
    if (bad) { printf "FAIL  hold %ss: frame %d of %d (from %ss) is %s dB from the last frame, under %s: the ending still moves\n", hold, at, n, t1, shown, min; exit 1 }
    printf "OK    hold %ss: %d frames from %ss, lowest %s dB from the last frame (min %s)\n", hold, n, t1, shown, min
  }' "$log"
