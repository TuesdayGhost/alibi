# A Life Already Written

The second Alibi project. Someone answers your questions about a woman called Maren and never contradicts themselves. Is there anyone there, or are your questions writing her?

**To see it:** open [`life.html`](life.html) in a browser. It is one file and works offline.

| Path | Contents |
|---|---|
| [`JOURNAL.md`](JOURNAL.md) | Answers, model, failed hypotheses, corrections, next steps |
| [`referee/REPORT.md`](referee/REPORT.md) | Independent adversarial review, with its scripts |
| [`PRIOR-ART.md`](PRIOR-ART.md) | What was already known |
| `life.js` | The core: Maren's world, respondents, readings |
| `src/`, `build.js` | Page source and build |
| `lab/` | Experiments, each with its output in a `.txt` file |

## Reproducing it

Needs bash, Node 18 or later, and Python 3 (standard library only). It uses the Alibi I engine and comparison script from the parent folder.

```bash
./reproduce.sh
```

It re-runs every experiment into `repro-out/`, compares the numbers with the committed ones, and rebuilds the page. It takes a few minutes on four cores. Random runs are seeded. `node lab/test.js ui` also tests the page in a browser, and needs Playwright.

| Experiment | Question |
|---|---|
| `astra.js` | Astra's table, and why walking gives three equal numbers |
| `order.js`, `ensemble.js` | What the order of questions does, on Maren's island and in random worlds |
| `mirror.js`, `language.js` | Does an efficient questioner meet their own beliefs? |
| `alibi.js`, `prejudice.js` | Is anyone there? What a wrong belief does to the answer |
| `respondents.js`, `even.js` | When different respondents look the same, and one looks like several |
| `steer.js` | How far an interviewer can push |
| `self.js` | When consistency amounts to a self |
| `followup.js` | Checks added after the referee's report |

Fonts: Grenze Gotisch and Alegreya Sans, both under the SIL Open Font License (`src/fonts/`).
