---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Refactoring
source_path: skills/poteto-mode/playbooks/refactoring.md
upstream_commit: b1fbf4b
lines: 16
phase: implementation
invocation: by-reference
tier: nice
cluster: "[[Cluster - Simplification]]"
converges_into: ["[[mstack-principle-subtract-first]]", "[[mstack-principle-minimize-reader-load]]"]
tags: [skill, playbook, pack/pstack, phase/implementation, tier/nice]
updated: 26/11/2026
---

# Refactoring

> The structure changes, the behaviour does not: pin behaviour first, subtract before adding, migrate callers and delete the old API in one wave, prove equivalence, revert if reader load did not drop.

## What it does

Focused-to-medium structural change with a pinned behaviour contract. Distinct from Feature (adds behaviour) and Bug fix (corrects it). Large cross-cutting work goes to `figure-it-out`.

## When it fires

Read by path when `/poteto-mode` matches the task to "Refactoring" in its playbook list (`skills/poteto-mode/SKILL.md:110`): a focused-to-medium structural change with no behaviour change. Large or cross-cutting structural work goes to `figure-it-out` instead (`refactoring.md:5`).

## How it works

1. Pin the contract: characterization test, snapshot or equivalence harness before structure moves. Type check and lint are not a pin.
2. Name the missing structure (model-the-domain). The reshape must delete branches or invalid states, not add indirection.
3. Name the target shape as if built today; `architect` if it crosses a function boundary.
4. Subtract before adding: dead code, one-caller wrappers, redundant validators, orphan references.
5. Small behaviour-preserving steps, pin green each time. Migrate every caller and delete the old API in the same wave; no shims. Spot-check renames in strings and prose.
6. Prove unchanged behaviour on the real artefact (equivalence script, replayed baseline, smoke run).
7. Keep only if reader load dropped somewhere; else revert.
8. Commits: subtraction, reshape, follow-on cleanup. Opening a PR.

## Notable ideas

- "The structure changes. The behavior does not." (`skills/poteto-mode/playbooks/refactoring.md:3`)
- "Type check and lint are not a pin." (`refactoring.md:7`)
- "If the diff does not lower reader load somewhere, revert it." (`refactoring.md:13`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Behaviour pin before any move | "No shims" is wrong for published APIs with external callers (needs expand-contract) |
| Explicit keep/revert criterion (reader load) | Reader load is judged, not measured |
| Commit order: subtract, reshape, cleanup | Overlaps built-in `/simplify` for small cleanups |

## Convergence

**Decision: NICE. No refactor flow in the draft list; ideas go to principles and the gap is logged.**

- Subtract-first, migrate-callers-then-delete, "reshape must delete branches" → [[mstack-principle-subtract-first]].
- Reader-load keep/revert test → [[mstack-principle-minimize-reader-load]].
- "Type check and lint are not a pin" → [[mstack-principle-test-behavior]] and [[mstack-principle-prove-it-works]].
- Small cleanups go to built-in `/simplify` ([[Delegated to Built-ins]]). For external APIs, graft Osmani `deprecation-and-migration` expand-contract instead of "no shims".
- **Gap:** a named `mstack-flow-refactor` is a natural initiator route that the draft lacks; logged in [[Gaps]]. Until then the initiator composes it from the steps below.

## As an mstack flow

Initiator route: **refactor** (no behaviour change). Cues: "clean up", "restructure", "no behaviour change", "extract", "rename across". Small local tidy-ups: initiator proposes built-in `/simplify` instead.

- [x] Restate target structure and "no behaviour change" → [[mstack-always-on]]
- [x] Pin behaviour (characterization test, snapshot, equivalence harness) → [[mstack-tdd]]
- [x] Name the missing structure and the target shape → [[mstack-domain-model]]
- [x] Subtract first (dead code, one-caller wrappers, orphans) → [[mstack-principle-subtract-first]]
- [x] Small behaviour-preserving steps, pin green each time → [[mstack-implement]] + [[mstack-principle-sequence-verifiable-units]]
- [ ] Public API: expand-contract instead of same-wave delete → [[mstack-tickets]]
- [ ] Large or cross-cutting: design a custom run → [[mstack-figure-it-out]]
- [x] Prove equivalence on the real artefact → [[mstack-principle-prove-it-works]]
- [x] Reader-load check: revert if it did not drop → [[mstack-principle-minimize-reader-load]]
- [ ] Small cleanup pass → built-in `/simplify` ([[Delegated to Built-ins]])
- [x] Review the diff → [[mstack-review-diff]]
- [x] Commits: subtract, reshape, cleanup; PR → [[mstack-commit-and-pr]]

## Related

- Siblings: [[ps-playbook-feature]] · [[ps-playbook-bug-fix]] · [[ps-playbook-visual-parity]] · [[_pstack]]
- pstack skills: [[ps-principle-subtract-before-you-add]] · [[ps-principle-migrate-callers-then-delete-legacy-apis]] · [[ps-principle-minimize-reader-load]] · [[ps-principle-model-the-domain]] · [[ps-principle-laziness-protocol]] · [[ps-figure-it-out]] · [[ps-architect]]
- Cluster: [[Cluster - Simplification]] · [[Cluster - Architecture]]
- Other packs: [[mp-improve-codebase-architecture]] · [[mp-codebase-design]] · [[ao-code-simplification]] · [[ao-deprecation-and-migration]] · [[ao-command-code-simplify]]
