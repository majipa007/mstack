---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-experience-first
source_path: skills/principle-experience-first/SKILL.md
upstream_commit: b1fbf4b
lines: 19
phase: spec-planning
invocation: by-reference
tier: nice
cluster: "[[Cluster - Spec]]"
converges_into: ["[[mstack-requirements]]", "[[mstack-proof-of-concept]]", "[[Dropped]]"]
tags: [skill, principle, pack/pstack, phase/spec-planning, tier/nice]
updated: 26/11/2026
---

# principle-experience-first

> When implementation convenience conflicts with user delight, choose delight; ship fewer, polished features.

## What it does

Pushes back on shipping many rough features and unjustified options. Widens "user" to anyone who consumes the work: end users, colleagues importing a library, and the next maintainer.

## When it fires

Never from its description (`disable-model-invocation: true`). Core group of the index in `skills/poteto-mode/SKILL.md:44`. Trigger: "product, UX, or feature-scope tradeoffs".

## How it works

1. Justify every feature, control and option.
2. Ship less, ship better.
3. Prototype in throwaway HTML before committing.
4. Get the details right: transitions, spacing, feedback, error states.
5. Tighten the core loop: every feature serves the central workflow or gets out of the way.
6. Sequence vs target: [[ps-principle-foundational-thinking]] governs the order of work; this principle governs the goal.

## Notable ideas

- "The user is whoever consumes the work. For a UI that is the end user." (`skills/principle-experience-first/SKILL.md:17`)
- "Foundational thinking governs the *sequence* of work. This principle governs the *target*." (`skills/principle-experience-first/SKILL.md:19`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Broad definition of "user" includes API consumers and maintainers | Advice only: no test, gate or countable trigger |
| Explicit sequence/target split with foundational-thinking | Overlaps product judgment the human owns anyway |

## Convergence

**Decision:** partial graft. No mstack principle file; not in the synthesis MUST or NICE lists. The standalone leaf goes to [[Dropped]] (advice-level, no checkable rule); two pieces survive.

What goes where:
- **"Every feature, control and option must be justified"; "ship less"** → [[mstack-requirements]] scope section (pairs with Matt's Out of Scope and Osmani's "if you didn't have to justify this" probe).
- **"Prototype before committing" for feel-dependent UX** → already covered by [[mstack-proof-of-concept]].
- **Widened "user" definition** → optional one-liner in [[mstack-principle-minimize-reader-load]] (the next maintainer is a user). Author's choice; not required.

## Related

- Same pack: [[ps-principle-exhaust-the-design-space]] · [[ps-principle-foundational-thinking]] · [[ps-arena]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Spec]]
- Same job elsewhere: [[ao-idea-refine]] · [[ao-frontend-ui-engineering]] · [[mp-prototype]] · [[mp-to-spec]]
- mstack: [[mstack-requirements]] · [[mstack-proof-of-concept]] · [[Dropped]]
