---
type: source-skill
author: Lauren Tan
pack: pstack
name: in-your-own-words
source_path: skills/in-your-own-words/SKILL.md
upstream_commit: b1fbf4b
lines: 7
phase: spec-planning
invocation: user-only
tier: drop
cluster: "[[Cluster - Grilling and Intent]]"
converges_into: ["[[mstack-always-on]]", "[[mstack-start]]"]
tags: [skill, pack/pstack, phase/spec-planning, tier/drop]
updated: 26/11/2026
---

# in-your-own-words

> One line: restate the user's goals and the problem they are trying to solve.

## What it does

Makes the agent say back what it thinks the user wants, so a misreading surfaces before any code exists.

## When it fires

User-only: `/in-your-own-words`. Called by [[ps-interrogate]] to frame intent. [[ps-poteto-mode]]'s first non-negotiable does the same thing automatically.

## How it works

1. Restate in your own words the user's goals and the problem they are trying to solve.

## Notable ideas

- The whole skill: "Restate in your own words what you think the user's goals are and what problem they're trying to solve." (`skills/in-your-own-words/SKILL.md:7`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Cheap misreading check | Too thin to be a skill |
| Reusable by other skills (interrogate) | Duplicates poteto-mode's first non-negotiable |

## Convergence

**Decision: DROP as a skill. The rule moves to [[mstack-always-on]] and becomes step one of [[mstack-start]].**

Why: `00-SYNTHESIS.md` §4.2 drops it ("fold into L0"). §3 lists "Restate the goal before work" as common ground across all three packs, homed as an L0 line plus the grilling exit step.

What goes where:

- "Restate the goal and the smallest change that meets it" → first line of [[mstack-always-on]].
- Initiator step 1: restate the task, its type and a pass/fail done check, then show the proposed pipeline as checkboxes → [[mstack-start]].
- Grilling confirmation step → [[mstack-deep-dive]].
- Intent framing inside adversarial review → [[mstack-stress-test]].

## Related

- Same pack: [[ps-poteto-mode]] · [[ps-interrogate]] · [[ps-sharpen]] · [[ps-bro]] · [[_pstack]]
- Cluster: [[Cluster - Grilling and Intent]]
- Same job elsewhere: [[mp-grilling]] · [[mp-wait-what]] · [[ao-interview-me]]
