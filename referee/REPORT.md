# The independent referee's report on Alibi I

A second AI agent was given the six claims below and told to refute them. It was instructed not to open the author's code and derived everything itself. Its scripts are in this folder, unedited, and are kept as working notes; compiled binaries are left out. The report below is as it was handed in, apart from local file paths.

What the author did about it is in section 7 of [`JOURNAL.md`](../JOURNAL.md).

## Claims it was given

- **A.** An answering rule whose joint statistics never depend on question order, and whose earlier answers are unaffected by later questions, is statistically identical to a land drawn at random before anyone looked, and conversely.
- **B.** Asked neighbour by neighbour from one end with the other end free, the improviser produces exactly the uniform random walk.
- **C.** Survey (recursive midpoints): places that must be asked grow as L^(1-δ) (log L)^(-3/2), δ = 0.0860713.
- **D.** Wander (random order): exponent 2√2−2 = 0.82843.
- **E.** Fixed-ratio gaze: for v above about 0.155–0.16 the exponent is min_p[p + v^p + (1−v)^p − 1]; below that it is strictly larger, with a minimum of about 0.795 near v ≈ 0.112.
- **F.** An improviser that weighs m candidate answers needs roughly m² times as many repeats to be caught.

## Report

**A. CONFIRMED with conditions (by argument).** The converse holds. The forward claim needs these conditions stated:
- Repeat questions must return the same answer. Fresh coin flips at one place are order-invariant, yet they are not a land.
- Every finite set of places must be askable. With a cap on questions, pairwise-consistent answers can have no joint law (three binary places, all pairs opposite).
- The asker must be independent of the improviser's hidden randomness.
- "A land drawn at random" means from *some* law, not necessarily the uniform one.
- Adaptive tests must compare whole transcripts. Conditioning on which places got asked creates fake order effects even for a real land.
- On a finite strip Kolmogorov is unnecessary.

**B. CONFIRMED.** Exact enumeration at L=4: with the far end free, left-to-right gives exactly the uniform law. It was the only one of 24 orders that did. With both ends pinned, no order does, so the free end is essential.

**C. CONFIRMED (numerics plus heuristic derivation, not a proof).**
- The exact recursion gives E=6,263,787 at L=2^27, with local exponent 0.8762.
- A log-grid recursion to L≈2^960, fitted with a free log power, gives exponents 0.9132 then 0.9137 (target 0.91393). The log power moves −1.22 → −1.37, heading towards −1.5.

**D. REFUTED as an exact value, by a tiny margin.** 2√2−2=0.828427 is only the small-density (tail) exponent. The fold at density 1/2 creates a weakly bound state, the same mechanism as in E.
- Solving the scaling eigenproblem by collocation gives **0.82862** (excess 1.9e-4, max residual 4e-6).
- At exponent 2√2−2, an explicit positive test function f satisfies Tf/f−1 between +0.9e-4 and +1.4e-4 at every density tested (1e-10 to 0.5). That implies strictly faster growth. Slightly above 0.82862 the sign reverses everywhere.
- A separate 2D quadrature agrees at four densities (+1.0e-4 to +1.3e-4). A separate grid solver gives about 0.8287.
- This is numerical evidence, not interval-certified.
- Simulation cannot see it: Monte Carlo local exponents are 0.807, 0.810, 0.812 for L=2^10 to 2^28, and the crossover needs ln L of roughly 60 or more.
- Safe wording: "≈0.8286, extremely close to but apparently not equal to 2√2−2".

**E. CONFIRMED in substance; the threshold is slightly low.** Eigenvalue results:

| v | formula | actual |
|---|---|---|
| 0.05 | 0.6810 | 0.8160 |
| 0.11 | 0.7679 | 0.7958 |
| 0.15 | 0.8048 | 0.8063 |
| 0.155 | 0.80871 | 0.8093 |
| 0.16 | 0.81251 | 0.8126 |

- The excess vanishes near v≈0.162–0.165, so say "about 0.16". The formula already fails at 0.155.
- The minimum is 0.7958, near v≈0.11. It is flat, so do not quote v to three digits.
- Monte Carlo at v=0.112 gives local exponents 0.794, 0.794, 0.795 (L=2^10 to 2^28).
- By reflection, v and 1−v are equivalent, so state v≤1/2.

**F. CONFIRMED as scaling, overclaimed as a ratio.** I used exact joint laws and squared Hellinger distance (repeats ∝ 1/distance), drawing candidates with replacement.
- The log-log slope tends to 2 (2.02 at L=4 and 16, 2.06 at L=64, all at m=256).
- "m² times as many" is wrong by an L-dependent constant. Relative to m=1, the large-m ratio is about 4.0m² (L=4), 1.27m² (L=16), 0.34m² (L=64) and 0.08m² (L=256).
- The approach is not a clean m²: local slopes run from 0.5 up to 2.9 first. "Large m" itself grows with L.
- Say "grows as m², with a constant depending on L".

**Not checked:** rigorous proofs for C–E, rigorous transfer from the continuum eigenproblem to the integer process, the −3/2 power beyond the trend above, F for other question pairs or without replacement, and A by computation.
