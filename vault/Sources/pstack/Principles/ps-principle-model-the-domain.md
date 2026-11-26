---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-model-the-domain
source_path: skills/principle-model-the-domain/SKILL.md
upstream_commit: b1fbf4b
lines: 15
phase: design
invocation: by-reference
tier: must
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[mstack-principle-data-shape-and-boundaries]]", "[[mstack-domain-model]]"]
tags: [skill, principle, pack/pstack, phase/design, tier/must]
updated: 26/11/2026
---

# principle-model-the-domain

> Encode the domain in a data structure instead of scattering it across conditionals.

## What it does

Prevents if/else chains that grow one branch per feature, booleans that must stay in sync, and shape assumptions repeated across files. The right structure makes invalid states unrepresentable and deletes branches.

## When it fires

Never from its description (`disable-model-invocation: true`). Architecture group of the index in `skills/poteto-mode/SKILL.md:50`. Trigger: writing stateful logic, or code that branches a lot or repeats a shape assumption across files. Cited in `playbooks/refactoring.md:8` and `playbooks/feature.md:12`. The `statechart` skill (TLA+ model drawn as a Mermaid chart) is a related tool for state-machine-shaped domains; it does not cite this principle.

## How it works

1. Substitute: state machine for scattered booleans; typed model for loose parameters; map, registry or discriminated union for spread-out branching; reducer for ad hoc mutation; index, queue or normalised collection for the access pattern.
2. Do not force it: keep boring code when the shape is clear, local and unlikely to grow.
3. Distrust an abstraction that adds indirection without removing branches or invalid states.
4. Smell: one more if/else branch per feature, or a second boolean that must track the first.

## Notable ideas

- "The sign that you skipped this: a feature that grows an if/else chain by one more branch, or a second boolean that must stay in sync with the first." (`skills/principle-model-the-domain/SKILL.md:15`)
- "distrust an abstraction that adds indirection without removing branches or invalid states" (`skills/principle-model-the-domain/SKILL.md:13`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Concrete smell detector plus an explicit anti-overuse clause | Overlaps [[ps-principle-type-system-discipline]] ("unrepresentable") |
| Substitution catalogue is directly actionable | |

## Convergence

**Decision:** adopt (MUST, `00-SYNTHESIS.md` §4.2) as the centre of the merged data principle.

What goes where:
- **Substitution catalogue, smell, anti-overuse clause** → lead section of [[mstack-principle-data-shape-and-boundaries]] (merged with foundational-thinking, type-system-discipline, boundary-discipline).
- **Link to language** → [[mstack-domain-model]] points here: Matt `domain-modeling` covers names (glossary, ADRs); this principle covers data structures. They complement, not compete.

## Related

- Same pack: [[ps-principle-foundational-thinking]] · [[ps-principle-type-system-discipline]] · [[ps-principle-boundary-discipline]] · [[ps-statechart]] · [[ps-playbook-refactoring]] · [[ps-playbook-feature]] · [[_pstack]]
- Cluster: [[Cluster - Architecture]]
- Same job elsewhere: [[mp-domain-modeling]] · [[mp-codebase-design]] · [[ao-api-and-interface-design]]
- mstack: [[mstack-principle-data-shape-and-boundaries]] · [[mstack-domain-model]]
