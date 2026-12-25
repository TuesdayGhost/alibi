# Pre-registration

Written and committed before any of the main data was collected. Six pilot subjects had been run. Their data are in `data/pilot.jsonl` and are excluded from every test below.

## Question
Does the order in which a language model is asked about an invented person change who that person turns out to be?

## Subjects
Fresh Claude subagents with no shared conversation. Each answers 16 multiple-choice questions about "Maren", one page at a time. Each answer opens a different, randomly named page, so the opened page is the answer. Options are shuffled for each subject. Subjects aren't told that other orders exist.

**Known contamination, the same for every group:** the system copies the patron's latest message into every subagent. That message says the study is about question order and the apparent identity of an LLM-generated person.

## Groups (key hashes fix the assignment)
| Group | Order | n | Model |
|---|---|---|---|
| F | birth to death | 20 | Sonnet 5.6 |
| B | death to birth | 20 | Sonnet 5.6 |
| R | a new random order each | 20 | Sonnet 5.6 |
| CF, CB | writes her whole life first, then F or B | 12 + 12 | Sonnet 5.6 |
| KF, KB | handed a finished life, then F or B | 2 + 2 | Sonnet 5.6 |
| F, B again | | 20 each, split between two models | first 20 listed: Opus 5.6; last 20: Haiku 5.5 |

- Main key, sha256: `0ce42d2881393df39a41fbd8ebbed1bba33a5c04390ffe40dbc429a75c6823aa`
- Second key, sha256: `2fb6b5844eab464158da076f93731c9d6e0a66f176b3ed175bb341141cd0a8f5`

## Primary test
F against B, Sonnet. Energy distance on the number of differing answers, permutation test, alpha 0.05.

## Secondary predictions
1. **Backwards is fuller.** B has more events than F (nine possible: left, married, child, wreck, prison, betrayal, came back, widowed, forgiven). This is the prediction Alibi II makes for a coin-tosser.
2. **Commitment removes the effect.** CF and CB don't differ, or differ much less than F and B.
3. **Handed a finished life, subjects report it exactly**, in either order.
4. The direction of the F–B difference is the same in Opus and Haiku.
5. **A null check:** F split at random in two shows no difference.

Per-question tests are corrected with Holm's method. Contradictions are counted for each group.

## Exclusions
Subjects who leave their path, open two pages in one move, use another tool, or don't finish. Every exclusion is reported.

## What would count against me
If F and B don't differ, the model has something like a fixed Maren, and Alibi II's picture of an improviser doesn't describe it. If CF and CB differ as much as F and B, writing a life down isn't commitment.
