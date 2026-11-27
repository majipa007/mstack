---
type: source-skill
author: Lauren Tan
pack: pstack
name: sharpen
source_path: skills/sharpen/SKILL.md
upstream_commit: b1fbf4b
lines: 16
phase: spec-planning
invocation: user-only
tier: nice
cluster: "[[Cluster - Grilling and Intent]]"
converges_into: ["[[mstack-improve-prompt]]", "[[mstack-deep-dive]]"]
tags: [skill, pack/pstack, phase/spec-planning, tier/nice]
updated: 26/11/2026
---

# sharpen

> Rewrite a prompt "deeper, not bigger" before sending it. Returns only the rewritten prompt.

## What it does

Asks four questions about how a top professional would approach the task, then rewrites the user's prompt to ask for that. It does not do the task.

## When it fires

User-only: `/sharpen`.

## How it works

1. Say what a top professional would do here that the user is not asking for.
2. Name the rawest material they would start from, instead of what has already been digested.
3. Name their specific methods and tools.
4. Say what, other than the agent or the user, would show the result is right.
5. Rewrite the prompt to ask for exactly that.
6. The rewrite tells the agent to prototype any choice an experiment can settle, and leaves only product or preference calls to the human.

## Notable ideas

- "I want a deeper version of this task, not a bigger one." (`skills/sharpen/SKILL.md:7`)
- "Name the rawest material they would start from instead of what has already been digested for me." (`skills/sharpen/SKILL.md:10`)
- Outside check: "Say what, other than you or me, would show the result is right." (`skills/sharpen/SKILL.md:12`)
- Prototype over ask, baked into every sharpened prompt (`skills/sharpen/SKILL.md:16`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| "Rawest material" and "outside check" questions are rare and useful | No guard against the rewrite ballooning |
| Bakes prototype-instead-of-ask into the prompt | No example output |
| 16 lines, first-person voice | Returns a prompt only; easy to forget to send it |

## Convergence

**Decision: NICE. Keep as user-only [[mstack-improve-prompt]] (optional). Graft its deepen round into [[mstack-deep-dive]].**

Why: `00-SYNTHESIS.md` §8.4 lists `/sharpen (PS, optional)` under Begin, and §5 row 1 grafts "PS `sharpen` deepen round" into grilling.

What goes where:

- Four questions + rewrite + prototype-instead-of-ask clause → [[mstack-improve-prompt]]. Add a length cap ("no longer than 1.5x the original") to fix the ballooning weakness.
- The "outside check" question → [[mstack-deep-dive]] as a closing question ("what, outside us, proves this is right?"), and into the initiator's intake, which asks for a pass/fail done check.
- [[ps-reframe]] becomes a second mode of [[mstack-improve-prompt]].

## Related

- Same pack: [[ps-reframe]] · [[ps-in-your-own-words]] · [[ps-poteto-help]] · [[ps-playbook-prototype]] · [[_pstack]]
- Cluster: [[Cluster - Grilling and Intent]]
- Same job elsewhere: [[mp-grilling]] · [[mp-grill-me]] · [[ao-interview-me]] · [[ao-idea-refine]]
