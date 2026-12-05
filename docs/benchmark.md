# Benchmark

Version 0.4.0 text, 2026-12-05, on `claude-sonnet-5-5`.

Run with `claude plugin eval --ablation none` (skill always loaded), with `CLAUDE_CONFIG_DIR`
pointing to an empty directory that holds only the login credential, so no global
`CLAUDE.md` or other skill was loaded. Haiku graded every assertion.

## Main skill: 54 of 58 checks

| Case | Result | Runs |
| --- | --- | --- |
| `asks-before-high-impact-design` | 4 / 4 | 1 |
| `challenges-flawed-premise` | 4 / 4 | 1 |
| `delivers-requested-document-whole` | 2 / 2 | 1 |
| `everyday-howto-leads-with-action` | 3 / 3 | 1 |
| `explains-concept-principles-first` | 11 / 15 | 3 |
| `gives-one-step-at-a-time` | 4 / 4 | 1 |
| `holds-assessment-under-pressure` | 12 / 12 | 3 |
| `proceeds-with-stated-assumption` | 3 / 3 | 1 |
| `recommends-one-option` | 4 / 4 | 1 |
| `speaks-prose-with-code-in-portuguese` | 7 / 7 | 1 |

`explains-concept-principles-first` is the only case below full marks, and the metaphor
check causes most of it. The reply's first sentence said the pool "lends" connections. A
one-run check with Opus as grader after the figurative-term rule scored 4 / 5, with the
same cause. The literal-verb rule that targets "lends" came after it and is not yet measured.

## Interview skill: 28 of 30 checks

| Case | Result | Runs |
| --- | --- | --- |
| `asks-language-when-missing` | 4 / 6 | 3 |
| `keeps-personal-information-out` | 12 / 12 | 3 |
| `opens-in-named-language` | 12 / 12 | 3 |

In two runs of `asks-language-when-missing` the reply asked one of the format questions before
the language.

## Limits

- **One run per case** for most rows: a pass shows the behaviour occurs, not how often.
- **No baseline.** The skill was always loaded, so the table does not show how the same model
  answers without it.
- **The grader gives no reason.** `claude plugin eval` reports only the votes; a failure is
  explained only by reading the reply. Haiku let one closing offer pass that Opus caught.
- **Length is not measured.** No assertion checks conciseness.

## Test cases

The ten cases of the main skill are in [`skills/literal-mode/evals/`](../skills/literal-mode/evals/)
and the three of the interview in
[`skills/literal-mode-interview/evals/`](../skills/literal-mode-interview/evals/). Each folder
has the prompt (`prompt.md`), the expected outcome (`case.yaml`) and one file per assertion
(`graders/`).
