---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-sequence-verifiable-units
source_path: skills/principle-sequence-verifiable-units/SKILL.md
upstream_commit: b1fbf4b
lines: 13
phase: implementation
invocation: by-reference
tier: must
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[mstack-principle-sequence-verifiable-units]]", "[[mstack-implement]]", "[[mstack-commit-and-pr]]"]
tags: [skill, principle, pack/pstack, phase/implementation, tier/must]
updated: 26/11/2026
---

# principle-sequence-verifiable-units

> Order work as small units that each end in a checkable state; do not advance until the current one is green.

## What it does

Prevents big-bang sweeps where a failure cannot be localised, and commit or PR stacks that do not prove themselves to a reviewer. Treats the order of delivery as evidence.

## When it fires

Never from its description (`disable-model-invocation: true`). Verification group of the index in `skills/poteto-mode/SKILL.md:61` (the only entry that spells out its leaf name). Trigger: multi-step work (sweeps, migrations, runs of similar edits) and how commits and PRs are stacked.

## How it works

1. Each unit is a bracket: known-good state, one change, run the check, proceed.
2. Run the per-unit check even when a tool does the edits.
3. Deliver in proof order: failing test before fix, subtraction before reshape, baseline before treatment.
4. Each commit lands on its own.

## Notable ideas

- "Deliver in the order that proves the work: the failing test first, then the fix." (`skills/principle-sequence-verifiable-units/SKILL.md:13`)
- "Run the per-unit check even when a tool does the edits." (`skills/principle-sequence-verifiable-units/SKILL.md:11`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Delivery order as reviewer evidence is unique | Needs the [[ps-principle-outcome-oriented-execution]] carve-out stated beside it |
| Works with tool-driven sweeps ([[ps-principle-build-the-lever]]) | |

## Convergence

**Decision:** adopt (MUST, `00-SYNTHESIS.md` §4.2), merged with its carve-out.

What goes where:
- **Rule + proof-order + carve-out** → [[mstack-principle-sequence-verifiable-units]]: green per unit by default; fenced breakage only inside a planned migration; full verification at the end. Also absorbs "scaffold first" from [[ps-principle-foundational-thinking]].
- **Commit per slice, then review the range** → [[mstack-implement]] (`00-SYNTHESIS.md` §5 row 6).
- **Proof-ordered commit stacks** → [[mstack-commit-and-pr]] (failing-test commit before fix commit).
- Common-ground line "vertical slices, not horizontal layers" → [[mstack-tickets]].

Pipeline role ([[mstack-start]]): the initiator's plan is itself a sequence of verifiable units; each step it proposes names its check.

## Related

- Same pack: [[ps-principle-outcome-oriented-execution]] · [[ps-principle-build-the-lever]] · [[ps-principle-prove-it-works]] · [[ps-playbook-multi-phase-plan]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Implementation]]
- Same job elsewhere: [[ao-incremental-implementation]] · [[ao-git-workflow-and-versioning]] · [[mp-to-tickets]] · [[mp-tdd]] · [[mp-implement]]
- mstack: [[mstack-principle-sequence-verifiable-units]] · [[mstack-implement]] · [[mstack-commit-and-pr]] · [[mstack-tickets]] · [[mstack-start]]
