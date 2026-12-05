# Contributing

## Rules for a change

1. **Nothing under `skills/` describes the reader.** No diagnosis, neurotype, disability or
   accessibility wording, in rules, reasons, test prompts or assertions. Write the reason for
   a rule about the text. The README explains why.
2. **A new rule needs a basis.** Add a row to [docs/design.md](docs/design.md) with a source
   link you opened and checked, or mark the rule "Preference".
3. **A new rule needs a test.** Add or extend a case under `skills/<skill>/evals/`.
4. **Keep everything a skill needs in its own `SKILL.md`.** Separate module files were not readable in headless
   runs.
5. **A change to `README.md` also changes `README.pt-BR.md`, in the same commit.** The two files
   carry the same content in two languages. The same applies to the two files in
   `docs/prompts/`.
6. **State the wanted behaviour first.** Add an exclusion when the limit has to be explicit,
   and give the reason.

## Check before opening a pull request

```bash
python3 scripts/check_skill.py
python3 scripts/build_page.py --check
```

The second command fails when `docs/index.html` differs from `docs/page-template.html` and
`docs/prompts/`. Run `python3 scripts/build_page.py` to regenerate it.

The first one checks the `SKILL.md` frontmatter, the reader-describing wording from rule 1, and that
every test case has a prompt, an expected outcome and at least one assertion. Both commands
run in CI.

After a change to a rule, run the test cases of that skill. This calls a model and uses your
account:

```bash
claude plugin eval skills/literal-mode --ablation none --runs 3 --judge-model opus --no-publish
```

## Test cases

Each case is a folder:

```
skills/<skill>/evals/<case-name>/
├── prompt.md     # run settings, the skill invocation, the user message
├── case.yaml     # name and expected outcome
└── graders/      # one file per assertion
```

This is the layout that `claude plugin eval` reads. The numbers in
[docs/benchmark.md](docs/benchmark.md) came from running each case with and without the
skill and grading every assertion with a separate model.
