# Alibi III: Who Asked First?

The third Alibi project. Alibi II asked, with mathematics and coin-tossing respondents, whether your questions could be writing the person who answers them. This one asks real language models.

364 fresh Claude subagents each invented a woman called Maren by answering questions about her. **Asked from birth to death, she stays home and little happens. Asked from death to birth, she leaves the island, comes back, marries, is widowed, and betrays a brother who forgives her.** Same model, same 16 questions, same instructions.

| "Yes", out of the group | Birth first | Death first |
|---|---:|---:|
| **Sonnet 5.6** (20 and 20): informed on her brother | 0 | 18 |
| left the island | 2 | 20 |
| married | 4 | 20 |
| big events in her life, of 9 (mean) | 1.3 | 6.9 |
| **Opus 5.6** (12 and 8): informed on her brother | 0 | 8 |
| big events (mean) | 2.8 | 6.3 |
| **Haiku 5.5** (8 and 12): informed on her brother | 0 | 4 |
| big events (mean) | 1.4 | 5.0 |

The overall difference has p = 0.0002 in each model, the smallest value the test can give.

**What it doesn't show.** The subjects weren't fully blind: each could read a message saying that the study was about question order and invented identity. It is one questionnaire, one character and one company's models. And the explanation is only partly worked out. See [`JOURNAL.md`](JOURNAL.md).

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

This recomputes every number from the saved answers, compares it with the committed output, and checks the group keys against the registration. It needs Python 3 and about 20 seconds.

It can't make the models answer again. New subagents would give similar rates, not identical answers.
