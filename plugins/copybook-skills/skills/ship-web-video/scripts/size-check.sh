#!/usr/bin/env bash
set -uo pipefail
b=$1; shift
max=$(awk -v s="$b" 'BEGIN{ if (s ~ /MB$/) { sub(/MB$/,"",s); print int(s*1000000) } else if (s ~ /KB$/) { sub(/KB$/,"",s); print int(s*1000) } else print int(s) }')
bad=0
for f in "$@"; do
  sz=$(stat -f %z "$f" 2>/dev/null || stat -c %s "$f")
  if (( sz > max )); then echo "OVER  $sz  $f"; bad=1; else echo "ok    $sz  $f"; fi
done
exit $bad
