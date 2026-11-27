---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: grilling
source_path: skills/productivity/grilling/SKILL.md
upstream_commit: 6f7f783
lines: 30
phase: ideation
invocation: model
tier: must
cluster: "[[Cluster - Grilling and Intent]]"
converges_into: ["[[mstack-deep-dive]]", "[[mstack-start]]"]
tags: [skill, pack/mattpocock, phase/ideation, tier/must]
updated: 26/11/2026
---

# grilling

> The pack's single interview engine: ask every unblocked decision in one numbered round, each with a recommended answer, until nothing is left assumed.

## What it does

Interviews the user about a plan, decision or idea until both sides share one understanding. It models the topic as a **design tree** and works it in **rounds**. Other skills (`grill-me`, `grill-with-docs`, `triage`, `wayfinder`, `improve-codebase-architecture`, `loop-me`) reuse it by name.

## When it fires

- Model-invoked. Description: "Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases."
- Called by name from other skills; typed by the user through the `grill-me` alias.

## How it works

1. Map the topic as a design tree: each decision branches into the decisions that depend on it.
2. Compute the **frontier**: every decision whose prerequisites are settled.
3. Ask the whole frontier in one round. Number each question and give a recommended answer.
4. Word each question so "yes" accepts the recommendation.
5. Send fact-finding to fresh-context sub-agents. Do not block: only questions downstream of a running exploration wait.
6. Recompute the frontier after each round of answers.
7. Stop when the frontier is empty. Act only after the user confirms shared understanding.

## Notable ideas

- Batched frontier: "Ask the whole frontier in one round: number each question and give your recommended answer." (`skills/productivity/grilling/SKILL.md:8`)
- Yes-accepts: "Word each question so "yes" accepts your recommended answer." (`:24`)
- Facts vs decisions: "Finding _facts_ is your job, never the user's." (`:28`)
- Checkable stop: "The session is done when the frontier is empty" (`:30`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| 30 lines; one source of truth other skills call | No persistent output unless a wrapper writes it |
| Dependency order lets many questions go in one round | No cap on round size; a wide frontier can mean 15 questions |
| Non-blocking sub-agent research | Fixed emoji round format |
| Checkable completion criterion | No "Out of scope" restate or fake-yes detection (AO has both) |

## Convergence

**Decision: MUST. Base of [[mstack-deep-dive]] (L1, model-invoked).** Synthesis §5 row 1 names MP `grilling` as the base for the Grilling and Intent cluster.

| Part | Goes into |
|---|---|
| Design tree, frontier rounds, recommended answer per question, yes-accepts wording, facts-vs-decisions split, non-blocking sub-agents, "done when the frontier is empty" | [[mstack-deep-dive]] body, nearly as-is |
| Grafts from other packs: AO restate block with mandatory Out-of-scope line, fake-yes list, stop test; PS `sharpen` deepen round | [[mstack-deep-dive]] (see [[ao-interview-me]], [[ps-sharpen]]) |
| Round format + "yes accepts the recommendation" | [[mstack-start]]: the pipeline proposal is one round. Each proposed step is a pre-ticked checkbox with a one-line reason; the user un-ticks or adds. Steps that depend on an earlier answer (for example "which bug class?") wait for a later round, same frontier rule |
| Confirm-before-acting exit | [[mstack-start]] and [[mstack-always-on]] ("restate the goal before non-trivial work") |

Add for mstack: a soft cap on round size (lean: 5-7 questions; overflow goes to the next round) and an "Out of scope" line in the final restate.

## Related

- Same pack: [[mp-grill-me]], [[mp-grill-with-docs]], [[mp-to-questionnaire]], [[mp-loop-me]], [[mp-wayfinder]], [[mp-triage]], [[mp-improve-codebase-architecture]], [[mp-writing-fragments]]
- Cluster: [[Cluster - Grilling and Intent]]
- Other packs: [[ao-interview-me]], [[ao-idea-refine]], [[ps-sharpen]], [[ps-in-your-own-words]], [[ps-reframe]]
- Pack overview: [[_Matt Pocock]]
