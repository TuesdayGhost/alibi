# Journal

## 1. Can subagents be experimental subjects?
**Yes, for comparing groups. No, for claims about untouched subjects.** I checked the raw records of what each subagent receives.

| Concern | Finding |
|---|---|
| Shared conversation | None. Subjects can't see this conversation, my plans, each other or other groups |
| **Contamination** | **The system copies the patron's latest message into every subagent.** It says the study is about question order, the apparent identity of an LLM-generated person, blinded subjects and control groups |
| Inherited instructions | A system prompt for an unrelated job. I used the agent type with the least baggage: 9,400 tokens against 65,000 for the general one |
| Awareness | Can't be checked. No subject mentioned a study in visible words, but all 1,164 recorded thoughts are blank |
| Reproducibility | Statistical only. No seed or temperature control |
| Independence | Separate contexts, same weights. Evaluators and referee are also Claude |

Every group got the same contamination, so it can't create a difference between groups by itself. It could still change how subjects respond to order. Only clean subjects can settle that.

## 2. Method
- Each question is a page. Each answer opens a different page with a random name, so the page a subject opens **is** its answer, and nobody has to interpret text.
- Options are shuffled for each subject. Groups were assigned at random, and a fingerprint of each key was committed before launch.
- 364 subjects, including 6 pilots kept out of all tests. No exclusions. Four more subagents wrote lives, one coded them, three rated portraits.

## 3. Results

**Order changes the life.** The README table. Random order falls between the two, closer to death-first. Splitting the birth-first group in half at random shows nothing, as it should.

**Settling her life first removes about nine tenths of the effect** (distance 0.84 against 9.23). What is left is significant (p = 0.007) and is one question: who was with her when she died. My design caused at least part of that. The page asking for the life already showed the first question, and for the death-first group that was the question. The subjects also kept the life to themselves, so I can't check their answers against it. The lives were nearly all alike, so this may be a shared stock character as much as a commitment.

**A finished text protects what it says, not what it leaves out.** Readers of the same written life never disagreed on what it stated. On gaps they sometimes did.

**Raters see it in the portraits.** Three models rated short character portraits without knowing the groups. Guilt averaged 1.8 for birth-first and 5.4 for death-first. But the portraits often mention the betrayal or the mercy, so the raters are partly reading the answers back.

## 4. Why does it happen?
Seven tries, in order.

| Idea | Result |
|---|---|
| Asking about a consequence creates its cause ("Was she forgiven?" makes a crime) | **Held** overall, p = 0.003, but one pair carries it. Asked first, "Did she inform on her brother?" got yes from 0 of 8. After "Was she ever forgiven by him?", 7 of 8 |
| A leading first question sways the next | **Half held.** For the brother, p = 0.019. For leaving, everyone said yes either way, so it couldn't show anything |
| Merely raising a topic makes the event happen | **Refuted.** Asked cold, it is just as common |
| A short interview invites drama | **Not shown**, p = 0.12 |
| *Referee:* consequences can't explain it all, because asked cold she usually leaves, and birth-first she doesn't | **Correct.** I had missed it |
| The birth-first opening (family, brother, school) roots her | **The drop is real, the reason was wrong.** She left in 7 of 10 asked cold and 0 of 10 after those questions, p = 0.003. But three unrelated questions did the same, and so did one |
| Ordinary openings make ordinary lives | **Not shown.** After "How did she lose two fingers?" she left in 4 of 10, after "What did she like to sing?" 0 of 10, p = 0.087 |

**The best account I have.** Two things happen. A question that comes first is answered as if it were the point of the story: *left the island?* got yes from 21 of 26 asked cold, and from 1 of 50 after any ordinary question. And a question about a consequence quietly supplies its cause. Birth-first spends its first question on her family and meets the causes before the consequences. Death-first meets "forgiven" and "widowed" early, and the past has to be built to fit.

The 21 of 26 and 1 of 50 pool several experiments, so they describe the data and aren't a test. Only one event was tried this way. "Inform on her brother" goes against the account: asked cold it got no from all 24.

## 5. What this does to Alibi II
Alibi II's improviser tosses fair coins. It predicted that asking backwards gives a fuller life, and that held here. But the reasons differ:
- **A question isn't neutral.** The coin-tosser ignores wording. Here "a serious wrong" got yes from 10 of 16 and "inform on to the authorities" from none. They are different acts, so this isn't pure wording, but no coin behaves this way.
- **Position matters by itself.** A coin doesn't care whether it is tossed first.
- **These improvisers never contradict themselves.** So Alibi II's main warning stands: consistency is no evidence that anyone was there.

"Identity" is also too strong a word for what changed. Her biography changed. Her manner hardly did: "patient" appears in 19 of 20 portraits in both groups, and rated warmth is the same.

## 6. Failed or corrected
- Six registered predictions failed: leading questions change whether she left; raising a topic makes the event happen; short interviews invite drama; unrelated openings don't suppress events; dramatic openings bring them back; raters can guess which interview a portrait came from. On the last, Sonnet got 38 of 40, Haiku 13 and Opus 4. Opus told the two groups apart almost perfectly, with the labels swapped.
- The hint test used reworded questions that nearly everyone answered yes. The swap test replaced it.
- One script gave a slightly different p-value on each run, and one output had no script. `reproduce.sh` caught both.
- The Opus and Haiku groups were registered at the start but ran late, after the swap test.

## 7. Next
1. **Clean subjects, free.** The contamination is the *latest* message from the patron. After a neutral one, such as "Continue.", new subagents wouldn't see the study described, and the main experiment could be repeated.
2. **The API version** in [`api/DESIGN.md`](api/DESIGN.md), above all the fork: the same interview, rewound and continued two ways.
3. **Models from other companies.** Everything here comes from one family.
