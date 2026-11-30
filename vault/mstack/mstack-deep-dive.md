---
type: mstack-target
name: mstack-deep-dive
aliases: [deep-dive, grilling, mstack-grilling]
formerly: mstack-grilling
layer: L1
status: built
invocation: user-only
sources: ["[[mp-grilling]]", "[[mp-grill-me]]", "[[ao-interview-me]]", "[[ao-idea-refine]]", "[[mp-to-questionnaire]]", "[[ps-sharpen]]"]
cluster: "[[Cluster - Grilling and Intent]]"
tags: [mstack, layer/L1, status/built, phase/ideation]
updated: 27/11/2026
---

> [!note] User-only since 30/11/2026
> Only `start` and `help` are model-invoked, so mstack never takes a request from another skill pack. Run it as `/mstack:deep-dive` or as a `start` step.

# mstack-deep-dive

> Close every open decision before building: ask the whole open frontier in short numbered rounds, each question with a recommended answer, and end with a restate block the user explicitly confirms.

*Formerly `grilling`. Origin: Matt Pocock's grilling, Matt Pocock's grill-me, Addy Osmani's interview-me, Addy Osmani's idea-refine and others.*

> [!success] Built 27/11/2026
> A close port of `skills/productivity/grilling/SKILL.md`, in `skills/deep-dive/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

The interview primitive. Matt owns this phase; Osmani adds the exit artefact and the definition of "confirmed". Used directly, inside [[mstack-grill-docs]], and as a step the [[mstack-start]] ticks for M and L features.

## Fires on / stays quiet on

| Fires on | Stays quiet on |
|---|---|
| "grill me", "stress-test this plan", "poke holes in this" | A clear one-line edit |
| An ask with no success check or no scope edge | A question answerable by reading the code (find the fact yourself) |
| A plan or design pasted for critique, even inline | An already-agreed spec ([[mstack-requirements]] synthesises, it does not re-interview) |

**Draft description:** "Interview the user until every open decision is settled. Use when the user says grill me, asks to stress-test a plan, or gives an ask with no clear success check or scope, even when the plan is pasted inline and the answer looks obvious. The skill asks the open frontier in numbered rounds with a recommended answer each, never starts building alone."

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-grilling]] | Frontier rounds, recommended answer per question, facts vs decisions, empty-frontier stop |
| Alias | [[mp-grill-me]] | User-typed alias over the primitive |
| Graft | [[ao-interview-me]] | HYPOTHESIS + CONFIDENCE opener; restate block with mandatory Out-of-scope line; fake-yes list; "If you didn't have to justify this to anyone" probe; three-question prediction stop test |
| Graft | [[ao-idea-refine]] | Optional "Not Doing" list (merges into Out of scope) |
| Graft | [[mp-to-questionnaire]] | Branch for questions only a stakeholder can answer |
| Graft | [[ps-sharpen]] | Optional "deepen" round; settle runnable choices by prototype |

Key lines:

- "Ask the whole frontier in one round" (`MP/skills/productivity/grilling/SKILL.md:8`); "The session is done when the frontier is empty" (`:30`).
- "Half of misalignment is silent disagreement about what is *not* being built" (`AO/skills/interview-me/SKILL.md`).

## Steps sketch

1. Open with one line: `HYPOTHESIS: <what I think you want> · CONFIDENCE: ~N%`.
2. Find facts yourself (read code, spawn a subagent). "Finding _facts_ is your job, never the user's." Ask only for decisions.
3. Map the decision tree. Ask the current frontier in one numbered round, each with a recommended answer worded so "yes" accepts it. A question that depends on another open one waits for a later round. Keep rounds short (Osmani's skim-reading worry).
4. Buzzword or vague answer → the "if you didn't have to justify this" probe.
5. A choice an experiment can settle → [[mstack-proof-of-concept]], not a question.
6. Optional deepen round ([[ps-sharpen]] four questions): what would a top professional add, the rawest material, the methods, the outside check.
7. Questions only someone else can answer → a short questionnaire for that person.
8. Stop when the frontier is empty, or you can predict the user's next three answers.
9. Exit artefact: restate block (Outcome / User / Why now / Success / Constraint / Out of scope). "Sounds good", "Whatever you think is best", "Sure, let's go" and silence are not confirmation.

## Open questions

1. Batch (Matt) vs one question per turn (Osmani). Lean: batch, short rounds.
2. Does the [[mstack-start]] checkbox UI ever apply here? Matt rejects pickers for grilling (`MP/.out-of-scope/native-question-tool.md:9`). Lean: plain text only.
3. Is a separate `grill-me` alias still needed once the initiator offers grilling as a step?
4. Should the restate block be written to the plan file as the task's acceptance line?

## Related

[[Cluster - Grilling and Intent]] · [[mstack-grill-docs]] · [[mstack-requirements]] · [[mstack-improve-prompt]] · [[mstack-proof-of-concept]] · [[mstack-start]] · [[mp-grill-with-docs]] · [[ps-in-your-own-words]] · [[ps-reframe]]
