#!/usr/bin/env bash
set -euo pipefail
in=$1 t0=$2 t1=$3 fps=$4 out=$5 cols=${6:-10} w=${7:-300}
n=$(awk -v a="$t0" -v b="$t1" -v f="$fps" 'BEGIN{print int((b-a)*f+0.5)}')
rows=$(( (n + cols - 1) / cols ))
ar=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=s=x:p=0 "$in")
h=$(awk -v w="$w" -v ar="$ar" 'BEGIN{split(ar,a,"x"); h=int(w*a[2]/a[1]+0.5); print h+h%2}')
ffmpeg -y -loglevel error -ss "$t0" -t "$(awk -v a="$t0" -v b="$t1" 'BEGIN{print b-a}')" -i "$in" \
  -vf "fps=$fps,scale=$w:-2,pad=$((w+4)):$((h+4)):2:2:color=0x888888,tile=${cols}x${rows}" -frames:v 1 "$out"
echo "wrote $out ($n frames)"
