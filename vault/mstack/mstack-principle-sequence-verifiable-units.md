---
type: mstack-target
layer: L3
kind: principle
status: draft
name: principle-sequence-verifiable-units
handle: "one unit at a time"
planned_path: principles/sequence-verifiable-units.md
merged_from: ["[[ps-principle-sequence-verifiable-units]]", "[[ps-principle-outcome-oriented-execution]]", "[[mp-to-tickets]]", "[[ao-incremental-implementation]]", "[[ao-planning-and-task-breakdown]]", "[[ao-command-build]]"]
cluster: "[[Cluster - Implementation]]"
tags: [mstack, layer/L3, kind/principle, status/draft]
updated: 26/11/2026
---

# principle: sequence-verifiable-units

> **Rule:** Break work into small units that each end in a checkable state, do not advance until the current unit is green, and land them in the order that proves the work (failing test, then fix).

Steering handle: **"one unit at a time"**.

## Failure it prevents

- Big-bang changes checked once at the end, where a failure could be anywhere.
- Horizontal layers (all the schema, then all the API, then all the UI) that only work together at the very end.
- Commit histories a reviewer cannot follow or bisect.

## In practice

1. Each unit is a bracket: known-good state, one change, run the check, proceed. Run the per-unit check even when a tool did the edit.
2. Slice vertically (tracer bullets): each slice is thin but end-to-end.
3. Delivery order proves itself: failing test before the fix, subtraction before the reshape, baseline before the treatment. One commit per unit, staging only the files it touched (`git add <files>`, never `-A`).
4. **Carve-out (planned rewrites):** inside an explicit expand/contract or phased migration, do not write throwaway compatibility code just to keep every intermediate state smooth. Fence the breakage to the phase and prove correctness at the phase boundary.

## Merged from

| Source | What it contributes |
|---|---|
| [[ps-principle-sequence-verifiable-units]] (base) | "do not advance until the current one is green" (`skills/principle-sequence-verifiable-units/SKILL.md:9`) |
| [[ps-principle-outcome-oriented-execution]] | The planned-rewrite carve-out |
| [[mp-to-tickets]] | Tracer-bullet vertical slices with blocking edges |
| [[ao-incremental-implementation]] | Increment loop, keep-it-compilable default |
| [[ao-planning-and-task-breakdown]] | Risk-first ordering, "and"-in-title split test |
| [[ao-command-build]] | "one commit per task so any point is a clean rollback" (`.claude/commands/build.md:36`) |

## Used by

[[mstack-build]] · [[mstack-task-list]] · [[mstack-test-first]] · every flow's implement loop ([[mstack-flow-feature]], [[mstack-flow-bug-fix]], [[mstack-flow-hillclimb]], [[mstack-flow-autonomous-run]], [[mstack-flow-multi-phase-plan]]).

## Related

[[mstack-principle-separate-before-serializing]] · [[Cluster - Implementation]] · [[Cluster - Tickets]]
