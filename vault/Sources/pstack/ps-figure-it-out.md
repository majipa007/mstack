---
type: source-skill
author: Lauren Tan
pack: pstack
name: figure-it-out
source_path: skills/figure-it-out/SKILL.md
upstream_commit: b1fbf4b
lines: 52
phase: spec-planning
invocation: user-only
tier: nice
cluster: "[[Cluster - Routing]]"
converges_into: ["[[mstack-figure-it-out]]", "[[mstack-start]]"]
tags: [skill, pack/pstack, phase/spec-planning, tier/nice]
updated: 26/11/2026
---

# figure-it-out

> When no playbook fits, design an auditable custom one first (phases, rigor level, harness), then run it as a hypothesis loop with a decision log.

## What it does

A meta-playbook generator for large migrations, ambitious multi-part changes, or work a human reviews after stepping away. The first deliverable is the workflow itself, written down for review, not code.

## When it fires

User-only: `/figure-it-out`, "figure it out". Routed by [[ps-poteto-mode]]: "Large, cross-cutting, or unattended work, or a task no playbook fits".

## How it works

1. First todo: read the Principles section of poteto-mode.
2. Frame: definition of done as a falsifiable predicate, quantified scope, rigor level biased high. Present the framing; a multi-hour run earns one checkpoint.
3. Design: atomic, independently landable units; riskiest unknown first; verification harness and baseline before features; `architect` only for one-way doors; fan out only across seams. Write the phase list down.
4. Run the loop per unit: hypothesis, smallest change, measure on the real artifact, keep or revert.
5. Keep the audit trail with `show-me-your-work`, row by row as steps land.
6. Verify the whole against the predicate on the real product; encode recurring corrections as gates.
7. Reply: the playbook designed, rigor level and why, trail path, what is verified, what is open.

## Notable ideas

- "The deliverable before any code is the workflow itself" (`skills/figure-it-out/SKILL.md:9`)
- "Rigor is gates and artifacts, not 'try harder'." (`skills/figure-it-out/SKILL.md:21`)
- "When something passes too easily, suspect the observation method before the system." (`skills/figure-it-out/SKILL.md:40`)
- "A verdict is VERIFIED, NOT VERIFIED, or INCONCLUSIVE. Inconclusive is not a pass." (`skills/figure-it-out/SKILL.md:42`)
- "Write the designed phase list down. That list is what the human reviews." (`skills/figure-it-out/SKILL.md:32`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Designs a flow when none fits: the exact fallback an initiator needs | Depends on `show-me-your-work` for the trail format |
| Rigor as a dial set during framing | Long runs are costly |
| Scientific-method loop with keep/revert | The human reviews the phase list only after it is written; no explicit add/remove step |
| Harness and baseline before features | Overlaps AO `/build auto` and the Autonomous run playbook |

## Convergence

**Decision: NICE. Keep as user-only [[mstack-figure-it-out]]. Its "design the workflow first, write it down for review" idea is a core input to [[mstack-start]].**

Why: `00-SYNTHESIS.md` §4.2 lists it as NICE and §8.4 keeps `/figure-it-out (PS)` under Process. For the user's initiator design, figure-it-out is the one pstack skill that already treats the pipeline as a reviewable artifact.

What goes where:

- "No flow fits → draft a custom flow from principles" → [[mstack-start]] fallback branch. The drafted phases are shown as checkboxes like any built-in flow, and the user adds or removes steps before anything runs.
- Rigor dial (one-way doors and blast radius raise it) → [[mstack-start]] uses it to decide which optional steps are pre-checked (for example arena, interrogate, blast-radius).
- Frame / Design / Loop / Trail / Verify phases, verdict vocabulary, "suspect the observation method" → [[mstack-figure-it-out]] for large or unattended work.
- Keep/revert loop → shared with [[mstack-flow-hillclimb]] and [[mstack-flow-autonomous-run]].
- "Encode any recurring correction as a gate" → [[mstack-principle-encode-lessons-in-structure]].

## Related

- Same pack: [[ps-poteto-mode]] · [[ps-architect]] · [[ps-arena]] · [[ps-show-me-your-work]] · [[ps-playbook-autonomous-run]] · [[ps-playbook-multi-phase-plan]] · [[ps-principle-sequence-verifiable-units]] · [[_pstack]]
- Cluster: [[Cluster - Routing]]
- Same job elsewhere: [[mp-wayfinder]] · [[mp-implement-spec]] · [[ao-planning-and-task-breakdown]] · [[ao-command-build]]
