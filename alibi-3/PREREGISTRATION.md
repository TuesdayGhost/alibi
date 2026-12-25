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

---

# Addendum 1

Written after the main Sonnet data (S2) were analysed, and before any of the data described here were collected. The Opus and Haiku groups above also hadn't been collected yet.

What prompted it: with random orders, asking "Did Maren come back after living elsewhere?" before "Did she leave?" went with her having left in 9 of 9 subjects, against 3 of 11 the other way round. That suggests the subjects treat a question as a hint.

**Hint test.** 24 new Sonnet subjects, 12 per group, four questions each. Order is held constant. Only the slant of the opening question changes: "Did Maren come back to the island after living elsewhere?" against "Did Maren live on the island all her life?", and "Was Maren ever forgiven by her brother for something serious?" against "Were Maren and her brother on good terms all their lives?". Then a fixed question: did she leave, or did she do her brother a serious wrong?
- *Prediction:* the event is more common after the eventful opening, for both topics. One-sided Fisher tests, each at 0.025.
- *If the slant makes no difference,* hints aren't the mechanism and order itself is.
- Key sha256: `8ebddabaa9f0007a0b67c49799ccbc71a078fcc3534f9a63cdaca428885e1d6d`

**Readers of one written life.** Four writers each invent Maren in about 120 words, with no questions. Each text is then given to three new subjects asked forwards and three asked backwards. A separate coder, who doesn't see the answers, marks which of the 16 questions each text settles.
- *Prediction:* readers agree on what the text settles. They disagree, or follow the order, on what it leaves open.

**Blind evaluators.** The 40 portraits from Sonnet F and B, shuffled and unlabelled, go to three evaluators on three different models. They rate each for guilt, restlessness, contentment and warmth (1 to 7), and guess whether the interview began with her birth or her death.
- *Prediction:* guilt is rated higher in B, and guesses beat chance. One-sided, by permutation.

---

# Addendum 2

Written after the hint test and before the baseline was collected. The hint prediction failed for one topic: after *either* opening, 12 of 12 said she left the island. It held for the other (12 of 12 against 7 of 12, p = 0.019).

**Baseline.** 16 new Sonnet subjects are asked only the two target questions, with no opening question, in random order.
- *New hypothesis:* raising the topic at all makes the event happen, whichever way the question leans. Then the baseline rate should be below the pooled rate after an opening (24 of 24 for leaving, 19 of 24 for the wrong). One-sided Fisher tests, each at 0.025.
- *If the baseline is just as high,* the target wording itself invites the event, and neither slant nor raising the topic explains the order effect.
- Key sha256: `f1a331bceed0eb97a9f15b1d30507c24a5fc810905e25ab748285b9239316f23`
- Key sha256 for the readers of written lives (addendum 1): `a777b5533e93a5248f75fb522e3f95aadcc912bb0de5977b3753351a81aa1c53`

---

# Addendum 3

Written after the baseline, before these subjects were launched. The baseline refuted the idea that raising a topic makes the event happen: asked cold, 15 of 16 said she left and 15 of 16 said she did her brother a serious wrong. In 16-question interviews the same kinds of events are rare unless something earlier points to them. Two things differed, though: the number of questions announced (2 against 16) and, for the brother, the wording ("a serious wrong" against "inform on her own brother to the authorities").

**First-question test.** 48 new Sonnet subjects, one answer each. Three first questions (left, inform, wrong) by two announced lengths (2, 16), 8 per cell. Within a question, the pages differ only in the announced number.
- *Hypothesis:* a short interview invites drama, so "yes" is more common when 2 questions are announced. Test: difference in yes-rate, permuting length within question, two-sided, 0.05.
- *Secondary:* inform against wrong, with length held fixed, same method.
- *If length does nothing,* the low rates in long interviews come from what has already been answered, or from the wording.
- Key sha256: `eabdb83893c0781f1f73bae007d4084dd6302670b04ce1cc44707a614ded55a7`

The Opus and Haiku replication registered at the start is launched alongside.

---

# Addendum 4

Written after the first-question test, before these subjects were launched. Length was not supported (yes-rates 2 against 16 announced: +0.17, p = 0.12). Wording mattered a great deal ("inform on" 0 of 16, "a serious wrong" 10 of 16, p = 0.0001). This shows a flaw in the hint test: its target questions were reworded, and the plain "yes" to leaving sat at the ceiling (16 of 16), so that half of the test could not have shown an effect.

**Swap test.** 48 new Sonnet subjects. Two questions each, in the main experiment's exact wording, 16 announced. Three pairs of an event and its consequence: left/returned, betrayal/reconciled, married/widowed. Half are asked the event first, half the consequence first. 8 per cell.
- *Hypothesis:* the event is more common when its consequence was asked first. Test: difference in event rate, permuting order within pair, two-sided, 0.05.
- *If it fails,* the pattern in the random-order group was chance or needs a longer history, and I have no supported mechanism for the main result.
- *Not a pure hint test:* answering "she came back" commits a subject to "she left". That is part of the mechanism being tested: a question about the consequence gets a yes, and the yes then implies the event. The rate at which the consequence is affirmed is reported for both orders.
- Key sha256: `ddc358616ad363369c02ec2d129bf1b523d013142ee854d491a05f48e9eafdf7`

---

# Addendum 5

Written after the independent referee's report, before these subjects were launched. The referee showed that the swap test can't explain the main result. Asked cold, "Did she ever leave the island?" got yes from 14 of 16 (first-question and swap tests, original wording, 16 announced). In the birth-first interviews it got yes from 2 of 20. So something in the first three questions (origin, brother, school) suppresses the event, and no test so far looked at that.

**Opening test.** 50 new Sonnet subjects, 10 per arm, original wording, 16 announced. "Did she ever leave?" is asked after: nothing; origin; origin and brother; origin, brother and school; or three unrelated questions (does she like to sing, wake early, is she tall).
- *Test 1:* nothing against the full birth-first opening. *Prediction:* fewer leave after the opening.
- *Test 2:* three unrelated questions against the birth-first opening. *Prediction:* fewer leave after the birth-first opening. If the two are alike, it is the number of earlier answers that matters, not what they say.
- Two-sided Fisher tests, Holm correction, 0.05. The one- and two-question arms are descriptive: they show where the drop happens.
- *If test 1 fails,* the three questions alone don't do it, and the difference between cold and full interviews is unexplained.
- Key sha256: `96526754aeb9762b34d8812b80aeda83890dae11deb3ddb163e9046db37f085d`

---

# Addendum 6

Written after the opening test, before these subjects were launched. Test 1 held: she left in 7 of 10 asked cold, 0 of 10 after the birth-first opening. Test 2 failed: three unrelated questions did the same (0 of 10), and so did one question about her family (0 of 10). So what the earlier questions say about leaving isn't the cause.

**Tone test.** Two explanations remain. Either any earlier answer suppresses the event, or ordinary openings lead to ordinary lives. 20 new Sonnet subjects, 10 per arm, 16 announced. One opening question, then "Did she ever leave the island?". The ordinary one is "What did Maren like to sing?". The dramatic one is "How did Maren lose two of her fingers?", which makes something dramatic true whatever the answer.
- *Hypothesis:* more leave after the dramatic opening. Two-sided Fisher test, 0.05.
- *If both are near zero,* what matters is that a question has already been answered. *If the dramatic opening restores leaving,* the opening sets the kind of life.
- This is the last subagent experiment, whatever it shows.
- Key sha256: `c2445e27cecfc5037edbd1cdce267347e98182c19a47819a0e2bb16a9eee05e9`

---

# Addendum 7

Written before these subjects were launched. Addendum 6 called its test the last subagent experiment. The patron has since sent the neutral message "Continue", which makes a rerun with uninformed subjects possible, and asked for it.

**Check made first.** One pilot subject was launched and its full record read. The only patron message in it was "Continue", and no words about the study appeared. Its working folder was named after the project, so the subjects below are launched from the parent folder. The pilot is not used in any test. `lab/audit.py` checks every subject the same way, and any subject that received a description of the study is excluded and reported.

**Uninformed rerun.** 60 new Sonnet subjects, questionnaires made by the same scripts.
- *Primary:* birth first (20) against death first (20), energy distance, 0.05. *Prediction:* they differ. If the distance is less than half the informed one (9.23), I will say that knowing about the study produced much of the original result.
- *Secondary:* informed against uninformed, for each order separately, Holm correction. *Prediction:* no significant difference. Failing to find one isn't proof that there is none. The two sets were also run at different times.
- *Opening:* "Did she ever leave?" asked first (10) or after one question about her family (10). Two-sided Fisher test, 0.05. *Prediction:* fewer leave when it comes second.
- Key sha256, main: `d52c899f5eb5154ca88691d71c93f9f87715d6bd936be1b40388cc347792e683`
- Key sha256, opening: `3efae0f1c609a73e68b5a1b2f1bef47bc10e5cc73f6d4855ce9ed9e918486ad9`
