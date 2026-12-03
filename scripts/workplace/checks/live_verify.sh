#!/bin/bash
# Compare what the live site serves with the files built in the repository.
#   bash scripts/workplace/checks/live_verify.sh [gone-path ...]
cd "$(dirname "$0")/../../.." || exit 1
tmp=$(mktemp); same=0; diff=0; miss=0; out=""
files="sitemap.xml $(ls assets/workplace/* 2>/dev/null | grep -v '/parts$')"
for l in "" zh/ fr/ es/ ru/; do
  [ -f "${l}work.html" ] && files="$files ${l}work.html"
  [ -d "${l}work" ] && files="$files $(find "${l}work" -name '*.html' | sort)"
done
for f in $files; do
  code=$(curl -s --max-time 30 -o "$tmp" -w '%{http_code}' "https://epidetective.com/$f")
  if [ "$code" != "200" ]; then miss=$((miss+1)); out="$out\n  $code $f"; continue; fi
  if cmp -s "$tmp" "$f"; then same=$((same+1)); else diff=$((diff+1)); out="$out\n  differs $f"; fi
done
echo "identical to the build: $same | different: $diff | not served: $miss"
printf "$out\n" | head -12
for f in "$@"; do echo "  must be gone: $(curl -s --max-time 30 -o /dev/null -w '%{http_code}' "https://epidetective.com/$f") $f"; done
rm -f "$tmp"
