# Contributing

## Rules for a change

1. **Nothing under `skills/` describes the reader.** No diagnosis, neurotype, disability or
   accessibility wording, in rules, reasons, test prompts or assertions. Write the reason for
   a rule about the text. The README explains why.
2. **A new rule needs a basis.** Add a row to [docs/design.md](docs/design.md) with a source
   link you opened and checked, or mark the rule "Preference".
3. **A new rule needs a test.** Add or extend a case under `skills/literal-mode/evals/`.
4. **Keep everything in `SKILL.md`.** Separate module files were not readable in headless
   runs.

## Check before opening a pull request

```bash
python3 scripts/check_skill.py
```

It checks the `SKILL.md` frontmatter, the reader-describing wording from rule 1, and that
every test case has a prompt, an expected outcome and at least one assertion. The same check
runs in CI.

## Test cases

Each case is a folder:

```
skills/literal-mode/evals/<case-name>/
├── prompt.md     # run settings, the /literal-mode invocation, the user message
├── case.yaml     # name and expected outcome
└── graders/      # one file per assertion
```

This is the layout that `claude plugin eval` reads. The numbers in
[docs/benchmark.md](docs/benchmark.md) came from running each case with and without the
skill and grading every assertion with a separate model.
