---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-redesign-from-first-principles
source_path: skills/principle-redesign-from-first-principles/SKILL.md
upstream_commit: b1fbf4b
lines: 16
phase: design
invocation: by-reference
tier: nice
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[mstack-domain-model]]"]
tags: [skill, principle, pack/pstack, phase/design, tier/nice]
updated: 26/11/2026
---

# principle-redesign-from-first-principles

> Integrate a new requirement by redesigning as if it had been a foundational assumption from the start, then deliver incrementally.

## What it does

Prevents accretion: each requirement bolted on as a special case until the design decays into patches and docs, types and examples drift.

## When it fires

Never from its description (`disable-model-invocation: true`). Core group of the index in `skills/poteto-mode/SKILL.md:39`. Trigger: integrating a new requirement into an existing design. Cited in `playbooks/refactoring.md:9` and `skills/no-comments/SKILL.md:22`.

## How it works

1. Read every affected file and understand the current design.
2. Ask: "if we were writing this from scratch with this new requirement, what would we build?"
3. Propagate the change through every reference: types, docs, examples, rationale.
4. Think about the whole redesign, then deliver it incrementally.

## Notable ideas

- "Redesign as if the requirement had been a foundational assumption from the start." (`skills/principle-redesign-from-first-principles/SKILL.md:9`)
- "Think about the whole redesign, then deliver it incrementally" (`skills/principle-redesign-from-first-principles/SKILL.md:14`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Pairs think-big with deliver-small; framed as preserving option value | No stopping rule for when a redesign costs too much |
| Propagation list (types, docs, examples) catches drift | Unresolved tension with [[ps-principle-laziness-protocol]] (smallest diff) |

## Convergence

**Decision:** graft as guidance, no principle file (not in the synthesis MUST list or §8.5 file list).

What goes where:
- **The from-scratch question + "propagate through every reference" + "deliver incrementally"** → one section in [[mstack-domain-model]]'s design reference (Matt `codebase-design` vocabulary), used when a new requirement hits an existing module.
- **Tension with subtract-first** → logged in [[Gaps]]: mstack needs one sentence reconciling "redesign" with "smallest diff" (lean: redesign the model, ship the smallest verifiable slices per [[mstack-principle-sequence-verifiable-units]]).

## Related

- Same pack: [[ps-principle-foundational-thinking]] · [[ps-principle-laziness-protocol]] · [[ps-principle-subtract-before-you-add]] · [[ps-architect]] · [[ps-playbook-refactoring]] · [[ps-no-comments]] · [[_pstack]]
- Cluster: [[Cluster - Architecture]]
- Same job elsewhere: [[mp-improve-codebase-architecture]] · [[mp-codebase-design]]
- mstack: [[mstack-domain-model]] · [[mstack-principle-sequence-verifiable-units]] · [[Gaps]]
