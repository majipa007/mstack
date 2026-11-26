---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Feature
source_path: skills/poteto-mode/playbooks/feature.md
upstream_commit: b1fbf4b
lines: 21
phase: implementation
invocation: by-reference
tier: must
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[mstack-flow-feature]]", "[[mstack-implement]]"]
tags: [skill, playbook, pack/pstack, phase/implementation, tier/must]
updated: 26/11/2026
---

# Feature

> Trace, settle the shape, write a four-item throughput checkpoint, delegate the code with a named data shape, verify on the real surface, ship in small ordered commits.

## What it does

The lead owns the design and the review; a subagent writes the code. The playbook forces a design step and a parallelism plan before any code, and makes delegation mandatory so the author never reviews its own work.

## When it fires

Read by path from `/poteto-mode` when the task adds behaviour. Not model-invoked.

## How it works

1. Trace the affected subsystem.
2. `architect` for the shape.
3. Throughput checkpoint as four todos (keep each with `n/a: <reason>` if it does not apply): blocking first steps, independent workstreams, shared mutable state (split before serializing), smallest safe decomposition.
4. Delegate code-writing with a specific scope: file paths, named data shape and its organizing structure, success criteria. Several valid shapes → `arena`, no skip-with-reason.
5. Verify on the matching surface; inconclusive or wrong surface is flagged, not passed.
6. Rebase into small ordered commits (sequence-verifiable-units).
7. Contested design → `interrogate` before shipping.
8. Run Opening a PR.

Reply contract: what was built, what was chosen and why, the checkpoint, open decisions, tables for alternatives.

## Notable ideas

- "Mandatory: no skip-with-reason escape ... (the gain is review separation, not lines saved)." (`skills/poteto-mode/playbooks/feature.md:12`)
- Named data shape before logic: "a state machine over scattered booleans, a table/registry over branching" (`feature.md:12`)
- "Parent-level fan-out is for slices that produce independent artifacts" (`feature.md:19`)
- `n/a: <reason>` instead of dropping a checklist item keeps the skip visible.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Design before code, with named data shape | No requirements step: assumes the goal is already clear (pstack has no planning skill) |
| Throughput checkpoint makes parallelism a decision | Mandatory delegation plus arena is expensive for small features |
| Review separation by construction | Model slugs and Cursor cloud agents baked in |
| Clear reply contract | Step 4 is one very dense paragraph |

## Convergence

**Decision: MUST, becomes [[mstack-flow-feature]]; execution discipline feeds [[mstack-implement]].**

- Steps 1-2 → [[mstack-domain-model]] (Matt `codebase-design` base + pstack `architect` tie-breakers).
- Step 3 throughput checkpoint (four items, `n/a: <reason>`) → [[mstack-implement]] and [[mstack-principle-separate-before-serializing]].
- Step 4 delegation with named data shape → [[mstack-implement]] + [[mstack-ref-worker]] + [[mstack-principle-data-shape-and-boundaries]]. Arena made optional (user-only [[mstack-arena]]), not mandatory.
- Step 5 → [[mstack-principle-prove-it-works]]. Step 6 → [[mstack-principle-sequence-verifiable-units]]. Step 7 → [[mstack-interrogate]]. Step 8 → [[mstack-commit-and-pr]].
- Added by mstack (from Matt): grilling, spec and tickets in front, because pstack deliberately has none.

## As an mstack flow

Initiator route: **feature**. Cues: "add", "build", "support X", a ticket or spec reference. Sizing sub-routes: *small* (1-2 obvious files: skip spec/tickets), *medium* (default), *large/multi-PR* (hand to [[ps-playbook-multi-phase-plan]] path).

- [x] Restate goal, smallest change, out-of-scope line → [[mstack-always-on]]
- [ ] Underspecified ask: frontier grilling round → [[mstack-grilling]]
- [ ] Write or update the spec with Always / Ask first / Never boundaries → [[mstack-spec]]
- [ ] Split into vertical-slice tickets → [[mstack-tickets]]
- [x] Trace the affected subsystem → [[mstack-domain-model]]
- [x] Settle the shape (two candidate shapes, pick by the three tie-breakers) → [[mstack-domain-model]]
- [ ] Design fork you can settle by running something → [[mstack-prototype]]
- [ ] Several valid implementation shapes: bake-off → [[mstack-arena]]
- [ ] Version-dependent API code: cite the docs → [[mstack-source-check]]
- [x] Throughput checkpoint (blocking first steps, workstreams, shared state, decomposition) → [[mstack-implement]]
- [x] Implement slice by slice, test first → [[mstack-implement]] + [[mstack-tdd]]
- [x] Verify on the real surface → [[mstack-principle-prove-it-works]]
- [x] Review the diff (standards, spec, correctness) → [[mstack-review-diff]]
- [ ] Contested design: run-proof adversaries → [[mstack-interrogate]]
- [ ] Touches auth, data or network: security pass → [[mstack-ref-security]] (built-in security-review, see [[Delegated to Built-ins]])
- [x] Small ordered commits and PR body → [[mstack-commit-and-pr]]
- [ ] Release with rollback plan → [[mstack-ship]]

## Related

- Siblings: [[ps-playbook-multi-phase-plan]] · [[ps-playbook-prototype]] · [[ps-playbook-refactoring]] · [[ps-playbook-opening-a-pr]] · [[ps-playbook-autonomous-run]] · [[_pstack]]
- pstack skills: [[ps-architect]] · [[ps-arena]] · [[ps-interrogate]] · [[ps-swarm]] · [[ps-principle-separate-before-serializing-shared-state]] · [[ps-principle-model-the-domain]] · [[ps-principle-sequence-verifiable-units]]
- Cluster: [[Cluster - Implementation]] · [[Cluster - Architecture]]
- Other packs: [[mp-implement]] · [[mp-implement-spec]] · [[mp-to-spec]] · [[mp-to-tickets]] · [[ao-incremental-implementation]] · [[ao-command-build]] · [[ao-spec-driven-development]]
