---
type: source-skill
author: Addy Osmani
pack: osmani
name: interview-me
source_path: skills/interview-me/SKILL.md
upstream_commit: e997ac5
lines: 235
phase: ideation
invocation: model
tier: nice
cluster: "[[Cluster - Grilling and Intent]]"
converges_into: ["[[mstack-deep-dive]]", "[[mstack-start]]", "[[mstack-always-on]]"]
tags: [skill, pack/osmani, phase/ideation, tier/nice]
updated: 26/11/2026
---

# interview-me

> Calibrated intent interview: one question per turn, each with a guess attached, until the agent can predict the user's next three answers; ends with a restate and an explicit "yes".

## What it does

Finds what the user actually wants, as opposed to what they think they should ask for. It sits before idea, spec and plan in Osmani's Define phase and is the first node of the [[ao-using-agent-skills]] decision tree ("Don't know what you want yet? → interview-me").

## When it fires

Model-invoked from its description: an ask missing who / why / success / binding constraint; the user says "interview me", "grill me", "are we sure?", "stress-test my thinking"; or the agent catches itself "silently filling in ambiguous requirements". Explicitly not for unambiguous asks, pure information requests, mechanical operations, users who asked for speed, or non-interactive contexts (CI, `/loop`).

## How it works

1. **Hypothesise with a number.** Write `HYPOTHESIS:` and `CONFIDENCE: ~N%`; below 70% the reason confidence is low is mandatory.
2. **Ask one question per turn, with a guess.** `Q:` then `GUESS:`; occasionally guess in a direction the user will push back on (sycophancy check).
3. **Listen for "want vs should want".** Buzzword or convention-deferring answers get the "if you didn't have to justify this" probe.
4. **Restate intent in 5-8 lines:** Outcome / User / Why now / Success / Constraint / **Out of scope** (mandatory).
5. **Get an explicit yes.** "Whatever you think", "sounds good" or silence do not count; re-ask with two concrete options.
6. **Terminal turn.** Deliver the intent, offer downstream paths, and stop the turn without calling tools. Stop test: "Can I predict the user's reaction to the next three questions I would ask?"

## Notable ideas

- Guess-attached questions: "The user reacts faster to a wrong guess than they generate an answer from scratch" (`skills/interview-me/SKILL.md:73`)
- The killer probe: "*If you didn't have to justify this to anyone, what would you actually want?*" (`skills/interview-me/SKILL.md:90`)
- Out of scope is mandatory: "Half of misalignment is silent disagreement about what is *not* being built." (`skills/interview-me/SKILL.md:111`)
- Fake-yes list: "'Whatever you think is best.' → The user is delegating ... Re-ask with two concrete options framed as a choice." (`skills/interview-me/SKILL.md:117`)
- Hard gate: "**STOP YOUR TURN IMMEDIATELY.** Do NOT invoke tools or start downstream work in this turn." (`skills/interview-me/SKILL.md:130`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Confidence number plus a reason; falsifiable stop rule | One question per turn (`:53`) is slow for an expert user; no fast path except "user asked for speed" |
| Classifies hollow confirmations (fake-yes list) | Confidence numbers are self-reported and uncalibrated |
| Mandatory Out-of-scope line; sycophancy countermeasure | Output (`docs/intent/*.md`) overlaps [[ao-idea-refine]]'s one-pager and the spec Objective: three artefacts for near-identical content |
| Clean terminal turn that hands control back | "STOP YOUR TURN" is blunt; no link from its intent doc into [[ao-spec-driven-development]] |

## Convergence

**Decision:** graft into Matt's grilling; not a separate skill (`00-SYNTHESIS.md` §4.3 NICE, §5 row 1; `analysis/03` "Graft into grilling, not a separate skill"). Base stays [[mp-grilling]] because frontier batching beats one-question-per-turn.

What goes where:
- **`GUESS:` on every question, fake-yes list, "if you didn't have to justify this" probe, HYPOTHESIS + CONFIDENCE with reason, "predict the next three reactions" stop test** → [[mstack-deep-dive]], applied per frontier round (batched), not per single question.
- **Restate block with mandatory Out-of-scope line** → [[mstack-deep-dive]] exit step; the short form ("restate the goal and the smallest change") is already an [[mstack-always-on]] rule.
- **Explicit-yes rule and fake-yes list** → [[mstack-start]]: when the initiator shows its checkbox pipeline, "sounds good / whatever you think" is not confirmation of an irreversible or org policy-gated step; re-ask with two concrete options.
- **Terminal-turn stop** → [[mstack-start]] and [[mstack-deep-dive]]: deliver the plan or intent, then hand back without starting downstream work.
- **Dropped:** one-question-per-turn pacing, the separate `docs/intent/` artefact (one intent artefact feeds [[mstack-requirements]]).

Pipeline role ([[mstack-start]]): the "clarify intent" step that the initiator pre-checks for underspecified feature or idea tasks and leaves unchecked for a clear bug fix.

## Related

- Same pack: [[ao-idea-refine]] · [[ao-spec-driven-development]] · [[ao-constraint-driven-development]] · [[ao-doubt-driven-development]] · [[ao-using-agent-skills]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Grilling and Intent]]
- Same job elsewhere: [[mp-grilling]] · [[mp-grill-me]] · [[mp-grill-with-docs]] · [[mp-wait-what]] · [[ps-sharpen]] · [[ps-in-your-own-words]] · [[ps-reframe]]
- mstack: [[mstack-deep-dive]] · [[mstack-grill-docs]] · [[mstack-start]] · [[mstack-always-on]]
