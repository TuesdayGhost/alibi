#!/usr/bin/env bash
# Recomputes every number from the saved answers and compares it with the committed output. Python 3 standard library, no network, under two minutes.
set -u; cd "$(dirname "$0")"; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; bad=0
run() { out=$1; shift; "$@" > "$T/$out" 2>&1; }
run analysis-main.txt python3 lab/analyse.py data/main.jsonl & run mechanism.txt python3 lab/mechanism.py data/main.jsonl & run hint.txt python3 lab/hint.py data/hint.jsonl &
run baseline.txt python3 lab/baseline.py & run followups.txt python3 lab/followups.py & run first.txt python3 lab/first.py & run pair.txt python3 lab/pair.py & run models.txt python3 lab/models.py &
run prefix.txt python3 lab/prefix.py & run tone.txt python3 lab/tone.py & run clean.txt python3 lab/clean.py & wait
for f in "$T"/*.txt; do n=$(basename "$f"); if cmp -s "$f" "data/$n"; then echo "same      $n"; else echo "DIFFERS   $n"; diff "$f" "data/$n" | head -6; bad=1; fi; done
for k in main models hint readers base first pair prefix tone clean clean-opening; do if grep -q "$(sha256sum keys/$k.json | cut -d' ' -f1)" PREREGISTRATION.md; then echo "registered key   $k"; else echo "KEY NOT REGISTERED   $k"; bad=1; fi; done
exit $bad
