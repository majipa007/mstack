---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-laziness-protocol
source_path: skills/principle-laziness-protocol/SKILL.md
upstream_commit: b1fbf4b
lines: 10
phase: implementation
invocation: by-reference
tier: nice
cluster: "[[Cluster - Simplification]]"
converges_into: ["[[mstack-principle-subtract-first]]", "[[mstack-always-on]]"]
tags: [skill, principle, pack/pstack, phase/implementation, tier/nice]
updated: 26/11/2026
---

# principle-laziness-protocol

> Bias toward deletion and the smallest change that solves the problem.

## What it does

Stops diff inflation: abstractions, layers, "elegant" boilerplate, and the same decision re-derived in several places (signal threading).

## When it fires

Never from its description (`disable-model-invocation: true`). First entry of the Core group in `skills/poteto-mode/SKILL.md:37`. Trigger: refactoring, sizing a diff, or tempted to add abstractions, layers or signal threading. Cited in `playbooks/feature.md:12`, `playbooks/prototype.md:5`, `playbooks/refactoring.md:10`, `playbooks/hillclimb.md:17` and `skills/arena/SKILL.md:34`.

## How it works

1. Consolidate decisions: put a repeated choice behind one source of truth and pass the result as a simple flag.
2. Minimise the diff: the smallest change that solves the problem.

## Notable ideas

- "Fewer lines beat "elegant" boilerplate." (`skills/principle-laziness-protocol/SKILL.md:10`)
- "Put it behind one source of truth and pass the result as a simple flag." (`skills/principle-laziness-protocol/SKILL.md:9`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| "Consolidate decisions → pass a flag" targets a specific agent habit | Body is two bullets; the "bias toward deletion" rule is in the description |
| Widely cited: four playbooks plus `arena` (only guard-the-context-window, at five playbooks, is cited more) | Heavy overlap with [[ps-principle-subtract-before-you-add]] |

## Convergence

**Decision:** merge. Three pstack principles say "delete first" three ways; mstack keeps one (`research/pstack/03-principles.md` "Merge" item 1).

What goes where:
- **"Smallest diff" + "consolidate decisions, pass a flag"** → bullet 1 of [[mstack-principle-subtract-first]] (with [[ps-principle-subtract-before-you-add]] and [[ps-principle-migrate-callers-then-delete-legacy-apis]]).
- **"Subtract before you add; smallest diff that solves it"** → [[mstack-always-on]] L0 line.
- Cleanup passes are [[Delegated to Built-ins]] (`/simplify`), which can point at the principle file.

## Related

- Same pack: [[ps-principle-subtract-before-you-add]] · [[ps-principle-migrate-callers-then-delete-legacy-apis]] · [[ps-principle-minimize-reader-load]] · [[ps-playbook-refactoring]] · [[ps-playbook-feature]] · [[_pstack]]
- Cluster: [[Cluster - Simplification]]
- Same job elsewhere: [[ao-code-simplification]] · [[mp-codebase-design]]
- mstack: [[mstack-principle-subtract-first]] · [[mstack-always-on]] · [[Delegated to Built-ins]]
