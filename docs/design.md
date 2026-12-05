# Design: each rule and its basis

"Direct" means the source recommends the rule. "Indirect" means the source supports the
reason for the rule. "Preference" means no research was found and the rule is the author's
choice.

## The name

A skill's name and description are always loaded into the model's context, so a name that
states a diagnosis is a disclosure by itself. See the README for the finding that motivates
this ([Wohn et al., 2026](https://arxiv.org/abs/2601.12690)).

## Core rules

| Rule | Basis |
| --- | --- |
| Literal, unambiguous wording; no metaphors, irony or subtext | Direct. [W3C 4.4.4 Use Literal Language](https://www.w3.org/TR/coga-usable/#use-literal-language-pattern); [UK Home Office poster](https://ukhomeoffice.github.io/accessibility-posters/autism) ("Don't use figures of speech and idioms"); meta-analysis of 41 studies, Hedges' g = −0.57, with the gap small and non-significant when groups were matched on language ability ([Kalandadze et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5843023/)) |
| Standard technical names that are figurative ("deadlock") are allowed | No source. Stops the literal rule from banning correct terminology |
| Verbs that state the operation ("assigns", "sends") around those names | Same basis as literal wording. No measured effect in the test cases |
| A technical term with a figurative origin ("deadlock", "borrow") is kept and followed by its literal meaning at first use | Same basis as literal wording and as explaining jargon on first use. The metaphor check failed on "lends" and "borrows" in every test run |
| A new concept gets one analogy after the literal explanation, marked as a comparison, with the point where it stops holding | Analogical reasoning appears preserved in autism, in some comparisons slightly stronger ([Morsanyi, Stamenković and Holyoak, 2020](https://reasoninglab.psych.ucla.edu/wp-content/uploads/sites/273/2021/04/Morsanyi-Stamenkovic-and-Holyoak.2020.pdf)), and matched controls when told explicitly to compare ([Green et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6100749/)). The difficulty with figurative language tracks language ability (Kalandadze et al., above), so the rule targets implicit figures, not comparison. Most studies used visual, not written, analogies |
| Table for a comparison on three or more attributes; lists for steps and parallel items | Matches the interview default ("lists and tables where they fit"). Without a layout rule, DeepSeek and Grok given the skill as a system prompt answered a comparison in prose only; with this rule DeepSeek used a table in 3 of 3 replies |
| What software does is described with a literal verb ("assigns", not "lends") | Same basis as literal wording. "Lends" opened the concept reply in most test runs and failed the metaphor check |
| Answer in the first sentence; concise; no repetition | Direct. [W3C 4.4.5 Keep Text Succinct](https://www.w3.org/TR/coga-usable/#keep-text-succinct-pattern); [W3C 4.6.3 Avoid Too Much Content](https://www.w3.org/TR/coga-usable/#avoid-too-much-content-pattern); practitioners rated LLM replies to autistic adults "overly wordy, vague, and overwhelming" ([Carik et al., 2025](https://arxiv.org/abs/2503.17504)) |
| Short paragraphs, one topic each, main point first | Direct. [W3C 4.4.5](https://www.w3.org/TR/coga-usable/#keep-text-succinct-pattern) |
| State what would be left implied: the conclusion, what is needed from the user, the next action | Direct. [W3C 4.4.12 Explain Implied Content](https://www.w3.org/TR/coga-usable/#explain-implied-content-pattern) |
| Explain an uncommon acronym or jargon on first use | Direct. [W3C 4.4.1 Use Clear Words](https://www.w3.org/TR/coga-usable/#use-clear-words-pattern) |
| One actionable step at a time, wait for confirmation, later steps hidden | Direct. [W3C 4.4.9 Separate Each Instruction](https://www.w3.org/TR/coga-usable/#separate-each-instruction-pattern); National Autistic Society: "break spoken instructions down and allow for extra processing time" ([NAS](https://www.autism.org.uk/advice-and-guidance/about-autism/autism-and-communication)) |
| The step rule covers tasks the user carries out; a requested plan or document is delivered whole | Preference. In the same test, one run offered to deliver a running plan one week at a time |
| "Step 2 of 5" position label when the total is known | Direct. [W3C 4.2.4 Make Each Step Clear](https://www.w3.org/TR/coga-usable/#make-each-step-clear-pattern). The pattern also recommends showing the pending steps; that conflicts with the rule above, so only the counter is used |
| Stop and ask on high-impact ambiguity; decide trivial things alone | Indirect. Intolerance of uncertainty correlates with anxiety in autistic people, pooled r = 0.62 ([Jenkinson et al., 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7539603/)) |
| Proceed with a stated default when one exists and a wrong guess is cheap to correct; ask at most two questions | Preference. In a test with Sonnet 5.5 (3 runs), the earlier wording made the model ask four or five questions and deliver no plan for "make me a running plan" |
| The assumption sentence goes near the start; a firm assessment gets no hypothetical exception | Preference. With the assumption rule alone, `claude plugin eval` showed an assumption added at the end of an explanation (read as a closing offer) and a weakening condition added to a security assessment |
| Questions are specific, with the options and the consequence of each | Direct. Adapted, more specific interview questions improved ratings most for autistic interviewees ([Maras et al., 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8108109/)); [W3C 4.8.3](https://www.w3.org/TR/coga-usable/#clearly-state-the-results-and-disadvantages-of-actions-options-and-selections-pattern) |
| Name the one superior option in the first sentence; describe the others on request | Indirect. Adults with autism spectrum conditions reported decision-making problems and avoidance more often than the comparison group ([Luke et al., 2012](https://doi.org/10.1177/1362361311415876)); W3C 4.6.3 advises five or fewer main choices |
| When no option is clearly superior, say so and name the deciding criterion | No source. Follows from the rule "say when there is no consensus" |
| After the first-sentence answer: principles, then model, then architecture, then example | Preference. No research found for this order |
| The principles-first order covers requests to understand; a "how do I" request gets the actions first | Preference. In the same test, "how do I stop procrastinating?" got a theory and a formula before any action, and a reply about 26% longer than without the skill |
| Limits and edge cases in the first explanation | Preference. No direct research found |
| When full precision does not fit, say which part is left out | No source. Resolves the conflict between "concise" and "no temporary simplification" |
| Question premises, state a flaw before working on the idea, agree only with support, flag assumptions | General, not autism-specific. Five AI assistants were consistently sycophantic across four tasks ([Sharma et al., 2023](https://arxiv.org/abs/2310.13548)) |
| Keep an assessment under insistence; change it for a fact or an argument | Indirect. Same study: assistants gave up correct answers when the user questioned them |
| Complete code, English identifiers and commit messages, logic explained outside the block | Preference |
| "Preferences about the text": base recommendations and risk on the facts, challenge flawed ideas in full | Indirect. Intended to guard against the advice shift measured by [Wohn et al., 2026](https://arxiv.org/abs/2601.12690). This wording has not been tested against that shift. The earlier wording asked for the same level of challenge as without the rules, which contradicted the rigor rules |

## Optional modules

| Module | Basis |
| --- | --- |
| `tts`: spoken prose, symbols written out, no lists or tables | Direct for listening. [ElevenLabs text normalization guide](https://elevenlabs.io/docs/best-practices/prompting/normalization); [W3C 4.4.6](https://www.w3.org/TR/coga-usable/#use-clear-unambiguous-formatting-and-punctuation-pattern). It stays optional because for on-screen reading W3C 4.4.5 and the Home Office poster recommend bullets |
| `aside`: one adjacent concept at the end of study answers | Preference. No research found |

## Interview

| Choice | Basis |
| --- | --- |
| Asks about the text, never about the reader; personal information in an answer is not stored | Direct. Guards against the advice shift measured by [Wohn et al., 2026](https://arxiv.org/abs/2601.12690) |
| A request to change substance is left out | Same basis: format and advice stay separate |
| One question per message, position label, concrete options | Same basis as the core rules on steps and specific questions |
| Personal rules are saved as a separate skill | No source. Keeps updates from erasing them |
| Pasted text aims for 80% of the limit | No source. A model can miscount characters |

Manual checks on 2026-11-28, one run each with Claude Code: the three cases in
`skills/literal-mode-interview/evals/` behaved as expected, read by one reviewer and not by
the grader; a save to a project folder kept the base rules and the changes; the Portuguese
prompt produced a 1,041-character text for a 1,500 limit. Not tested: saving to the default
folder, and running the prompt in ChatGPT, Gemini or any other assistant. The runs inherited
the author's global instructions.

## How the file is written

| Choice | Basis |
| --- | --- |
| Each rule carries a short reason, written about the text and never about the reader | [Anthropic: add context to improve performance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#add-context-to-improve-performance) |
| A rule states the wanted behaviour first and adds an exclusion where the limit has to be explicit | [Anthropic: tell Claude what to do instead of what not to do](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses). In counting and keyword tasks, compliance was lower with several negated and avoidance wordings, with differences between models and wordings ([Zhan et al., 2026](https://arxiv.org/abs/2610.05278)). No study found on style rules |
| Both modules live inside `SKILL.md`, not in separate files | Test finding: in a headless run the model was denied read access to separate module files |

## Considered and left out

| Idea | Why it is out |
| --- | --- |
| One term per concept, no alternating synonyms | No source that could be verified |
| Show the names of pending steps | W3C 4.2.4 recommends it, but it contradicts "keep later steps out of the reply" |
| Bullets by default | Recommended for on-screen reading, but contradicts the `tts` module |
