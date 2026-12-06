#!/usr/bin/env bash
set -euo pipefail
in=$1 out=$2 fps=${3:-1} cols=${4:-5} w=${5:-400}
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
n=$(awk -v d="$dur" -v f="$fps" 'BEGIN{n=int(d*f+0.999); print (n<1?1:n)}')
rows=$(( (n + cols - 1) / cols ))
ar=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=s=x:p=0 "$in")
h=$(awk -v w="$w" -v ar="$ar" 'BEGIN{split(ar,a,"x"); h=int(w*a[2]/a[1]+0.5); print h+h%2}')
ffmpeg -y -loglevel error -i "$in" -vf "fps=$fps,scale=$w:-2,pad=$((w+4)):$((h+4)):2:2:color=0x888888,tile=${cols}x${rows}" -frames:v 1 "$out"
echo "wrote $out ($n frames, ${cols}x${rows})"
