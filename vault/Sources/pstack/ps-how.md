---
type: source-skill
author: Lauren Tan
pack: pstack
name: how
source_path: skills/how/SKILL.md
upstream_commit: b1fbf4b
lines: 21
phase: learning-retro
invocation: user-only
tier: nice
cluster: "[[Cluster - Research]]"
converges_into: ["[[mstack-source-check]]"]
tags: [skill, pack/pstack, phase/learning-retro, tier/nice]
updated: 26/11/2026
---

# how

> Explain how a subsystem works, or where new code should live, by sending one read-only subagent to explore.

## What it does

Produces an architectural explanation for a senior engineer new to the area. Bulk reading stays in the subagent so the main context stays clean.

## When it fires

User-only: "how does X work", code walkthroughs before a change, placement questions ("where should this live", "which package owns this"). Used by [[ps-teach]].

## How it works

1. If the scope is ambiguous, state an interpretation and explore; the user can redirect.
2. Spawn one read-only subagent with the user's question and a fixed brief.
3. Present its output with light edits only.

## Notable ideas

- The brief: "You are writing an architectural explanation for a senior engineer." (`skills/how/SKILL.md:17`)
- Proceed on ambiguity: "If the scope is ambiguous, state your interpretation and explore. The user can redirect." (`skills/how/SKILL.md:11`)
- Close call with why: "Use why for motivation." (`skills/how/SKILL.md:3`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Protects main context by pushing reading into a subagent | No output structure (the Investigation playbook has a better one) |
| Clear split from `why` | Placement questions are promised but the brief does not address them |
| 21 lines | User-only, so it never fires on its own before a change |

## Convergence

**Decision: NICE. No dedicated mstack target; closest is a "mechanics" mode of [[mstack-source-check]]. The model-invocable "understand before you change" need is gap G8 in [[Gaps]].**

Why: `00-SYNTHESIS.md` §5 row 12 makes `source-check` the research home and says "Keep PS `how`/`why` as small extras". §6 G8 records that no pack has a model-invocable "understand before you change" skill.

What goes where:

- Read-only subagent brief → [[mstack-source-check]] `how` mode, with the Investigation playbook's output shape (Overview / Key Concepts / How It Works / Where Things Live / Gotchas) added.
- Placement question ("where should this live") → [[mstack-domain-model]] design reference.
- Initiator: an "investigate" task type maps to a short read-only flow (understand → answer, no PR) that uses this mode.
- Open question for the user in [[Gaps]] (G8): should "understand" be its own L1 skill?

## Related

- Same pack: [[ps-why]] · [[ps-teach]] · [[ps-playbook-investigation]] · [[ps-principle-guard-the-context-window]] · [[_pstack]]
- Cluster: [[Cluster - Research]]
- Same job elsewhere: [[mp-research]] · [[mp-improve-codebase-architecture]] · [[ao-source-driven-development]] · [[ao-context-engineering]]
