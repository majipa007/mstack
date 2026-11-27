---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-migrate-callers-then-delete-legacy-apis
source_path: skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md
upstream_commit: b1fbf4b
lines: 14
phase: implementation
invocation: by-reference
tier: nice
cluster: "[[Cluster - Simplification]]"
converges_into: ["[[mstack-principle-subtract-first]]", "[[mstack-task-list]]"]
tags: [skill, principle, pack/pstack, phase/implementation, tier/nice]
updated: 26/11/2026
---

# principle-migrate-callers-then-delete-legacy-apis

> For an internal API, migrate every caller and delete the old API in the same wave; no compatibility layers.

## What it does

Stops old and new APIs living side by side forever, compatibility shims, and tests that pin pre-refactor internals.

## When it fires

Never from its description (`disable-model-invocation: true`). Architecture group of the index in `skills/poteto-mode/SKILL.md:54`. Trigger: introducing a new internal API while old callers still exist. Cited in `playbooks/refactoring.md:11`.

## How it works

1. **Core rule (description only):** migrate callers and delete the old API in the same wave.
2. Update tests to assert the new contract; delete tests that only protect old implementation details.
3. Scope gate, all must hold: no external users depend on compatibility; the project can absorb coordinated breaking changes; the new API is part of a simplification or refactor initiative.

## Notable ideas

- "Update tests to assert the new contract, and delete tests that only protect pre-refactor implementation details" (`skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md:9`)
- "No external users depend on backward compatibility" (`skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md:12`) - first condition of the scope gate.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Explicit scope gate for when the aggressive approach is safe | Body starts mid-thought; the core rule exists only in the description |
| Complements Osmani's external deprecation-window approach | Third "delete first" rule in the pack |

## Convergence

**Decision:** merge into one subtract principle (`research/pstack/03-principles.md` "Merge" item 1).

What goes where:
- **Rule + three-condition scope gate** → bullet 3 of [[mstack-principle-subtract-first]] ("internal APIs: migrate and delete in one wave"), with the rule stated in the body.
- **Wide refactors** → referenced from [[mstack-task-list]] alongside Osmani `deprecation-and-migration` for the external case (expand-contract) (`analysis/06` §5.4).
- Test half overlaps [[mstack-principle-test-behavior]] (delete implementation-pinned tests).

## Related

- Same pack: [[ps-principle-subtract-before-you-add]] · [[ps-principle-laziness-protocol]] · [[ps-principle-outcome-oriented-execution]] · [[ps-principle-test-behavior-not-implementation]] · [[ps-playbook-refactoring]] · [[_pstack]]
- Cluster: [[Cluster - Simplification]]
- Same job elsewhere: [[ao-deprecation-and-migration]] · [[mp-to-tickets]]
- mstack: [[mstack-principle-subtract-first]] · [[mstack-task-list]] · [[mstack-principle-test-behavior]]
