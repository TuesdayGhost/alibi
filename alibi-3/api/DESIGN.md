# API version: design, costs and predictions

**Nothing here has been run. No credits have been spent.** Written before any API data exist, so the predictions below count as registered.

## What the API adds

| Problem with the subagents | With the API |
|---|---|
| Every subject could read the patron's message about the study | The context holds the interview and nothing else. The `brief` study puts that message back in for half the subjects, to measure what it did |
| A system prompt about status lines, and file-opening as the way to answer | No system prompt, no tools, a normal conversation |
| Thinking hidden, so awareness of the study couldn't be checked | A readable summary of the thinking is saved with every answer |
| The subjects told to write her life first kept it to themselves, and the first question was already on the page | Writing the life is a separate turn, before any question is seen, and the text is saved |
| No way to go back to the same moment | **Forks.** Finished interviews are rewound to just before the brother question and continued in two ways, ten times each. This is the strongest test available: the past is identical, only the next question differs |
| 8 to 20 subjects per group | 60 per group, or 150 |

It does **not** add a random seed or a temperature setting: the API has no seed, and the current models reject a temperature. A rerun gives the same distribution, not the same answers. The subjects are also still one company's models. Testing others means replacing `send_direct` in `run.py`.

## Studies

| Study | Question | Core size |
|---|---|---|
| `order` | Does the main result survive in a clean context? Birth first, death first, random, and life written first (both directions) | 60 per group, 4 models |
| `swap` | Does asking about the consequence first create the cause, across 12 linked pairs? 4 unlinked pairs are the control | 40 per pair and order, 3 models |
| `opening` | Why is a question answered differently when it comes first? Three events asked cold, after an ordinary opening, or after a dramatic one | 40 per event and opening, 3 models |
| `brief` | Did knowing about the study matter? | 60 per group, 3 models |
| `worlds` | Is it only Maren? Six women, six places | 30 per group, 3 models |
| `fork` | Same past, different next question: does the past change? | 30 interviews, 20 continuations each, 3 models |

**`brief` can now be skipped.** Sixty subagents who couldn't read about the study gave the same result as the informed ones (journal, section 7). Without `brief` the pilot is about $48 at normal price and core about $146 in batches.

**Models:** Haiku 5.5, Sonnet 5.6 and Opus 5.6, so results can be compared with the subagents, plus Fable 5.2 for `order` only, because it costs twice as much as Opus.

**What the sizes can detect** (80% power, 5% level, answers near 50%): 60 per group, a gap of 26 points on one question. 150 per group, 16 points. The 12 swap pairs together, 9 points per model. The main effect is so large that 20 per group already showed it. The larger groups are for the controls, where the interesting result may be "no difference".

## Cost

From `python3 api/run.py plan`, at the prices listed on 10 December 2026. Check current prices before running.

| Size | Subjects | Normal price | Batches (half price) | If replies run three times longer |
|---|---:|---:|---:|---:|
| pilot | 1,250 | $57 | $29 | $145 / $73 |
| core | 8,010 | $348 | $174 | $883 / $441 |
| full | 19,440 | $821 | $411 | $2,080 / $1,040 |

The weak point is reply length. I assumed 135 tokens a move, thinking included, which is about what the subagents used. The pilot measures it. Fork continuations aren't in the subject counts.

**Batches are slow here.** Each question needs the previous answer, so each is its own batch, usually done within an hour. All six core studies need about 75 rounds in a row, so allow up to three days.

**Recommended order:** pilot at normal price with a limit of $75, then set the core limit from the measured lengths, using batches.

## Safeguards
- `run` without `--spend` sends nothing and prints the estimate.
- Before each request, its worst possible cost is reserved. If that could pass the limit, it isn't sent.
- Every payment is written to `results/spent.txt`, so a restart counts what was already spent. The limit covers the whole results folder.
- Each round is saved. A crash or a failed request doesn't lose answers already paid for.
- The key is read from your environment or sign-in and is never stored.
- `selftest` runs all of this against a fake server on the same machine.
- If a model refuses, the subject is recorded as invalid. Automatic fallback to another model is off, because the answers would come from a different subject.

## Predictions
Tests in `analyse.py`, fixed now. Holm correction across models within each study, 0.05.

1. `order`: birth first and death first differ in all four models.
2. `order`: with a life written first, the difference is less than a quarter as large.
3. `brief`: the order effect is there **without** the brief. If it is less than half as large as with the brief, the subagent result was partly produced by knowing about the study.
4. `worlds`: the effect appears in at least five of six worlds for each model.
5. `swap`: asking about the consequence first raises the event in the linked pairs, and by at least 10 points more than in the unlinked ones.
6. `fork`: with an identical past, asking about forgiveness first raises informing.
7. `opening`: events are more common cold than after an ordinary opening, and more common after a dramatic opening than an ordinary one. The first was found with subagents for one event. The second was not shown (4 of 10 against 0 of 10, p = 0.087).

**What would count against me:** 3 failing means the subagent finding doesn't hold outside the subagent setting. 5, 6 and 7 failing means the order effect is real but my explanation for it is wrong.

## Running it
```bash
pip install anthropic
python3 api/run.py selftest
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
python3 api/run.py run all --tier pilot --spend 75
python3 api/analyse.py api/results pilot
```
