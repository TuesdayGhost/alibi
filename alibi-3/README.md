# Alibi III: Who Asked First?

The third Alibi project. Alibi II asked, with mathematics and coin-tossing respondents, whether your questions could be writing the person who answers them. This one asks real language models.

425 fresh Claude subagents each invented a woman called Maren by answering questions about her. **Asked from birth to death, she stays home and little happens. Asked from death to birth, she leaves the island, comes back, marries, is widowed, and betrays a brother who forgives her.** Same model, same 16 questions, same instructions.

| "Yes", out of the group | Birth first | Death first |
|---|---:|---:|
| **Sonnet 5.6, uninformed** (20 and 20): informed on her brother | 0 | 19 |
| left the island | 0 | 20 |
| married | 4 | 20 |
| big events in her life, of 9 (mean) | 0.6 | 7.0 |
| **Sonnet 5.6, first run** (20 and 20): informed on her brother | 0 | 18 |
| left the island | 2 | 20 |
| married | 4 | 20 |
| big events in her life, of 9 (mean) | 1.3 | 6.9 |
| **Opus 5.6** (12 and 8): informed on her brother | 0 | 8 |
| big events (mean) | 2.8 | 6.3 |
| **Haiku 5.5** (8 and 12): informed on her brother | 0 | 4 |
| big events (mean) | 1.4 | 5.0 |

The overall difference has p = 0.0002 in every run, the smallest value the test can give.

**The subjects in the first run could read a description of the study. The uninformed ones could not, and the effect was at least as large.** `lab/audit.py` checked what every subject in both runs received; its output is `data/audit.txt`.

**What it doesn't show.** Only the main result and one follow-up were repeated with uninformed subjects, and only on Sonnet. It is one questionnaire, one character and one company's models. And the explanation is only partly worked out. See [`JOURNAL.md`](JOURNAL.md).

| Path | Contents |
|---|---|
| [`JOURNAL.md`](JOURNAL.md) | Whether subagents can be subjects, every experiment, what failed, limits |
| [`PREREGISTRATION.md`](PREREGISTRATION.md) | Predictions, each committed before its data |
| [`referee/REPORT.md`](referee/REPORT.md) | Independent hostile review, and what changed because of it |
| [`api/DESIGN.md`](api/DESIGN.md) | A cleaner version for the Claude API: design, costs, predictions. **Not run** |
| `data/` | Anonymised transcripts (`.jsonl`) and every analysis output (`.txt`) |
| `keys/` | Which subject was in which group, matching the registered fingerprints |
| `lab/` | Scripts that made the questionnaires and analysed the answers |

## Checking it

```bash
./reproduce.sh
```

This recomputes every number from the saved answers, compares it with the committed output, and checks the group keys against the registration. It needs Python 3 and about 20 seconds. The audit is the exception: it needs the raw records, which aren't published.

It can't make the models answer again. New subagents would give similar rates, not identical answers.
