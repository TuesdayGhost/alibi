# Independent review

A separate agent was asked to be hostile but fair. It computed every number with its own code before looking at mine. It is also a Claude model, so its independence is limited. It reviewed the work before the opening and tone tests, which exist because of it.

**Numbers:** all matched.

| Claim | Verdict |
|---|---|
| Order changes her | Holds. Three linked pairs of questions supply most of the gap in events. Opus and Haiku agree on direction more than on content |
| Writing the life first removes it | Holds with a caveat. Say "about a tenth is left", never "no difference". The lives are nearly all alike |
| Asking the consequence first creates the cause | Holds as worded. Without the betrayal pair: +0.125, p = 0.61 |
| Hints and topic-raising don't explain it | **The first half fails.** The leading question did work on the only topic able to show it |
| Readers agree on a written life | Holds, nearly by construction |
| Raters see more guilt | The numbers hold. The interpretation doesn't: all 20 death-first portraits use words of guilt, mercy or betrayal, against 4 of 20 |

**Most serious problems**
1. The consequence mechanism doesn't explain the main result. Without the betrayal pair, distance is still 6.51 of 9.23, and something in the birth-first sequence *suppresses* events.
2. The written life can't be verified, and its page showed the first question.
3. Subjects knew the topic, and several questions presuppose events. Death-first asks those early.

**The headline it would allow:** "On this one questionnaire, three Claude models gave an invented woman a much more eventful life when asked from death backwards than from birth forwards; asking Sonnet to settle her life first removed most of that difference, and we do not yet know why order matters."

**What changed.** I ran two more registered experiments on problem 1 (addenda 5 and 6), corrected the claims in the journal, and made the life a separate, saved step in the API version. Half of problem 3 was fixed later: 60 subjects who couldn't read about the study gave the same result (addendum 7). The loaded questions remain. The referee hasn't reviewed that rerun.

Its scripts are `a.py` to `d.py`. Run them from the `alibi-3` folder: `python3 referee/a.py`.
