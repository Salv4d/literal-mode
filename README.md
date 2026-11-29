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
- It tells the model that the rules are format preferences and that the substance of the
  advice must stay the same.

This README, in English and Portuguese, is the only place that states the purpose. It sits
outside the skill folder on purpose: install only the folders inside `skills/`, not the whole repository.

## What it changes

| Area | Rule |
| --- | --- |
| Opening | The answer is in the first sentence. No greeting, recap or closing offer |
| Wording | Literal language. No metaphors, idioms, irony or subtext |
| Explanations | Principles first, then the model, then the architecture, then an example. Limits and edge cases up front |
| Ambiguity | Stops and asks on a high-impact decision. Decides trivial things alone |
| Choices | Names one recommended option and the deciding reason, not a list |
| Multi-step tasks | One step at a time, labelled "Step 2 of 5", waiting for confirmation |
| Code | Complete, working code. Logic explained outside the code block |
| Rigor | Questions premises. No polite agreement with a flawed idea |

## Install

Clone this repository, then copy the skill folders into your Claude Code skills directory:

```bash
cp -r skills/literal-mode skills/literal-mode-interview ~/.claude/skills/
```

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

With the skill, 28 of 28 checks passed. Without it, 18 of 28. One run per configuration, so
treat this as a first measurement. Details and limits: [docs/benchmark.md](docs/benchmark.md).

## Limits

- Replies with the skill were longer in 5 of 6 benchmark cases. The "concise" rule is not
  yet measured.
- Tested with one model (`claude-fable-5-2`) in Claude Code.
- The order "principles before examples" is a preference. Some readers learn better from the
  example first.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
