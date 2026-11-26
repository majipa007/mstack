---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-foundational-thinking
source_path: skills/principle-foundational-thinking/SKILL.md
upstream_commit: b1fbf4b
lines: 13
phase: design
invocation: by-reference
tier: nice
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[mstack-principle-data-shape-and-boundaries]]", "[[mstack-principle-separate-before-serializing]]", "[[mstack-principle-sequence-verifiable-units]]"]
tags: [skill, principle, pack/pstack, phase/design, tier/nice]
updated: 26/11/2026
---

# principle-foundational-thinking

> Get the data shape right before writing logic, so downstream code becomes obvious.

## What it does

Prevents logic written over the wrong structures (which then needs workarounds everywhere), shared state that breaks under concurrency, and features built before the scaffolding that every later phase needs.

## When it fires

Never from its description (`disable-model-invocation: true`). Core group of the index in `skills/poteto-mode/SKILL.md:38`; the poteto-mode non-negotiable "Code → name the data shape first" makes it effectively always-on for code. Cited in `playbooks/refactoring.md:9`.

## How it works

1. Define core types early; trace every access pattern; choose structures that match the dominant paths.
2. DRY the structure, not every line.
3. Before sharing state between actors, ask what happens under concurrent modification; if not "nothing", isolate.
4. Scaffold first (CI, tests, shared types), after removing dead code. Keep commits small and single-purpose.

## Notable ideas

- "DRY the structure, not every line." (`skills/principle-foundational-thinking/SKILL.md:9`)
- "If the answer is not "nothing", isolate." (`skills/principle-foundational-thinking/SKILL.md:11`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| "Name the data shape first" is a cheap, high-yield habit | Bundles three concerns: data shape, concurrency, scaffold ordering |
| Explicit sequence/target split with [[ps-principle-experience-first]] | Concurrency part duplicates [[ps-principle-separate-before-serializing-shared-state]] |

## Convergence

**Decision:** split and merge (`research/pstack/03-principles.md` "Merge" item 2; `00-SYNTHESIS.md` §8.5).

What goes where:
- **Data shape first, access patterns, "DRY the structure"** → [[mstack-principle-data-shape-and-boundaries]] (merged with model-the-domain, type-system-discipline, boundary-discipline).
- **Concurrency question** → [[mstack-principle-separate-before-serializing]] (already says it better).
- **Scaffold first, small single-purpose commits** → [[mstack-principle-sequence-verifiable-units]] (ordering of work).

## Related

- Same pack: [[ps-principle-model-the-domain]] · [[ps-principle-type-system-discipline]] · [[ps-principle-boundary-discipline]] · [[ps-principle-separate-before-serializing-shared-state]] · [[ps-principle-experience-first]] · [[ps-playbook-refactoring]] · [[_pstack]]
- Cluster: [[Cluster - Architecture]]
- Same job elsewhere: [[mp-domain-modeling]] · [[mp-codebase-design]] · [[ao-api-and-interface-design]]
- mstack: [[mstack-principle-data-shape-and-boundaries]] · [[mstack-principle-separate-before-serializing]] · [[mstack-principle-sequence-verifiable-units]] · [[mstack-domain-model]]
