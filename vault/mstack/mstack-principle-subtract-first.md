---
type: mstack-target
layer: L3
kind: principle
status: draft
name: principle-subtract-first
handle: "subtract first"
planned_path: principles/subtract-first.md
merged_from: ["[[ps-principle-subtract-before-you-add]]", "[[ps-principle-laziness-protocol]]", "[[ps-principle-migrate-callers-then-delete-legacy-apis]]", "[[ps-playbook-refactoring]]", "[[ao-incremental-implementation]]", "[[ao-performance-optimization]]"]
cluster: "[[Cluster - Simplification]]"
tags: [mstack, layer/L3, kind/principle, status/draft]
updated: 26/11/2026
---

# principle: subtract-first

> **Rule:** Remove before you add, and ship the smallest diff that solves the problem; when replacing an internal API, migrate every caller and delete the old one in the same wave.

Steering handles: **"subtract first"**, **"noticed not touching"** (scope half lives in [[mstack-always-on]]).

## Failure it prevents

- Diff inflation: speculative abstractions, layers, validators and guards beyond what the spec demands.
- Compatibility shims and parallel old/new paths that never get deleted.
- Stub references and "might help" changes that accrete complexity nobody measured.

## In practice

1. Sequence removal before construction: dead code, one-caller wrappers, redundant validators, orphan references go first, in their own commit.
2. Design for observed usage, not speculative edge cases.
3. Internal API change: migrate callers and delete the old API together. **Carve-out:** public or external consumers (Hyrum's law) use expand/contract instead, see [[ao-deprecation-and-migration]].
4. A change that does not pay for itself is reverted ("neutral is a revert").
5. Out-of-scope findings are listed, not fixed.

## Merged from

| Source | What it contributes |
|---|---|
| [[ps-principle-subtract-before-you-add]] (base) | "When evolving a system, remove complexity first, then build." (`skills/principle-subtract-before-you-add/SKILL.md:9`) |
| [[ps-principle-laziness-protocol]] | Smallest change that solves the problem; no signal threading |
| [[ps-principle-migrate-callers-then-delete-legacy-apis]] | Same-wave migration; no shims |
| [[ps-playbook-refactoring]] | Subtraction commit before the reshape (graft; candidate refactor flow is in [[Gaps]]) |
| [[ao-incremental-implementation]] | Simplicity rule and "NOTICED BUT NOT TOUCHING" (`skills/incremental-implementation/SKILL.md:129`) |
| [[ao-performance-optimization]] | ""Neutral" is a revert, not a keep." (`skills/performance-optimization/SKILL.md:158`) |

Cleanup passes themselves go to the built-in `/simplify` ([[Delegated to Built-ins]]); this file is what callers point it at.

## Used by

[[mstack-implement]] · [[mstack-review-diff]] (Standards axis) · [[mstack-flow-feature]] · [[mstack-flow-hillclimb]] (keep a simplification that holds the number) · L0 line in [[mstack-always-on]].

## Related

[[mstack-principle-minimize-reader-load]] · [[Cluster - Simplification]]
