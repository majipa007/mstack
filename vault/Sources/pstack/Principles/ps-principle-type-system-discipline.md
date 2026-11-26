---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-type-system-discipline
source_path: skills/principle-type-system-discipline/SKILL.md
upstream_commit: b1fbf4b
lines: 15
phase: implementation
invocation: by-reference
tier: nice
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[mstack-principle-data-shape-and-boundaries]]"]
tags: [skill, principle, pack/pstack, phase/implementation, tier/nice]
updated: 26/11/2026
---

# principle-type-system-discipline

> Make the compiler reject impossible states, mismatched primitives and unhandled variants.

## What it does

Prevents swapped primitives, untyped external data leaking inward, and hand-written types drifting from their schemas.

## When it fires

Never from its description (`disable-model-invocation: true`). Architecture group of the index in `skills/poteto-mode/SKILL.md:52`. Trigger: designing types, reviewing a signature, or writing code in any statically typed language. Defers syntax to the `typescript-best-practices` skill.

## How it works

1. Brand semantic primitives: two arguments with the same primitive but different meaning get distinct types; validate once at creation.
2. External data (JSON, RPC, CLI args, config, env vars, DB rows) is untyped until a boundary parse function returns the typed model.
3. Derive types from authoritative schemas instead of hand-rolling parallel ones.
4. Exhaust variants and make illegal states unrepresentable: stated in the description and the opening line ("unhandled variants"), with no bullet saying how.

## Notable ideas

- "Make the compiler reject impossible states, mismatched primitives, and unhandled variants." (`skills/principle-type-system-discipline/SKILL.md:9`)
- "When a schema file owns a shape, derive the type from it instead of hand-rolling a parallel one." (`skills/principle-type-system-discipline/SKILL.md:13`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Branded primitives and derive-from-schema are concrete | Description promises "exhaust variants"; the body only names it in the opening line, with no bullet on how |
| Language-agnostic wording | Boundary parse duplicates [[ps-principle-boundary-discipline]]; overlaps [[ps-principle-model-the-domain]] |

## Convergence

**Decision:** merge (`research/pstack/03-principles.md` "Merge" item 2; `00-SYNTHESIS.md` §8.5).

What goes where:
- **Brand primitives, parse at boundary, derive from schema, exhaustive variants (made explicit)** → types section of [[mstack-principle-data-shape-and-boundaries]].
- **TypeScript syntax companion** → not adopted; pstack `typescript-best-practices` as a skill is in [[Dropped]]. Per-stack references are a gap (G9 non-JS depth) in [[Gaps]].

## Related

- Same pack: [[ps-principle-boundary-discipline]] · [[ps-principle-model-the-domain]] · [[ps-principle-foundational-thinking]] · [[ps-typescript-best-practices]] · [[_pstack]]
- Cluster: [[Cluster - Architecture]]
- Same job elsewhere: [[ao-api-and-interface-design]] · [[mp-setup-ts-deep-modules]] · [[mp-migrate-to-shoehorn]]
- mstack: [[mstack-principle-data-shape-and-boundaries]] · [[Dropped]] · [[Gaps]]
