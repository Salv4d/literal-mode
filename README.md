# literal-mode

**English** | [Português (Brasil)](README.pt-BR.md)

A [Claude Code](https://claude.com/claude-code) skill that makes replies literal, direct and
one step at a time.

It was written as an accessibility aid for autistic people who use AI assistants. Anyone who
wants this style can use it.

## The skill never says who the reader is

When a prompt discloses autism, language models change the advice they give. An audit of
345,000 responses from six models found that they disproportionately recommended avoiding
social events, confrontations, new experiences and romantic relationships
([Wohn et al., CHI '26](https://arxiv.org/abs/2601.12690)).

So the skill describes the text, never the reader:

- Its name, description and rules contain no diagnosis or accessibility wording.
- Each rule gives a reason about the text ("a figurative phrase can be read at face value").
- It tells the model to base recommendations and accepted risk on the facts of the problem,
  and to challenge flawed ideas in full.

This README, in English and Portuguese, is where the purpose is stated. It sits outside the
skill folders on purpose: install only the folders inside `skills/`, not the whole
repository.

## What it changes

| Area | Rule |
| --- | --- |
| Opening | The answer is in the first sentence. No greeting, recap or closing offer |
| Wording | Literal language. No metaphors, idioms, irony or subtext. A technical term with a figurative origin ("deadlock") stays, followed by its literal meaning the first time it appears. What software does is described with a literal verb ("assigns", not "lends") |
| Explanations | After the answer: principles, model, architecture, example. Limits and edge cases up front. A "how do I" request gets the actions first |
| Missing information | With a reasonable default, proceeds and states the assumption near the start. Stops and asks only on a structural or costly-to-reverse decision, with at most two questions. Decides trivial things alone |
| Choices | Names one recommended option and the deciding reason, not a list |
| Multi-step tasks | For tasks the user carries out: one step at a time, labelled "Step 2 of 5", waiting for confirmation. A requested plan or document comes whole |
| Code | Complete, working code. Logic explained outside the code block |
| Rigor | Questions premises. States a flaw before working on the idea. Insistence without a new argument does not change the assessment |

## Install

Clone this repository and copy the skill folders into your Claude Code skills directory:

```bash
git clone https://github.com/Salv4d/literal-mode.git
cd literal-mode
mkdir -p ~/.claude/skills
cp -r skills/literal-mode skills/literal-mode-interview ~/.claude/skills/
```

To update, run `git pull` and the `cp` command again.

For one project only, copy them to `.claude/skills/` inside that project.

## Use

| You type | Effect |
| --- | --- |
| `/literal-mode` | Core rules |
| `/literal-mode tts` | Core + replies written as continuous prose for text-to-speech |
| `/literal-mode aside` | Core + one short adjacent concept at the end of study answers |
| `/literal-mode all` | Core + both modules |
| `literal mode off` | Stops it |
| `/literal-mode-interview <language>` | Nine questions, then a personal version of the skill |

## Personalize it

`/literal-mode-interview português` interviews you in the language you name and writes a
separate skill, by default `~/.claude/skills/literal-mode-personal/`. The original skill is not
changed, so an update does not erase your rules. The interview asks about the text of replies
and never about the reader.

For an assistant without skills, open [docs/index.html](docs/index.html) in a browser. It
prepares the interview request, gives tips for answering and shows where to paste the result.
The request is also plain text: [English](docs/prompts/interview.en.txt),
[Português](docs/prompts/interview.pt-BR.txt). Replace `[LANGUAGE]` and `[LIMIT]` before use.


## Evidence

[docs/design.md](docs/design.md) lists every rule with its source, and says which rules are
personal preferences with no research behind them.

## Benchmark

Version 0.1.0 on `claude-fable-5-2`: 28 of 28 checks passed with the skill, 18 of 28 without
it, one run per configuration. Version 0.3.0 on `claude-sonnet-5-5`: 87 of 96 checks passed,
against 83 of 96 for the 0.2.0 text, three runs per case. Version 0.4.0 on `claude-sonnet-5-5`:
54 of 58 checks passed, mostly one run per case; the interview skill passed 28 of 30 in three
runs per case. Details and limits: [docs/benchmark.md](docs/benchmark.md).

## Limits

- Replies with the skill were longer in 5 of 6 cases of the first benchmark. The "concise"
  rule is not yet measured.
- Tested with two models (`claude-fable-5-2` and `claude-sonnet-5-5`) in Claude Code, on
  different versions of the text.
- In a separate test of four everyday questions with the 0.4.0 text, 6 of 12 replies ended by
  asking for a detail ("tell me the phone model"). The count was made by text pattern.
- The metaphor check of the concept case failed in every run until the figurative-term rule;
  the grader reports only its votes, so a failure is explained only by reading the reply.
- The order "principles before examples" is a preference. Some readers learn better from the
  example first.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
