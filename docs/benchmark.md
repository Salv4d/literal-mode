# Benchmark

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
