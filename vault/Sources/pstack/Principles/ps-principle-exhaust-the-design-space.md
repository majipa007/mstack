---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-exhaust-the-design-space
source_path: skills/principle-exhaust-the-design-space/SKILL.md
upstream_commit: b1fbf4b
lines: 9
phase: design
invocation: by-reference
tier: nice
cluster: "[[Cluster - Prototype]]"
converges_into: ["[[mstack-compare-options]]", "[[mstack-proof-of-concept]]", "[[mstack-always-on]]"]
tags: [skill, principle, pack/pstack, phase/design, tier/nice]
updated: 26/11/2026
---

# principle-exhaust-the-design-space

> For a novel interaction or architecture with no precedent, build 2-3 competing prototypes and compare them side by side before committing.

## What it does

Prevents committing to the first idea when there is nothing in the codebase to copy. Settles the design question by building alternatives rather than asking the human.

## When it fires

Never from its description (`disable-model-invocation: true`). Core group of the index in `skills/poteto-mode/SKILL.md:45`. Trigger: "a novel UI interaction or architectural decision with no precedent in the codebase". Reinforced by the poteto-mode non-negotiable that a fork you can settle by running something gets prototyped instead of asked.

## How it works

1. **Core rule (description only):** build 2-3 competing prototypes and compare side by side.
2. The body only widens scope: also for product decisions where the experience depends on feel, not logic.
3. The mechanics live elsewhere: `arena` (bake-off, base + graft) and `playbooks/prototype.md`.

## Notable ideas

- "It also applies to product design decisions where user experience depends on feel, not logic." (`skills/principle-exhaust-the-design-space/SKILL.md:9`) This is the entire body.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Build-to-decide instead of ask-to-decide | Thinnest leaf in the pack: without the description it says nothing |
| Cheap trigger ("no precedent") | No stopping rule or comparison criteria in the leaf |

## Convergence

**Decision:** merge into the skills that carry the mechanics. No standalone principle file in mstack.

What goes where:
- **"2-3 competing builds, compare, base + graft"** → [[mstack-compare-options]] (user-only bake-off from pstack `arena`).
- **"Structurally different variants"; "no decision means no prototype"** → [[mstack-proof-of-concept]] (Matt `prototype` base, `00-SYNTHESIS.md` §5 row 5).
- **"A fork you can settle by running something → prototype it instead of asking"** → [[mstack-always-on]] L0 line.

Pipeline role ([[mstack-start]]): for a feature with a novel UI or architecture fork, the initiator proposes an optional `prototype` or `arena` step before spec; unchecked by default for routine work.

## Related

- Same pack: [[ps-arena]] · [[ps-playbook-prototype]] · [[ps-principle-experience-first]] · [[ps-architect]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Prototype]]
- Same job elsewhere: [[mp-prototype]] · [[mp-codebase-design]] · [[ao-idea-refine]]
- mstack: [[mstack-compare-options]] · [[mstack-proof-of-concept]] · [[mstack-always-on]]
