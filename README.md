# literal-mode

**English** | [Português (Brasil)](README.pt-BR.md)

A [Claude Code](https://claude.com/claude-code) skill that makes replies literal and direct:
the answer first, no filler, and one step at a time in tasks you carry out.

Current version: 0.4.0. Changes: [CHANGELOG.md](CHANGELOG.md).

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

## Examples

Sonnet 5.5, same question with and without the skill. The questions were asked in Portuguese;
the quotes are translated.

### A decision instead of "it depends"

"My phone is 4 years old and slow. Should I replace it or keep it?"

Without the skill (303 words, headings, seven tips, a summary and an offer):

> It depends on a few factors. Before spending money, it is worth trying to recover the
> performance. A 4-year-old phone often still has useful life.
> [...]
> If you like, tell me **your phone model** and what you use it for most, and I will help you
> evaluate it. If you decide to replace it, I can also suggest options within your budget.

With the skill (211 words: decision, reasons, assumption, the fact that changes the decision):

> **Keep it**, as long as it still receives security updates. On 4-year-old phones, slowness
> usually has two causes that are cheap to fix: a worn battery and almost-full storage.
> [...]
> **The fact that changes the choice:** if the manufacturer stopped sending security updates,
> replace it.

### Literal wording instead of an analogy

"What is the difference between RAM and storage?"

Without the skill (237 words), the explanation rests on an analogy:

> Think of an office:
> - **Storage** is the **filing cabinet/drawer**, where all the documents are kept.
> - **RAM** is the **desk**, where you put only what you are using now.

With the skill (342 words), the same idea is stated literally, with a concrete case and the
limits:

> RAM holds the data the processor is using now and loses everything when the computer shuts
> down. Storage (SSD or HD) keeps data permanently, even without power, but is much slower.
> [...]
> **Example:** you open a document in a text editor. The file is copied from the SSD to RAM.
> You edit the text, and the changes exist only in RAM. If the power goes out before you save,
> the changes are lost.

The reply with the skill is longer here because it adds the limits (swap, cache, "128 GB of
memory" on a phone meaning storage).

## Measured effect

Sonnet 5.5, the ten test cases in [`skills/literal-mode/evals/`](skills/literal-mode/evals/),
three runs each, every rule check graded by Haiku:

| Setup | Checks passed |
| --- | --- |
| Without the skill | 52% |
| With the skill | 97% |
| Skill text as the system prompt | 96% |

The largest changes: one step at a time (0% to 100%), principles before the example (20% to
100%) and asking before a high-impact design (33% to 100%).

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

## Other assistants and the API

| Where | How |
| --- | --- |
| Claude Code, or another tool that loads skills | Install the skill as above and turn it on with `/literal-mode` |
| API, or an app with a long instructions field (projects, custom assistants) | Paste everything in [SKILL.md](skills/literal-mode/SKILL.md) below the second `---` line as the system prompt or instructions. To turn on a module, add the last line `The user invoked this skill as /literal-mode tts.` (or `aside`, or `all`) |
| An app with a short instructions field | The skill text has about 8,800 characters. Use the interview below to write a shorter version within the field's limit |

With Sonnet 5.5 the system prompt worked as well as the skill (see [Measured effect](#measured-effect)).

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

## Limits

- The "concise" rule is not measured.
- Tested mainly with `claude-sonnet-5-5` in Claude Code.
- Replies sometimes end by asking for a detail ("tell me the make
  and model").
- The order "principles before examples" is a preference. Some readers learn better from the
  example first.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
