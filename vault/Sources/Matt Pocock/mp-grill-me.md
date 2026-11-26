---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: grill-me
source_path: skills/productivity/grill-me/SKILL.md
upstream_commit: 6f7f783
lines: 7
phase: ideation
invocation: user-only
tier: must
cluster: "[[Cluster - Grilling and Intent]]"
converges_into: ["[[mstack-grilling]]"]
tags: [skill, pack/mattpocock, phase/ideation, tier/must]
updated: 26/11/2026
---

# grill-me

> A one-line user-typed alias that calls the `grilling` skill.

## What it does

Gives the user a memorable slash command for `grilling` without duplicating its logic or adding context load. It is the clearest example of the pack's **alias pattern**.

## When it fires

- User only (`disable-model-invocation: true`). Typed as `/grill-me`.

## How it works

1. The whole body: "Call the Skill tool with "grilling"." (`skills/productivity/grill-me/SKILL.md:7`)
2. `grilling` runs with its normal frontier rounds.

## Notable ideas

- Alias pattern: logic lives in one model-invoked skill; thin user-only wrappers give the human a handle at zero always-loaded cost.
- Explained by `writing-for-agents`: "If it only ever fires by hand, make it user-invoked and pay no context load." (`skills/productivity/writing-for-agents/SKILL-MECHANICS.md:12`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Zero duplication, zero context load | Depends on the harness having a Skill tool |
| Memorable human handle | Adds one more name the user must remember (cognitive load) |

## Convergence

**Decision: MUST (as a pattern). Folds into [[mstack-grilling]].**

| Part | Goes into |
|---|---|
| The alias pattern (user-only wrapper → model-invoked body) | mstack authoring rule, applied by [[mstack-writing-for-agents]]; [[mstack-grill-docs]] is the same pattern (grilling + domain-model) |
| The handle "grill me" | [[mstack-always-on]] steering-handle list, so the user types the phrase and `mstack-grilling` fires on its description; no separate `/grill-me` skill is needed |

Open choice for the user: keep a literal `/mstack:grill-me` alias, or rely on the phrase handle only. Lean: phrase handle only, since `mstack-grilling` is model-invoked and the [[mstack-start]] can add a grilling step to any pipeline.

## Related

- Same pack: [[mp-grilling]], [[mp-grill-with-docs]]
- Cluster: [[Cluster - Grilling and Intent]]
- Other packs: [[ao-interview-me]], [[ps-sharpen]]
- Pack overview: [[_Matt Pocock]]
