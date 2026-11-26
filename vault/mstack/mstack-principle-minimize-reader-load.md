---
type: mstack-target
layer: L3
kind: principle
status: draft
name: principle-minimize-reader-load
handle: "30-second test"
planned_path: principles/minimize-reader-load.md
merged_from: ["[[ps-principle-minimize-reader-load]]", "[[ps-playbook-refactoring]]", "[[ao-code-simplification]]", "[[mp-codebase-design]]"]
cluster: "[[Cluster - Simplification]]"
tags: [mstack, layer/L3, kind/principle, status/draft]
updated: 26/11/2026
---

# principle: minimize-reader-load

> **Rule:** Keep both the layers between a question and its answer and the hidden or mutable state a reader must hold as small as possible; a new reader should find where X comes from and what can change it in 30 seconds.

Steering handle: **"30-second test"**.

## Failure it prevents

- One-caller wrappers, adapters with no second implementation, pass-through methods.
- Mutable state with wide scope that every reader must track.
- Refactors that move code around without making it easier to read.

## In practice

1. Collapse layers that only forward.
2. Shrink state scope: returns over mutations, locals over fields, fields over module state, module state over globals. Derive instead of sync.
3. Name an invariant once, at the boundary.
4. A refactor that does not lower reader load somewhere is reverted.
5. Do not remove a comment you do not understand (kept from Osmani for normal work).

Compatible with Matt's deep modules: collapsing a shallow layer is the deletion test from [[mp-codebase-design]] passing.

## Merged from

| Source | What it contributes |
|---|---|
| [[ps-principle-minimize-reader-load]] (base) | The 30-second test (`skills/principle-minimize-reader-load/SKILL.md:15`) |
| [[ps-playbook-refactoring]] | Success measure of a refactor is reduced reader load; revert otherwise |
| [[ao-code-simplification]] | Comment caution; the cleanup pass itself is the built-in `/simplify` ([[Delegated to Built-ins]]) |
| [[mp-codebase-design]] | Deletion test, "Two adapters means a real one" |

## Used by

[[mstack-review-diff]] (Standards axis) · built-in `/simplify` callers · [[mstack-domain-model]] · refactor work (no flow yet, see [[Gaps]]).

## Related

[[mstack-principle-subtract-first]] · [[mstack-principle-data-shape-and-boundaries]] · [[Cluster - Simplification]]
