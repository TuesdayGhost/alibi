#!/usr/bin/env bash
# Re-run every experiment of Alibi II and compare with the committed numbers. Writes only to repro-out/.
# JOBS=2 ./reproduce.sh uses fewer processes (default: one per core, at most 4).
set -euo pipefail
cd "$(dirname "$0")"; R=$PWD; export O=$R/repro-out; rm -rf "$O"; mkdir -p "$O/parts"; cd lab
n=$(getconf _NPROCESSORS_ONLN); JOBS=${JOBS:-$(( n < 4 ? n : 4 ))}
{ for e in astra order alibi ensemble mirror respondents prejudice followup even self; do echo "$e.txt $e.js"; done
  for c in faithful penitent runaway truth unlucky; do echo "parts/l_$c language.js $c"; done
  for c in faithful penitent runaway unlucky; do echo "parts/s_$c steer.js $c"; done; echo "test.log test.js"
} | xargs -P "$JOBS" -L 1 bash -c 'out=$1; shift; node "$@" > "$O/$out" || { echo "FAILED: $*"; exit 1; }; echo "done $*"' _
cat "$O"/parts/l_* > "$O/language.txt"; cat "$O"/parts/s_* > "$O/steer.txt"; cat "$O/test.log"; cd "$R"
cp life.html "$O/committed.html"; node lab/page_data.js > /dev/null; node build.js
cmp life.html "$O/committed.html" && echo "life.html rebuilds byte for byte"
python3 ../lab/compare.py lab "$O"
