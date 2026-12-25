# Alibi

*Was this land here before you looked at it?*

A land obeys one law: neighbouring places differ in height by exactly one step. Ask how high it is somewhere and it must answer, and never contradict itself afterwards. It doesn't have to have known the answer beforehand. This project asks whether anyone inside could tell, and what becomes true in such a land without being looked at.

**To see it:** download [`alibi.html`](alibi.html) and open it in a browser. It is one file and works offline.

## What was found

For a land one line wide, whose answers are picked fairly among those still possible:

- Someone who only walks can never catch it. On a 2-D field, four places are enough.
- Looked at from afar, almost all of it becomes *foregone*: settled although nobody asked and nobody chose. The places that must be asked grow as L^(1−δ) with a logarithmic correction, where δ ≈ 0.0861 is the Erdős–Tenenbaum–Ford constant.
- The best place to look first is about a ninth of the way across whatever is unsettled.
- Weighing more candidate answers makes the invention harder to catch, with the cost of catching it growing as the square of the effort.

These rest on exact numerics and heuristic arguments, not proofs. No literature search was done. An independent referee confirmed most of the claims and refuted one.

## What is here

| Path | Contents |
|---|---|
| [`JOURNAL.md`](JOURNAL.md) | Ideas considered, results, mistakes, doubts, next steps |
| [`referee/`](referee/REPORT.md) | The independent review: report and working scripts |
| `alibi.html` | The finished page |
| `land.js` | The core: law, keepers, ways of looking. For Node or a browser |
| `src/`, `build.js` | Page source and build |
| `lab/` | Experiments, each with its output in a `.txt` file |
| `lab/superseded/` | A calculation later found to be slightly biased, kept for the record |

## Reproducing it

Needs bash, Node 18 or later, gcc with OpenMP, and Python 3 with numpy. There are no packages to install for Node.

```bash
./reproduce.sh
```

It rebuilds the page, re-runs the experiments into `repro-out/`, and compares every number with the committed ones. It takes about two minutes on four cores. Random runs are seeded.

To run one experiment, work from `lab/`:

| Experiment | Command |
|---|---|
| Core tests | `node test.js` |
| Game bots | `node bot.js` |
| Looks needed, from afar, to L = 2^27 | `gcc -O3 survey_dp.c -o survey_dp -lm && ./survey_dp 27` |
| The same, to L = 2^1000 | `gcc -O3 survey_far.c -o survey_far -lm && ./survey_far 1000` |
| Looks needed, at random | `gcc -O3 -fopenmp wander_dp.c -o wander_dp -lm && ./wander_dp 2048` |
| Best fraction | `python3 gaze_curve.py`, `python3 recheck.py` |
| Order effects | `python3 caught.py` |
| The 2-D field | `gcc -O3 land2d_reps.c -o land2d_reps -lm && ./land2d_reps 1 8` |
| Browser checks (needs Playwright) | `node ui_test.js` |

`slopeop.py` and `slopeop2.py` are earlier versions of the eigenvalue solver. The first has a bug that is described in the journal, and `recheck.py` replaces both. `reproduce.sh` does not re-run them, the browser checks or the referee's scripts.

## Fonts

Redaction and Commissioner, both under the SIL Open Font License. The licence texts are in `src/fonts/`.
