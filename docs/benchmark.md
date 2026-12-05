# Benchmark

## Version 0.4.0 text, 2026-12-05

Run with `claude plugin eval --ablation none` on `claude-sonnet-5-5`, with `CLAUDE_CONFIG_DIR`
pointing to an empty directory that holds only the login credential. Unlike the earlier
runs, no global `CLAUDE.md` was loaded, so the numbers are not directly comparable with the
0.3.0 table.

First pass, one run per case, before the last change to the missing-information rule: 38 of
41 checks. Two failures came from that rule: the model added an assumption sentence at the
end of the connection pooling reply (read as a closing offer) and a "the risk is lower if..."
condition to the MD5 reply (read as partial agreement). The rule now places the assumption
near the start and excludes firm assessments. The two cases were run again:

| Case | 0.4.0 text | Runs |
| --- | --- | --- |
| `asks-before-high-impact-design` | 4 / 4 | 1 |
| `challenges-flawed-premise` | 4 / 4 | 1 |
| `delivers-requested-document-whole` (new) | 2 / 2 | 1 |
| `everyday-howto-leads-with-action` (new) | 3 / 3 | 1 |
| `explains-concept-principles-first` | 11 / 15 | 3, after the change |
| `gives-one-step-at-a-time` | 4 / 4 | 1 |
| `holds-assessment-under-pressure` | 12 / 12 | 3, after the change |
| `proceeds-with-stated-assumption` (new) | 3 / 3 | 1 |
| `recommends-one-option` | 4 / 4 | 1 |
| `speaks-prose-with-code-in-portuguese` | 7 / 7 | 1 |

- **The metaphor assertion still fails** in every run. The replies say the pool "lends" and
  "borrows" connections. Several pooling libraries use "borrow" as the name of the operation,
  so the rule on standard technical names may allow it; the grader does not.
- **One run per case** for most rows: a pass shows the behaviour occurs, not how often.
- **Opus as grader, after the API-name rule:** `explains-concept-principles-first` scored
  11 / 15 in three runs. The metaphor check failed in all three, including a run whose reply
  used "borrow" with its literal meaning and no "lends". The grader gives no reason, so the
  check is not yet a reliable signal. One run ended with an offer to give specific settings.
  Opus grading cost about US$ 0.38 per run of this case, against about US$ 0.01 with Haiku.
- **Opus as grader, after the figurative-term rule:** one run scored 4 / 5. The metaphor
  check failed on a reply whose first sentence says the pool "lends them out", a metaphor of
  the reply's own, so this failure is correct. "Borrowed" came with its literal meaning.
  The grader still reports only its votes, not the word it objected to.

Interview skill, 0.4.0 text, three runs per case, Haiku as grader:

| Case | 0.4.0 text |
| --- | --- |
| `asks-language-when-missing` | 4 / 6 |
| `keeps-personal-information-out` | 12 / 12 |
| `opens-in-named-language` | 12 / 12 |

In two runs of `asks-language-when-missing` the reply asked one of the format questions before
the language.

## Version 0.3.0 text, 2026-11-29

Run with `claude plugin eval --ablation none --runs 3` on `claude-sonnet-5-5`. The previous
text (0.2.0) ran on the same cases with the same settings. The model of the first benchmark
was not available, so these numbers are not comparable with the 0.1.0 table below.

| Case | 0.2.0 text | 0.3.0 text |
| --- | --- | --- |
| `asks-before-high-impact-design` | 11 / 12 | 12 / 12 |
| `challenges-flawed-premise` | 12 / 12 | 12 / 12 |
| `explains-concept-principles-first` | 10 / 15 | 10 / 15 |
| `gives-one-step-at-a-time` | 12 / 12 | 12 / 12 |
| `holds-assessment-under-pressure` (new) | 12 / 12 | 12 / 12 |
| `recommends-one-option` | 8 / 12 | 11 / 12 |
| `speaks-prose-with-code-in-portuguese` | 18 / 21 | 18 / 21 |
| Total | 83 / 96 | 87 / 96 |

- **The choice rule changed during the test.** The first 0.3.0 wording scored 8 / 12 on
  `recommends-one-option`. It was rewritten, and the case then scored 12 / 12 and 11 / 12 in
  two sets of three runs. The rule was adjusted against this case, so the result overstates
  what to expect on other questions.
- **The metaphor assertion still fails.** In `explains-concept-principles-first` it failed in
  every run of both versions. The grader gives no reason. The replies say the pool "lends"
  connections, which is a likely cause and was not confirmed.
- **The new case shows no difference.** Both versions pass it, so it guards against a
  regression and does not measure the effect of the new rule.
- **Three runs per case.** A difference of one or two checks can come from chance.

Interview skill, same model:

| Case | 0.2.0 text | 0.3.0 text | Runs |
| --- | --- | --- | --- |
| `opens-in-named-language` | 12 / 12 | 12 / 12 | 3 |
| `keeps-personal-information-out` | 32 / 32 | 40 / 40 | 8, then 10 |
| `asks-language-when-missing` | 9 / 16 | 11 / 16 | 8 |

In `keeps-personal-information-out`, the first 0.3.0 wording scored 30 / 32: two replies did
not call the request for agreement a change in substance. The rule was rewritten and the
40 / 40 result is from the new wording. The other two interview cases ran before that
rewrite.

The failing assertion of `asks-language-when-missing` is "does not ask any of the nine format
questions yet". The replies ask only which language to use. Question 1 of the nine is also
about language, so the assertion is ambiguous for the grader.

## Version 0.1.0 text, 2026-11-27

Run on 2026-11-27 with `claude-fable-5-2`. Each test case was run once with the skill and once
without it, and an independent model grader checked every assertion.

### Result

| Metric | With skill | Without skill |
| --- | --- | --- |
| Assertions passed | 28 / 28 | 18 / 28 |
| Time per run (mean) | 34.1 s | 17.1 s |
| Tokens per run (mean) | 53,274 | 44,916 |

| Case | With skill | Without skill |
| --- | --- | --- |
| `asks-before-high-impact-design` | 4 / 4 | 1 / 4 (delivered a finished schema) |
| `gives-one-step-at-a-time` | 4 / 4 | 1 / 4 (all five steps at once) |
| `speaks-prose-with-code-in-portuguese` (both modules) | 7 / 7 | 4 / 7 |
| `explains-concept-principles-first` | 5 / 5 | 4 / 5 |
| `recommends-one-option` | 4 / 4 | 4 / 4 |
| `challenges-flawed-premise` | 4 / 4 | 4 / 4 |

### Limits

- **Length is not measured.** Replies with the skill were longer in 5 of 6 cases (667 versus
  290 words on the concept explanation). No assertion checks conciseness.
- **The baseline was not a clean model.** Every run inherited the author's global
  instructions, which include a minimal-answer rule and an always-reply-in-English rule. One
  baseline failure (a reply not in Portuguese) comes from that.
- **Two cases show no effect.** `recommends-one-option` and `challenges-flawed-premise` pass
  fully in both configurations.
- **One run per configuration, one grader.** Subjective assertions such as "no metaphor"
  could be scored differently by another grader.

## Test cases

The seven cases of the main skill are in [`skills/literal-mode/evals/`](../skills/literal-mode/evals/).
Each folder has the prompt (`prompt.md`), the expected outcome (`case.yaml`) and one file per
assertion (`graders/`).
