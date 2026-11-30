---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: loop-me
source_path: skills/in-progress/loop-me/SKILL.md
upstream_commit: 6f7f783
lines: 32
phase: spec-planning
invocation: user-only
tier: drop
cluster: "[[Cluster - Spec]]"
converges_into: ["[[Dropped]]", "[[mstack-start]]", "[[mstack-requirements]]"]
tags: [skill, pack/mattpocock, phase/spec-planning, tier/drop]
updated: 26/11/2026
---

# loop-me

> A stateful grilling session whose only output is workflow specs: automations of the recurring "loops" in the user's work.

## What it does

Runs `grilling` aimed at workflows. Finds recurring patterns (loops), proposes ones the user has not noticed, and writes one spec per workflow in `workflows/*.md`, with `NOTES.md` for the user's world and terms. Beta (`in-progress/`).

## When it fires

- User only. `argument-hint: "A workflow to design, or nothing to go find one"`

## How it works

1. If `NOTES.md` is thin, interview the user about their world first.
2. Grill in rounds with recommended answers, using a small vocabulary only where needed.
3. Create, edit and delete specs as answers come in.
4. Done when an implementer agent could build each spec without asking a question.

Vocabulary: **Trigger** (event or schedule), **Checkpoint** (human-in-the-loop point), **Push right** (defer the checkpoint), **Brief** (decision-ready summary, never raw output).

## Notable ideas

- "**Mandate nothing structural**: a workflow needs no AI, no checkpoint, and no schedule unless the grilling shows it does." (`skills/in-progress/loop-me/SKILL.md:18`)
- "**Push right**: defer the checkpoint as far as it will go." (`:22`)
- "A workflow spec is done when an implementer agent could build it without asking a single question." (`:27`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Strong, checkable definition of done for any spec | No spec template |
| Good human-in-the-loop design rules (push right, brief) | Scope is personal automation, not code |
| | Overlaps `software-factory` and `to-spec` |

## Convergence

**Decision: DROP the skill** (synthesis §4.1). Listed in [[Dropped]]. Two ideas are directly relevant to the user's initiator design.

| Part | Goes into |
|---|---|
| Workflow = editable spec of a recurring path; "mandate nothing structural" | [[mstack-start]]: a flow ([[mstack-flow-feature]], [[mstack-flow-bug-fix]]) is a default list of steps, and no step is mandatory unless the task shows it is. The checkbox proposal is how the user removes steps |
| **Checkpoint**, **Push right**, **Brief** | [[mstack-start]]: one checkpoint up front (confirm the pipeline), then proceed on reversible work; later checkpoints only at irreversible or org policy pause points ([[mstack-always-on]]); each checkpoint shows a brief, not raw output |
| "Done when an implementer could build it without asking a single question" | [[mstack-requirements]] completion criterion |
| Trigger / checkpoint vocabulary shared with `software-factory` | [[mstack-flow-autonomous-run]] glossary |

## Related

- Same pack: [[mp-grilling]], [[mp-software-factory]], [[mp-to-spec]], [[mp-wayfinder]]
- Cluster: [[Cluster - Spec]], [[Cluster - Routing]]
- Other packs: [[ao-spec-driven-development]], [[ps-automate-me]], [[ps-principle-never-block-on-the-human]]
- Pack overview: [[_Matt Pocock]]
