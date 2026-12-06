#!/usr/bin/env bash
set -euo pipefail
f=$1 size=$2 fps=$3 dur=$4 audio=${5:-no} hold=${6:-1.2}
fail=0
v=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$f")
w=${v%%,*}; rest=${v#*,}; h=${rest%%,*}; rate=${rest#*,}
got_fps=$(awk -v r="$rate" 'BEGIN{split(r,a,"/"); printf "%.3f", (a[2]?a[1]/a[2]:a[1])}')
got_dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
na=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$f" | wc -l | tr -d ' ')
ok() { printf '%-9s %-28s %s\n' "$1" "$2" "$3"; [ "$1" = OK ] || fail=1; }
[ "${w}x${h}" = "$size" ] && ok OK size "${w}x${h}" || ok FAIL size "${w}x${h}, want $size"
awk -v a="$got_fps" -v b="$fps" 'BEGIN{exit !((a-b)<0.01 && (b-a)<0.01)}' && ok OK fps "$got_fps" || ok FAIL fps "$got_fps, want $fps"
awk -v a="$got_dur" -v b="$dur" -v f="$fps" 'BEGIN{d=a-b; if(d<0)d=-d; exit !(d<=1.5/f)}' && ok OK duration "${got_dur}s" || ok FAIL duration "${got_dur}s, want ${dur}s (±1 frame)"
case $audio in
  no)  [ "$na" = 0 ] && ok OK audio "no audio stream" || ok FAIL audio "$na audio stream(s), want none" ;;
  yes) [ "$na" -ge 1 ] && ok OK audio "$na audio stream(s)" || ok FAIL audio "no audio stream, want one" ;;
esac
if awk -v h="$hold" 'BEGIN{exit !(h>0)}'; then
  t1=$(awk -v d="$got_dur" -v h="$hold" 'BEGIN{printf "%.3f", d-h}')
  db=$(ffmpeg -hide_banner -ss "$t1" -i "$f" -sseof -0.25 -i "$f" -filter_complex \
    "[0:v]trim=end_frame=1,setpts=PTS-STARTPTS[a];[1:v]reverse,trim=end_frame=1,setpts=PTS-STARTPTS[b];[a][b]psnr" \
    -f null - 2>&1 | grep -o 'average:[0-9.inf]*' | tail -1); db=${db#average:}
  awk -v d="$db" 'BEGIN{exit !(d=="inf" || d+0>=45)}' && ok OK "final hold ${hold}s" "${t1}s vs last frame ${db} dB" \
    || ok FAIL "final hold ${hold}s" "${t1}s vs last frame ${db} dB: the ending still moves"
fi
exit $fail
