#!/usr/bin/env bash
set -euo pipefail
ours=$1 ref=$2 beats=$3 out=$4 w=${5:-480}
ar=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=s=x:p=0 "$ours")
h=$(awk -v w="$w" -v ar="$ar" 'BEGIN{split(ar,a,"x"); h=int(w*a[2]/a[1]+0.5); print h+h%2}')
fit="scale=$w:$h:force_original_aspect_ratio=decrease,pad=$w:$h:(ow-iw)/2:(oh-ih)/2:color=0x777777,setsar=1"
args=(); f=""; i=0
while read -r u r _; do
  [[ -z "$u" || "$u" == \#* ]] && continue
  args+=(-ss "$r" -i "$ref" -ss "$u" -i "$ours")
  f+="[$((2*i))]$fit[o$i];[$((2*i+1))]$fit[u$i];[o$i][u$i]hstack=2,pad=$((2*w+4)):$((h+4)):2:2:color=0x777777[p$i];"
  i=$((i+1))
done < "$beats"
(( i % 2 == 1 )) && { f+="color=0x777777:s=$((2*w+4))x$((h+4)):d=1[p$i];"; i=$((i+1)); }
rows=""; for ((k=0; k<i; k+=2)); do f+="[p$k][p$((k+1))]hstack=2[r$((k/2))];"; rows+="[r$((k/2))]"; done
(( i > 2 )) && f+="${rows}vstack=inputs=$((i/2))" || f+="${rows}null"
ffmpeg -y -loglevel error "${args[@]}" -filter_complex "$f" -frames:v 1 "$out"
echo "wrote $out ($i pairs)"
