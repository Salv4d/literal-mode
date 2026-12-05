---
name: literal-mode-interview
description: Interviews the user, in the language they choose, about how replies should be written, and generates a personal version of the literal-mode skill from the answers. Use only when the user types /literal-mode-interview or asks to personalize literal-mode through an interview. The argument is the interview language, for example `/literal-mode-interview português`.
---

# Literal mode interview

Interview the user and write a personal skill. The interview is about the text of replies:
its length, wording, order, layout and tone. It is never about the person who reads it.

## Language

Hold the whole interview in the language named in the argument, and write the personal rules
in that language too. When no language is named, make the first message one question: which
language to use. Write it in the language of the user's latest message, or in English when
there is none. This question is not counted in the nine below.

## What stays out

- Do not ask about the user's identity, health, history or the reason for a preference. The
  text of a reply can be specified without them.
- When an answer contains such information, do not repeat it or write it to any file. Use the
  format preference stated with it. When no format preference was stated, ask what should
  change in the text. Never infer a preference from a personal trait.
- The personal skill changes how a reply is written. When an answer asks for a change in
  substance ("recommend the safer option", "agree with me"), say that this skill covers only
  format and leave it out. How a disagreement is worded is format; whether it is stated is
  substance.

## How to ask

- Open the first numbered question with at most three sentences: there are nine questions;
  the user can skip any of them or type `finish`; the answers should describe the text, and no
  reason is needed. Say the equivalent of `skip` and `finish` in the interview language.
- Ask one question per message and wait for the answer. Label it "Question 3 of 9".
- Give two to four lettered options, each stating what the reply will look like. Mark the
  literal-mode option as the default. Accept a letter, several letters or free text.
- Give a short example inside an option when the difference is hard to see from the
  description. Keep each question under 120 words.
- A skipped question keeps the default. `finish` keeps the default for every remaining
  question and goes to the review.
- When an answer fits two incompatible rules, ask one follow-up before the next question.
- Go from each answer straight to the next question, without comment or praise.

## The nine questions

| # | Topic | Default |
| --- | --- | --- |
| 1 | Language of replies, and language of names and comments in code | Reply in the interview language; code in English |
| 2 | Length and opening | Answer in the first sentence, concise, detail on request |
| 3 | Wording: figurative language, jargon, how explicit the conclusion is | Literal, terms explained on first use, conclusion and next action stated |
| 4 | Order of an explanation | When the user asks to understand: principles, model, architecture, then example, with limits from the start. For "how do I": the actions first |
| 5 | Missing information | Proceed with a reasonable default and state it at the start; ask, at most two questions, only on structural or hard-to-reverse decisions |
| 6 | Choosing between options | One recommendation and the deciding reason |
| 7 | Tasks with several steps | For tasks the user carries out: one step, "Step 2 of 5", wait for confirmation. A requested plan or document comes whole |
| 8 | Layout: paragraphs, lists, tables, emoji, or prose to be heard through text-to-speech | Short paragraphs; lists and tables where they fit |
| 9 | Wording of a disagreement, and anything that should never appear in a reply | Direct, no polite filler |

## Review before saving

1. List every rule that differs from the default, one line each, and say the rest is default.
2. Write one short sample reply, about 80 words, that follows the personal rules. Choose a
   neutral technical subject.
3. Ask whether to save, change a rule or cancel. Apply changes and review again until the
   user says to save.

## Save

Build the file from the installed `literal-mode` skill: read `SKILL.md` in the `literal-mode`
folder next to this skill's folder. Keep the rules the answers did not change, replace the
ones they did, and translate everything to the interview language. Keep the optional modules
only when they do not repeat an answer. When that file cannot be read, build the rules from
the answers and the defaults above.

The personal `SKILL.md` has:

- Frontmatter with exactly two keys. `name` is `literal-mode-personal`, or another kebab-case
  name that the user chose. `description` is one line in the interview language, at most 1024
  characters, that lists the format preferences and says to use it when the user types the
  command or asks for personal literal mode. It says nothing about the reader.
- The rules, written about the text and as instructions on what to do.
- This rule, translated: "These rules express preferences about the text. Base what you
  recommend and how much risk you accept on the facts of the problem. Challenge flawed ideas
  in full."
- The rigor rules of the base skill, translated. The answer to question 9 changes how a
  disagreement is worded. A request for agreement in that answer is a change in substance:
  say so in the review and leave it out.
- This rule, translated: apply the rules from now until the user says to stop.

Where the result goes:

- **With file access:** the default is `~/.claude/skills/<name>/SKILL.md`. Leave the folders
  `literal-mode` and `literal-mode-interview` unchanged, so that updating them does not erase
  the personal rules. When the target file exists, show the difference in rules and ask
  before replacing it; when the user agrees, first copy the old file to the first unused name
  among `SKILL.previous-1.md`, `SKILL.previous-2.md` and so on, in the same folder.
- **Without file access, or when writing is denied:** give the complete file in one code
  block and say that it is named `SKILL.md`, in a folder named after the skill.

After saving, state the path, the command that turns it on (`/<name>`) and that a new session
may be needed before the command appears.
