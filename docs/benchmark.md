# Benchmark

Run on 2026-11-27 with `claude-fable-5-2`. Each test case was run once with the skill and once
without it, and an independent model grader checked every assertion.

## Result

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

## Limits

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

The six cases are in [`skills/literal-mode/evals/`](../skills/literal-mode/evals/). Each
folder has the prompt (`prompt.md`), the expected outcome (`case.yaml`) and one file per
assertion (`graders/`).
