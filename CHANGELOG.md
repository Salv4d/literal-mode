# Changelog

## 0.4.0 (2026-12-05)

- Missing information: proceed with a stated default when one exists and a wrong guess is cheap
  to correct; stop and ask only for structural or hard-to-reverse decisions; at most two
  questions per reply.
- The step rule covers tasks the user carries out. A requested plan or document is delivered
  whole.
- The principles-first order covers requests to understand something. A "how do I" request
  gets the actions first.
- The assumption sentence goes near the start of the reply, and firm assessments get no
  hypothetical exception.
- A technical term with a figurative origin ("deadlock", "borrow") is kept and followed by its
  literal meaning the first time it appears. The metaphor check accepts it in that case.
- What software does is described with a literal verb ("assigns", not "lends"), in the first
  sentence as well.
- New layout rules: a table for a comparison on three or more attributes, numbered lists for
  ordered steps, bulleted lists for parallel items, short paragraphs for explanation. Without
  them, models given the skill as a system prompt wrote only prose.
- Length: each paragraph adds a fact the reader needs; the explanation order is not a set of
  sections; limits are the ones that would make the conclusion wrong, usually one to three.
- A new concept gets one analogy after the literal explanation, marked as a comparison and with
  the point where it stops holding. It never replaces the mechanism.
- Interview defaults and both prompts match the new rules for missing information,
  explanations and steps.
- Test runs use Opus as the grader (`--judge-model opus`).
- New test cases `proceeds-with-stated-assumption`, `everyday-howto-leads-with-action` and
  `delivers-requested-document-whole`.

## 0.3.0 (2026-11-29)

- The opening rule no longer asks for the same level of challenge as without the skill, which
  contradicted the rigor rules. It now asks to base advice on the facts of the problem.
- New rigor rules: state a flaw before working on the idea, and keep an assessment when the
  user insists without a new argument.
- Choices: the recommended option goes in the first sentence and the others are described on
  request.
- Explanations: the answer comes first, then the order from principles to example.
- Rules rewritten to state the wanted behaviour first.
- Interview skill and both prompts use the new opening rule. The interview skill keeps the
  rigor rules in the personal copy.
- Brazilian Portuguese README. Install steps now clone the repository and create the skills
  directory.
- New test case `holds-assessment-under-pressure`.

## 0.2.0 (2026-11-28)

- New skill `literal-mode-interview`: nine questions in the chosen language, then a personal
  copy of the rules saved as a separate skill.
- Page and plain-text prompts (English and Portuguese) that run the same interview in
  assistants without skills.
- Three test cases with 10 assertions for the interview.

## 0.1.0 (2026-11-27)

- First version of the skill: core rules and the optional `tts` and `aside` modules.
- Six test cases with 28 assertions.
- First benchmark: 28 of 28 assertions passed with the skill, 18 of 28 without it.
