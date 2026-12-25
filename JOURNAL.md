# Research journal: Alibi

Session began 05:41 UTC, 25 December 2026. Clock times are from the machine.

## 1. Ideas I considered

1. **A world with two arrows of time.** A reversible automaton with order imposed at both ends, so that memory-making creatures in each half disagree about which way time runs. Rejected: Schulman studied the physics in the 1990s, and the creatures would have been decoration.
2. **A language that grows from an error.** Agents share a code, and one mistake is copied until it becomes grammar. Rejected: it would have been a pleasant demo of a crowded field.
3. **A museum of extinct rules.** Automata whose laws mutate, with a historian who must infer dead laws from fossils. Interesting, but the difficulty would have come from my choice of noise.
4. **The improvised world.** John Wheeler described a game of twenty questions in which nobody has chosen a word. Each player only has to answer consistently with what was said before. What if a *landscape* worked like that? Could somebody inside find out?

**I chose the fourth.** It asks about observation and reality in a form that can be settled by counting. It also had the best chance of proving me wrong.

## 2. The setting

- **Law.** Neighbouring places differ in height by exactly one step.
- **Coin-tosser.** Holds no map. Asked for a height, it picks fairly among the values its earlier answers still allow.
- **Foregone.** My word for a place whose height is already forced although nobody asked it and nobody chose it.
- **Settled test.** On a line, a stretch of `l` steps with `D` steps down is settled exactly when `D` is 0 or `l`.

The law was chosen because "which heights are still possible?" has an exact, cheap answer (the tightest distance bound from the known places). `lab/test.js` checks that against brute force: 28,800 checks over all 82 lawful 3×3 fields.

## 3. What I expected, and what happened

### Expected: walkers can't catch it. True, on a line only.
Asked step by step into open country, each answer is a fair coin, which is the uniform random land.

I first believed this was general. It isn't. On a 2-D field, walk round one square of four places. The first and third corners agree 1/2 of the time, the second and fourth 3/4. Simulated: 0.5001 and 0.7501. A land that was there can't know which corner you started from, so both pairs must agree equally often.

### Expected: looking from afar leaves a mark. The size of it surprised me.
Halving a stretch with `D` down-steps splits `D` uniformly. Following that through gives a random multiplicative process, and the number of places that must be asked should grow as

    L^(1-δ) · (log L)^(-3/2),   δ = 1 - (1 + ln ln 2)/ln 2 = 0.0860713...

I recognised δ when I simplified the exponent. It is the Erdős–Tenenbaum–Ford constant, which governs how many distinct products appear in an N×N multiplication table. Ford's theorem has the same 3/2 power too, with L here in the role of log N there. Both problems ask how often a Poisson-like count with mean `c` reaches `c/ln 2`.

**First check nearly made me drop it.** The exact recursion up to L = 2^27 gave a local exponent of 0.876, not 0.914. That could have been a slow logarithm or a wrong theory. I rewrote the recursion on a logarithmic grid to reach L = 2^1000. There the local exponent is 0.9119, still climbing, and the fitted power of the logarithm has risen steadily from 1.17 (at 2^27) to 1.498.

### Expected: a formula for any fixed way of looking. Wrong below 0.16.
If you always look a fraction `v` of the way across each unsettled stretch, the same argument gives `min over p of p + v^p + (1-v)^p - 1`. That keeps falling as `v` shrinks, which cannot be right, since tiny `v` is walking, and walking has exponent 1.

So there had to be a break. An eigenvalue calculation finds it at v ≈ 0.16. Below that, the unsettled land stays near level ground instead of spreading over all slopes. The best fraction is about **0.11**, with exponent about **0.796**. I hadn't expected a best way of looking.

*Limit:* this is asymptotic. At L = 65,536 the exact recursion still favours v ≈ 0.2.

### Expected: looking at random gives 2√2 − 2 = 0.8284. Refuted, narrowly.
It is about **0.8286**. See the referee's report below.

### A better liar
Let the land imagine `m` answers and choose among them by how many whole worlds each leaves. Once `m` is past a few dozen, doubling it roughly quadruples the repeats needed to catch it by order effects: 22,000, then 110,000, then 470,000 for m = 32, 64, 128. The liar wins that race.

### The field (2-D)
Simulation only. From 9 to 257 places a side, looks needed grow roughly as side^1.7, from afar (local exponents 1.67–1.77) or at random (1.63–1.70). On foot, about half of all places at every size. I have no theory for it.

## 4. Mistakes

- **A solver that stopped too early** returned an exponent of exactly 1.0000. The suspicious roundness gave it away. `lab/slopeop.py` keeps the bug on record; `lab/slopeop2.py` replaces it.
- **Overflow.** The far recursion gave NaN past L = 2^500. I capped it there at first, then rescaled each level so it reaches 2^1000.
- **A wrong sentence.** I wrote that surviving a million looks takes a thousand times more effort. My own table says about 190 imagined answers. Corrected.
- **A game anyone could win.** At first "already there" meant a uniformly random land. Those are so flat that you could tell at a glance, using knowledge no inhabitant would have. Now the existing lands were themselves made up long ago for an earlier visitor. No single shape gives them away.
- **Trusting a pretty formula over my own output.** See the referee's report.
- **A picture that lied.** The base of the relief was drawn above low ground. Fixed.

## 5. Is the game fair?

Simple bots, 4,000 lands each, 40 looks (`lab/bot.txt`):

| Way of looking | Right |
|---|---|
| Only walks | 72% (75% is the ceiling for any walker) |
| Only looks from afar | 77% |
| Does both and compares | 90% |

You need two different kinds of looking. That was the point, and I had not been sure it would hold.

## 6. Arguing with myself

- **"Uncatchable means it was there" is a theorem about statistics, not existence.** If answers don't depend on the order of questions, and later questions don't alter earlier answers, there is a single probability law over whole lands that reproduces them (Kolmogorov's extension theorem). Whether that makes the land *real* is a further claim, and I don't think it can be derived.
- **The test assumes free curiosity.** A land made in advance by someone who knew where you would look is indistinguishable from one made up as you go. In physics this is the superdeterminism loophole in Bell tests.
- **An order effect has another explanation.** The land might exist and be disturbed by being looked at. I rule that out by the rule that answers never change.
- **Repeats need many equivalent places.** One visitor in one land with one history can't measure an order effect. They need regions they are willing to call alike.
- **How original is this?** Wheeler's game, multiplicative cascades and Ford's constant are all known. I haven't searched the literature for the combination, so I'd call it new to me and no more.
- **The arguments are heuristic.** Exact numerics support the exponents. I have not proved them.

## 7. The referee

I gave six claims to a second agent, told it to refute them, and kept it away from my code. It derived everything itself.

| Claim | Verdict |
|---|---|
| Uncatchable means equivalent to a fixed land | Holds, with conditions |
| Walkers can't catch it on a line | Confirmed; the far end must be free |
| From afar: exponent 1 − δ with a logarithmic correction | Confirmed independently, not proved |
| At random: exactly 2√2 − 2 | **Refuted** |
| Best fraction near 0.11, and the break near 0.16 | Confirmed; my minimum was slightly low |
| Lying cost grows as m² | Confirmed; the constant depends on distance |

**Where I was wrong.** My own solver had returned 0.82852 for looking at random, above the predicted 0.82843. I called that grid error, because the formula was pretty. The referee found the cause: the same pinning near level ground that bends the best-fraction curve also acts here, very weakly. I rebuilt the calculation on a finer grid (`lab/recheck.py`) and got 0.8286 as well. No simulation could have shown it, since the effect only appears at sizes near e^60.

**A second error it exposed.** I had cut the best-fraction calculation off too early, which gave 0.7949. The value is 0.7958.

**Does the same thing threaten the Ford constant?** It would if looking from afar had such a pinned state. Then the fitted log power would drift towards 1/2 and on to 0. Up to L = 2^1000 it climbs to 1.498 instead, and the eigenvalue approaches 1 − δ from below. I take that as good evidence, not proof.

**Conditions the theorem needs.** Asking twice must give the same answer. Any finite set of places must be askable. The visitor's choices must be independent of the land's hidden randomness. Comparisons must use whole transcripts, since picking out only the places that got asked creates false order effects.

## 8. Where to go next

- **Prove the 3/2 and find the constant in front.** The connection to Ford's theorem may be more than a coincidence of large deviations.
- **Explain the 1.7 in two dimensions.** Is it the same for looking from afar and at random?
- **Other keepers.** The miser and dramatist are playable, but I didn't analyse them. In single runs on the 65×65 field seen from afar, the miser left 21% foregone and the dramatist nearly 100%, so a keeper's temperament matters as much as the visitor's. `KEEPERS` in `land.js` takes one line per character.
- **Two visitors.** Each looks in a different way, and the land must satisfy both. Whose curiosity shapes it?
- **Stories.** A storyteller answering questions about a character is this machine. Do improvised people become foregone faster when you ask about their death first?
