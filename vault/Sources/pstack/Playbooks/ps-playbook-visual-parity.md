---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Visual parity
source_path: skills/poteto-mode/playbooks/visual-parity.md
upstream_commit: b1fbf4b
lines: 11
phase: testing-verification
invocation: by-reference
tier: nice
cluster: "[[Cluster - Definition of Done]]"
converges_into: ["[[mstack-flow-visual-parity]]"]
tags: [skill, playbook, pack/pstack, phase/testing-verification, tier/nice]
updated: 26/11/2026
---

# Visual parity

> The baseline is the spec: screenshot harness first, migrate one component at a time, zero image diff or it fails, and never touch the harness or baseline.

## What it does

A UI migration recipe (framework swap, design-system port) where equivalence is proven by image diff, not by eye.

## When it fires

Read by path when `/poteto-mode` matches the task to "Visual parity" in its playbook list (`skills/poteto-mode/SKILL.md:110`): a UI migration that must stay pixel-exact against a baseline.

## How it works

1. Build the baseline first: a visual regression harness across component states (plus target when matching two implementations). No baseline, no parity claim.
2. Anti-shortcut clauses: no harness edits, no baseline tampering, no restructuring to make a diff pass. A wrong-looking baseline means stop and ask.
3. Migrate one component at a time; parallelize across worktrees, shared primitives first as a blocking phase.
4. Image diff each component on the real surface. Nonzero is a fail; loop until zero.
5. Opening a PR per component or safe batch.

## Notable ideas

- "Equivalence is verified by image diff, not by eye." (`skills/poteto-mode/playbooks/visual-parity.md:3`)
- "no harness modifications, no baseline tampering, no component restructuring to make a diff pass" (`visual-parity.md:6`)
- "No baseline, no parity claim." (`visual-parity.md:5`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Anti-reward-hacking clauses stated up front | Frontend only |
| Zero-diff gate is unambiguous | Pixel-exact can be too strict for font or antialiasing noise; no tolerance policy |
| Shared primitives first as a blocking phase | Needs control-ui tooling from another plugin |

## Convergence

**Decision: NICE, optional L3 flow [[mstack-flow-visual-parity]]** (only if the user does frontend work, synthesis Q8).

- Whole recipe kept as the flow. Anti-shortcut clauses also seed [[mstack-constraints]] (bar-lowering moves).
- Complements Osmani `browser-testing-with-devtools` screenshot checks, which lack a zero-diff gate.
- Cluster placement: Definition of Done (it defines "done" for a migration). Nearest alternatives: Implementation, TDD.

## As an mstack flow

Initiator route: **UI migration with no visual change**. Cues: "port to", "swap component library", "should look identical". Offered only when the web bundle is enabled.

- [x] Restate scope: which components, which states → [[mstack-always-on]]
- [x] Build and commit the screenshot baseline harness (blocking) → [[mstack-flow-visual-parity]]
- [x] State the anti-shortcut clauses in the plan → [[mstack-constraints]]
- [x] Migrate shared primitives first → [[mstack-implement]]
- [x] Migrate one component at a time; image diff to zero → [[mstack-flow-visual-parity]]
- [ ] Parallel components across worktrees → [[mstack-swarm]]
- [x] Review each diff → [[mstack-review-diff]]
- [x] PR per component or safe batch with diff results → [[mstack-commit-and-pr]]

## Related

- Siblings: [[ps-playbook-refactoring]] · [[ps-playbook-feature]] · [[_pstack]]
- pstack skills: [[ps-principle-separate-before-serializing-shared-state]] · [[ps-principle-prove-it-works]]
- Cluster: [[Cluster - Definition of Done]] · [[Cluster - Implementation]]
- Other packs: [[ao-browser-testing-with-devtools]] · [[ao-frontend-ui-engineering]] · [[ao-constraint-driven-development]]
