---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: domain-modeling
source_path: skills/engineering/domain-modeling/SKILL.md
upstream_commit: 6f7f783
lines: 74
phase: design
invocation: model
tier: must
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[mstack-domain-model]]"]
tags: [skill, pack/mattpocock, phase/design, tier/must]
updated: 26/11/2026
---

# domain-modeling

> The active discipline of building a project's ubiquitous language: challenge terms, stress-test with scenarios, and write `GLOSSARY.md` entries and ADRs the moment decisions crystallise.

## What it does

Keeps one opinionated glossary (preferred term + `_Avoid_` list) and a small set of ADRs, created lazily. Supporting files: `GLOSSARY-FORMAT.md` (61 lines) and `ADR-FORMAT.md` (47 lines). Multi-context repos use a `GLOSSARY-MAP.md` pointing at per-context glossaries.

## When it fires

Model-invoked. Description: "Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR." Also called by `grill-with-docs`, `triage`, `wayfinder` and `improve-codebase-architecture`.

## How it works

1. Challenge any term that conflicts with `GLOSSARY.md`.
2. Sharpen fuzzy or overloaded words into one canonical term.
3. Invent concrete edge-case scenarios to force precise boundaries.
4. Cross-reference claims with the code and surface contradictions.
5. Update `GLOSSARY.md` inline, never batched; definitions 1-2 sentences, no implementation detail.
6. Offer an ADR only when all three hold: hard to reverse, surprising without context, the result of a real trade-off. An ADR can be one paragraph.

## Notable ideas

- "Merely *reading* `GLOSSARY.md` for vocabulary is not this skill" (`skills/engineering/domain-modeling/SKILL.md:8`)
- "Your code cancels entire Orders, but you just said partial cancellation is possible." (`skills/engineering/domain-modeling/SKILL.md:58`)
- "**Be opinionated.** ... pick the best one and list the others under `_Avoid_`." (`skills/engineering/domain-modeling/GLOSSARY-FORMAT.md:27`)
- The three-part ADR gate (`skills/engineering/domain-modeling/SKILL.md:68-74`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Only persistent shared vocabulary in the three packs; other skills reuse it | Root `GLOSSARY.md` may clash with existing doc layouts |
| Three-part ADR gate prevents ADR spam | No pruning or staleness check |
| Lazy files, inline updates: cheap habit | Multi-context inference is thin ("if unclear, ask") |
| Clear "active vs passive" trigger boundary | |

## Convergence

**Decision:** MUST. Base of the L1 skill [[mstack-domain-model]].

**Why:** Osmani `documentation-and-adrs` has ADR triggers but no all-three gate and no glossary; pstack has no persistent vocabulary (`reframe` teaches terms per session only).

**What goes where (into [[mstack-domain-model]]):**

| Part | Placement |
|---|---|
| Glossary discipline + `_Avoid_` lists + lazy files | SKILL.md body |
| Three-part ADR gate + one-paragraph ADR | SKILL.md body (the single ADR rule for mstack; [[mstack-writing-for-agents]] points here) |
| Glossary and ADR formats | Reference files |
| `codebase-design` vocabulary | Reference file in the same skill (see [[mp-codebase-design]]) |
| Graft: Osmani "match existing convention first", supersede-don't-delete ADRs | SKILL.md body |
| Graft: pstack model-the-domain smell (growing if/else chain, booleans that must stay in sync) | Points to [[mstack-principle-data-shape-and-boundaries]] |
| Description | Rewrite to the mstack template; stays quiet on passive glossary reading |

**Pipeline role:** [[mstack-grill-docs]] calls it; [[mstack-start]] includes it implicitly in every feature pipeline that has a grilling step.

## Related

- Same pack: [[mp-grill-with-docs]] · [[mp-codebase-design]] · [[mp-improve-codebase-architecture]] · [[mp-triage]] · [[mp-wayfinder]] · [[mp-to-spec]] · [[mp-wait-what]]
- Cluster: [[Cluster - Architecture]] · [[Cluster - Writing]]
- Same job elsewhere: [[ao-documentation-and-adrs]] · [[ps-principle-model-the-domain]] · [[ps-reframe]]
- Pack overview: [[_Matt Pocock]]
