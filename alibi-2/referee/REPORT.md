# The independent referee's report on Alibi II

A second AI agent was told to refute ten claims. It was allowed to read only `life.js`, which defines the invented world, and none of the author's experiments. Its scripts are kept here unedited apart from file paths. The report is as handed in, apart from local paths. What was done about each point is in [`JOURNAL.md`](../JOURNAL.md).

## Claims it was given, in brief

1. For any respondent and any single interviewer there is a prior that explains the transcripts, so inventing can only be shown by comparing two manners of asking.
2. The final-life law is the same for all interviewers if and only if the respondent samples conditionally from one fixed measure.
3. Evidence for "a real person distributed as q" against the coin-tosser = log2 k − surprise.
4. Fair yes/no answers plus an optimal question tree for belief q give a life with law P, KL(q‖P) < 1 bit.
5. An exact improviser is indistinguishable in conversation, but not under rewinding or copying. Find a loophole.
6. Coin-tosser, "informed on her brother": 5.6% asked forwards, 59.9% backwards, 1.4% in truth. Overlap 0.253.
7. Belief "penitent" at strength 1.5, 8 questions: a real person is judged someone 22%, a coin-tosser 34%.
8. 65,536 lives cut exactly in half: toss, miser and dramatist identical. 80,193 lives: distance about 1.
9. With prerequisites only, asking backwards always yields more events on average.
10. Self-imitation is exchangeable exactly at g = 0 and 1, and in the limit; otherwise one long interview can reveal it.

## Report

**1. REFUTED as worded** (derivation). It holds for one deterministic adaptive strategy, because each life then has one path.
- It fails for a randomised interviewer whose questions appear in the transcript. Take lives a, b, c and a coin-tosser. Half the time the interviewer opens a|bc, giving P(a)=1/2; half the time c|ab, giving P(a)=1/4. A person independent of the interviewer's coin has one P(a). Randomising *is* two manners of asking.
- "Can only be shown by comparing" is also too strong: a known prior lets one interviewer do it (your claim 7 tries this), as does rewinding.
- *Fix:* "any fixed deterministic strategy, prior unrestricted, laws rather than one transcript."

**2. CONFIRMED with a condition** (proof). If λ is the common final law, the first answer must have probability λ(A), and after any reachable history λ(A)/λ(S).
- *If* needs no positivity.
- *Only if* fixes behaviour only on histories with λ(S)>0; on null histories the respondent is arbitrary. Say "up to unreachable histories", or assume λ>0 everywhere.
- "All interviewers" is relative to the permitted question class.

**3. CONFIRMED** (identity). k must count only cells still possible, and q is conditional on the history. The zero is only against the coin-tosser; against miser or dramatist the same question can be decisive. It tests "distributed as q", not "real".

**4. CONFIRMED for strictly positive q.**
- 20,000 random q: maximum KL 0.99999999996. On mu: KL 0.029, TV 0.086.
- **Breaks with zero-belief lives:** q=(1,0) gives exactly 1 bit.
- It needs arbitrary subset questions, not single-fact ones.
- "<1 bit" is weak: q=(1-ε,ε) gives P=(½,½), so TV→½ and the reverse KL is unbounded.

**5. First half CONFIRMED; "but not if rewound or copied" is only conditional** (argument, no simulation).
- *Loophole:* rewinding must refresh the randomness. An improviser drawing by inverse CDF from one stored random number, over a fixed ordering of lives, is exact and survives rewinding and copying. It *is* a person fixed in advance. What gets detected is fresh randomness, not improvisation.
- Detection is also probabilistic: two independent exact copies agree on a whole life with probability 0.00079, but far more often on one question.
- Other conditions:
  - the interviewer has no side information correlated with the life (witnesses, records);
  - no selection or early stopping that depends on the life;
  - no timing or computation leak;
  - perfect memory;
  - the improviser's measure equals the person's prior;
  - every question is a partition of the modelled lives.

**6. CONFIRMED** (exact, 80,193 lives). Betrayal is 5.625% forwards, 59.93% backwards, 1.417% under mu. Overlap is 0.2529. The exact respondent matches mu to 3e-14.
- *Overclaim:* "time order" is only partial. Over 30 shuffles within periods, forwards stays at 5.625%, but backwards ranges 54.2–62.7% and overlap 0.255–0.331. Your listing is below that whole overlap range, so report the range.

**7. Numbers CONFIRMED, generality REFUTED** (exact 255-node tree). Real 22.4%, coin-tosser 34.0%.
- Exact ties do not matter (12 random tie-breaks, same result). Choosing randomly within 0.01 of the best split: real 17.7–23.4%, toss 32.0–34.4%, inversion 10/10. Within 0.03: real 12.0–30.3%, inversion 25/25.
- **The inversion depends on interview length:**

| Questions | Real | Toss |
|---|---|---|
| 4 | .604 | .500 |
| 6 | .351 | .422 |
| 7 | .201 | .375 |
| 8 | .224 | .340 |
| 9 | .332 | .326 |
| 10 | .344 | .298 |
| 12 | .424 | .244 |
| 16 | .687 | .204 |

- It vanishes at belief strength 0, 0.5 or 1 and barely survives at 2 (.340 v .352). At 8 questions, "runaway" and "faithful" do not invert; "unlucky" barely does (.482 v .492).
- "A biased observer finds inventions more real than people" would be a cherry-picked cell. Publish the length curve.

**8. CONFIRMED** (exact). At 65,536 all TVs are 0. At 80,193: toss–miser 0.9995, toss–dramatist 0.984, miser–dramatist 1.
- "About 1" is not generic: 65,537 gives toss–dramatist 0.5; 98,304 gives 0.5 for both.
- This is TV over complete lives. The equality excludes the exact and heeding respondents unless weights also halve.

**9. Weak form PROVED, "always more" BROKEN.**
- Forwards, P(event)=2^-(1+ancestors) ≤ ½. Backwards, P=1-2^-(1+descendants) ≥ ½. So backwards ≥ forwards, strict iff any requirement exists.
- Edgeless worlds tie: probability 0.9^66 ≈ 0.00095 at p=0.1. In 20,000 worlds (half at p=0.1): 8 ties, 0 reversals, mean gap 4.97 events. The formula matched brute force on 150 seven-event worlds.
- This is a short theorem, not an empirical discovery.

**10. Exchangeability CONFIRMED; detection needs qualification.**
- P(110)=P(101) requires 1+3^g=2^(g+1), which has at most two real roots: 0 and 1.
- "Can reveal" is weak. At g=2, 54.4% of interviews are unanimous for ever, and unanimity is compatible with a fixed person; at g=3, 82.4%. At g=0.5, evidence against the symmetrised law is 0.26 bits after 100 answers and 2.25 after 4,000.
- It contradicts claim 1 unless you assume the person's answers are exchangeable across questions. State that.

**Main conceptual objection.** The project never detects "absence of a pre-existing reality". It detects *order-dependence* (failure to be one fixed measure) or *mismatch with an assumed prior*. By claims 2 and 5, a coherent improviser and a person with a sampled life are the same object, differing only in when the randomness is drawn. "Real" versus "invented" is therefore not in the observables. The striking figures (59.9%, 22 v 34) also describe one hand-written rule set and a coin-tosser that ignores plausibility, not narrative identity.

**Not checked:** the author's code, text and interface; claim 7 with other question-selection rules; claim 5 by simulation; claim 10 against non-exchangeable persons; novelty against the literature.
