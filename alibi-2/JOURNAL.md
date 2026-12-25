# Research journal: A Life Already Written

The second Alibi project. Begun 06:14 UTC, 25 December 2026, after Alibi I was preserved.

## Short answers

**Were we detecting an absent reality, or the imperfections of one algorithm?** The imperfections. No conversation can detect the absence of a pre-existing person. It can only show that the answers don't all come from one fixed set of proportions, or that they don't match proportions you already assumed.

**When is an exact improviser indistinguishable from someone who was there?** Always, in conversation, if:
- each answer follows the true proportions of the lives still possible;
- everything said is remembered, and shared by all copies;
- your questions don't depend on its hidden randomness;
- you have no outside knowledge of the actual life, and you don't stop or select in a way that depends on it;
- you can't rewind, copy, time or inspect it.

Rewinding catches an improviser who throws *fresh* dice. One who threw a single die at the start, and works out each answer from it, survives rewinding too. But then every possible question already has one answer. The only thing left to call "not yet real" is that nobody has read it.

**How much of a life is foregone once you've asked about the death?** For a real person, surprisingly little, and no more than after asking about childhood. For an invented one, asking about the death first *fills the life up*.

**Can an observer manufacture a personality?** Completely, if the respondent ignores proportions. Not at all, if the respondent is real: no strategy moves the odds.

**What neither of us anticipated:** the more efficient your questions, the less they can tell you about whether anyone is there, and the more completely you meet your own expectations.

## 1. The model

I rejected heights. In Alibi I a question was a place. In a life, the questioner also chooses how finely to cut: "How did she die?" and "Did she die at sea?" are different questions about one fact. So:

- **World:** a finite set of possible lives, each with a weight.
- **Question:** any way of dividing the lives still possible into groups.
- **Respondent:** a rule for choosing a group, given how many lives each holds and how much they weigh.

One structural difference matters. Two lands can always be merged into a third lawful land by taking the higher of the two at each place. Lives can't, because some events exclude others. That is why two biographies can be beyond reconciling.

The three layers you asked for are three different objects:

| Layer | What it is | On the page |
|---|---|---|
| Logical necessity | Every remaining life agrees | A black tie marked "must be" |
| Statistical tendency | The weight of the remaining lives | Percentages and thickness of thread |
| Narrative interpretation | A reader's scoring rule, absent from the world | Dye, chosen by the visitor |

The test world is an invented islander, Maren: 16 facts, 20 rules, **80,193 possible lives**. That is few enough that every probability below marked *exact* is computed over all lives, with no sampling.

## 2. Astra's experiment, and where I disagree

I reproduced Astra's table on the original engine (`lab/astra.txt`), including 48.36, 48.36, 48.36 on foot. I disagree with the reading in three ways.

1. **It is one measurement, printed three times.** With the same seeds for each keeper, all 50 walks gave the *same land in all 4,225 places*. With independent seeds the averages are 48.3, 49.0 and 48.3, each ± 0.3.
2. **Walking erased nothing, because there was nothing there to erase.** The keepers choose by position in a list. On foot every one of 109,033 menus had exactly two entries, and with two entries all three rules are the same coin toss. The keepers don't have hidden temperaments that walking suppresses. A temperament that is never consulted isn't being hidden.
3. **Give the keepers sight, and walking tells them apart dramatically.** I built a miser and a dramatist who look at what their answer leads to. On foot they left 0.00% and 65.04% foregone.

What *can* make different respondents identical is a perfectly even choice:

| Lives, cut as evenly as possible | Miser against dramatist (0 = identical, 1 = never the same life) |
|---|---|
| 65,536, every cut exactly in half | 0.000 |
| 80,193, some cuts uneven by one life | 1.000 |

So Astra was right that a manner of questioning can suppress differences. The condition is evenness, not walking, and it is knife-edged for anyone who maximises. (The referee notes that the jump isn't always to 1: with 65,537 lives, the coin-tosser and the dramatist are at 0.5.)

The converse question has a clean answer. **One respondent, several personalities:** the coin-tosser's Maren fits "the penitent" 4.2% of the time asked from birth and 52.5% asked from death. The real figure is 0.85%.

## 3. Hypotheses, and what became of them

| # | I expected | Result |
|---|---|---|
| 1 | Walking hides temperament | **Wrong.** See above |
| 2 | An efficient interviewer of a coin-tosser gets back exactly their own beliefs | **Wrong for ordinary questions, nearly right for fluent ones** |
| 3 | What a respondent yields is a geometric compromise between belief and truth | **Mostly wrong.** Fair only when the respondent already heeds reality closely |
| 4 | Asking about the death first settles more of the life | **Wrong for real people** |
| 5 | Asked backwards, an invented life is fuller | **Right, and a theorem** |
| 6 | An even cut erases every temperament | **Only if perfectly even** |
| 7 | The more someone imitates themselves, the easier they are to catch | **Wrong.** It rises, then falls to nothing |
| 8 | Prejudice makes real people look less real than coins | **Sometimes.** My first number was a lucky cell |

### The mirror (2, 3)
If yes/no answers are fair coins, a questioner's plan is a code, and each life turns up with probability 2^−(number of questions leading to it). Efficient questions give likely lives short codes. So the lives come back in the proportions the questioner expected.

With questions about one fact at a time the mirror is poor. Fluency improves it (`lab/language.txt`, exact):

| Belief "penitent": 76.5%. Truth: 0.85% | Found | Belief lost, in bits |
|---|---|---|
| One fact per question | 57.2% | 2.18 |
| Any function of two facts | 71.0% | 0.57 |
| Any function of three facts | 67.8% | 0.33 |
| Any grouping at all | 61.6% | 0.27 |

The information lost falls steadily, but the headline percentage doesn't. A single trait can drift while the whole gets closer. I'd have hidden that by quoting only the two-fact row.

Interviewing the real Maren the same way finds 0.85%, whatever the interviewer believes.

### The budget
For each answer, against a coin-tosser:

    surprise + evidence that someone is there = log2(number of possible answers)

A yes/no question carries one bit. What it teaches you about *who*, it can't spend on *whether*. After 8 questions, with a true picture of the island:

| Questions chosen for | Recognise the real Maren | Fooled by a coin |
|---|---|---|
| Most news | 61% | 40% |
| Least news | 97% | 3% |

To learn whether anyone is there, ask what you already know.

This is an ordinary likelihood ratio, and it is specific to the coin-tosser as the rival.

### Prejudice (8)
A real person who defies your expectations surprises you, and surprise counts against their existence. At first I found a real person credited 22% of the time against a coin's 34%, after 8 questions. The referee showed that this depended on stopping at 8. The full curves are in `lab/followup.txt`. With strong conviction the reversal appears for three of the four characters at some lengths (for "penitent" at strength 2, from 10 to 15 questions, as low as 2% against 17%). At strength 3 it never appears for "faithful".

### Order (4, 5)
Exact, coin-tosser, open questions:

| | From birth | From death | Truth |
|---|---|---|---|
| Informed on her brother | 5.6% | 59.9% | 1.4% |
| Was in prison | 24.2% | 52.5% | 4.9% |
| Nobody beside her at the end | 71.6% | 25.0% | 40.3% |
| Events in her life | 2.97 | 4.74 | 2.53 |

Only a quarter (0.253) of the invented person is common to both orders. After 14 orders it is 0.127. For the exact respondent it is 1.000 every time. My order within each period of life is a choice: shuffling it moves the 59.9% between 54% and 63%, and the overlap between 0.255 and 0.324.

**Why.** Where events need earlier ones and nothing is exclusive, a coin-tosser asked from the start gives an event with `a` ancestors a chance of 2^−(1+a). Asked from the end, an event with `d` descendants gets 1 − 2^−(1+d). So no event is above even odds one way or below it the other. I first presented this as "true in 900 random worlds". The referee found the proof.

**For a real person** the ending has no privilege. Asking age, manner of death and who was there forces 1.04 of the other 13 facts, against 0.74 for three childhood facts and 1.11 for three from the middle. The ending tells you 0.0488 bits about the beginning, and the beginning tells you 0.0488 about the ending. Those must be equal, since shared information has no direction. In random worlds with both prerequisites and exclusions, it was usually the *beginning* that forced more: the ending did so in only 26%, 9% and 2% of worlds, depending on how dense the rules were.

### Pushing
Using only one-fact yes/no questions and never lying, an interviewer can move the coin-tosser's rate of "penitents" from 1.0% to 71.9%, and "the one who got away" from 2.8% to 64.6%. These are lower bounds on the possible range. For the real Maren the same efforts gave 0.85% and 7.97%, the true rates.

### A self made of consistency (7)
Take someone with no hidden character who answers by imitating their own past answers, with strength g. At g = 1 the imitation is exactly proportional. That is Pólya's urn, and by de Finetti's theorem it is the same as a person with an inclination fixed in advance (checked to 2 parts in 10^15). Otherwise the order of answers gives them away, even in one interview:

| Strength | 0 | 0.5 | 1 | 1.25 | 2 | 3 |
|---|---|---|---|---|---|---|
| Caught in 1,000 questions (5% false alarms) | 5% | 19% | 5% | 64% | 28% | 7% |

I expected this to keep rising. It falls because a strong self-imitator hardens at once: always saying yes looks just like always being going to say yes. This test needs an assumption the others don't, that the questions are interchangeable.

## 4. Your questions

- **Can a biography emerge through questioning?** Yes, complete and consistent, with nobody behind it.
- **How does order shape it?** By deciding which facts are chosen and which are dragged along.
- **Can the ending determine the beginning?** Logically, a little. For an invented person it does something stronger: it makes the past happen.
- **Can two observers build incompatible, consistent versions?** Yes, if they question separate improvisers with fresh dice, even perfect ones. Two perfect ones agree on a whole life with probability 0.0008. With one memory, never.
- **Can an observer accidentally create the personality they think they've found?** Yes, and good technique makes it worse.
- **What stays undetermined?** Which reading is right, since the same finished life often fits two characters. And whether the life was fixed before it was asked about, which no transcript records.

## 5. Mistakes and corrections

- **Claim 1 was wrong as worded.** I said any single interviewer is always fooled. A randomised interviewer is really several. The claim holds for one fixed plan of questioning.
- **The rewinding claim was too strong.** See the short answers. The referee found the loophole.
- **I nearly published the prejudice result from one cell of a table.**
- **I called a theorem a finding.**
- **"Even cuts" was untested** until I found the miser and dramatist at distance 1.000 where I'd predicted 0.
- **A steering experiment ran away** with interviews hundreds of questions long. It now stops steering after 16.
- **Page bugs:** the verdict buttons showed in every mode, and on phones the threads ran through the questions.

## 6. The strongest objection

The referee's, and I accept it:

> A coherent improviser and a person with a sampled life are the same object, differing only in when the randomness is drawn. "Real" versus "invented" is therefore not in the observables.

So Alibi I's title question has no answer from inside. What both projects can measure is something narrower: whether one person could have given all the answers that all the askers received. I think that is a fair working definition of having a self, and it is the most useful thing to come out of this.

The second half of the objection also stands. The coin-tosser ignores plausibility, and Maren's island is a hand-written world. The percentages describe that world, not human memory or biography.

## 7. Prior art

See [`PRIOR-ART.md`](PRIOR-ART.md). The one to know is Garfinkel (1967): students put yes/no questions to a counsellor whose answers were random, and found them meaningful. The mirror is his experiment with numbers attached.

## 8. Next

- **Language models.** They improvise, and they neither ignore plausibility nor follow it exactly. How much of a character survives a change in the order of questions? The overlap measure used here could be applied directly, and forking the conversation would test the fresh dice.
- **Two askers, one memory.** Neither can see the other's questions. Whose Maren is she?
- **Presupposition.** "Why did you leave him?" creates a him. My questions never smuggle facts in. Real ones do.
- **Wasteful questions.** What is the best mixture of asking who and asking whether?
