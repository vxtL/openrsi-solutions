#!/usr/bin/env bash
# PC-91362. Run with "bash check.sh" from the package directory.
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -f "$work/five41" "$work/five11" "$work/replay" "$work/summary" "$work/result"; rmdir "$work"' EXIT
compiler=${CXX:-clang++}
"$compiler" -O3 -std=c++17 -DSTANDARD41 submission/five.cpp -o "$work/five41"
"$compiler" -O3 -std=c++17 submission/replay.cpp -o "$work/replay"
# A pipe transfers the candidate list directly. The consumer checks the whole input.
"$work/five41" --stream 2>"$work/summary" | "$work/replay" >"$work/result"
printf '%s\n' 'Exhaustive search modulo 41'
cat "$work/summary"
printf '%s\n' 'Independent replay modulo 31'
cat "$work/result"
if [[ ${PORTABLE_ONLY:-0} != 1 ]]; then
  "$compiler" -O3 -std=c++17 submission/five.cpp -o "$work/five11"
  printf '%s\n' 'Second rank calculation modulo 11'
  "$work/five11"
fi
