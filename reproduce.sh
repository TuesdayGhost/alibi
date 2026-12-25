#!/usr/bin/env bash
# Re-run every Alibi I experiment and compare with the committed numbers. Writes only to repro-out/.
# Needs: bash, node >= 18, gcc with OpenMP, python3 with numpy. About 3 minutes on 4 cores.
set -euo pipefail
cd "$(dirname "$0")"; ROOT=$PWD; O=$ROOT/repro-out; rm -rf "$O"; mkdir -p "$O/bin"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd lab
for f in survey_dp survey_far ratio_dp land2d land2d_reps; do gcc -O3 $f.c -o "$O/bin/$f" -lm; done
gcc -O3 -fopenmp wander_dp.c -o "$O/bin/wander_dp" -lm
B=$O/bin
echo "running, first batch..."
$B/survey_dp 27 > "$O/survey.txt" & $B/survey_far 1000 256 > "$O/survey_far.txt" & $B/ratio_dp 17 > "$O/ratio.txt" & node bot.js > "$O/bot.txt" & wait
echo "second batch..."
$B/wander_dp 2048 > "$O/wander.txt"
node test.js > "$O/test.txt" & python3 caught.py > "$O/caught.txt" & $B/land2d_reps 1 8 > "$O/land2d_reps_1.txt" & $B/land2d_reps 2 8 > "$O/land2d_reps_2.txt" & wait
echo "third batch..."
for m in 0 1 2; do $B/land2d $m 10 > "$O/land2d_$m.txt" & done; wait
python3 recheck.py > "$O/recheck.txt"; python3 gaze_curve.py > "$O/gaze_curve.txt"
cd "$ROOT"
cp alibi.html "$O/committed.html"; node build.js > /dev/null; cmp alibi.html "$O/committed.html" && echo "alibi.html rebuilds byte for byte"
python3 lab/compare.py lab "$O"
