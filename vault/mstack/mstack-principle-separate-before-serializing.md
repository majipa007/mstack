---
type: mstack-target
layer: L3
kind: principle
status: draft
name: principle-separate-before-serializing
handle: "separate first"
planned_path: principles/separate-before-serializing.md
merged_from: ["[[ps-principle-separate-before-serializing-shared-state]]", "[[ps-playbook-feature]]", "[[mp-implement-spec]]", "[[ps-swarm]]"]
cluster: "[[Cluster - Implementation]]"
tags: [mstack, layer/L3, kind/principle, status/draft]
updated: 26/11/2026
---

# principle: separate-before-serializing

> **Rule:** When concurrent actors might write the same file, branch, key or object, first give each its own (file, key, branch, worktree); serialize structurally only when one shared writer is a real invariant.

Steering handle: **"separate first"**.

## Failure it prevents

- Parallel subagents clobbering each other's edits in one working tree or one state file.
- "Locking" by instruction ("please don't touch X"), which is not concurrency control.
- Serializing work that could have run in parallel, because a lock felt safer.

## In practice

1. Ask: do the actors need one shared object, or are they publishing independent facts? Default to separate targets; merge where the state is read.
2. Two workers writing their own field into one `state.json` is still shared mutation.
3. Parallel agents get one git worktree each; one merger integrates.
4. Real invariant only: serialize structurally (single writer, lockfile, sequential phases, compare-and-swap).

## Merged from

| Source | What it contributes |
|---|---|
| [[ps-principle-separate-before-serializing-shared-state]] (base) | "Instructions are not concurrency control, and "we need a lock" is a smell to check first." (`skills/principle-separate-before-serializing-shared-state/SKILL.md:11`) |
| [[ps-playbook-feature]] | "Shared mutable state" item in the throughput checkpoint |
| [[mp-implement-spec]] | Frontier of ready tickets, one worktree per implementer, a merger |
| [[ps-swarm]] | Fan-out with disjoint ownership |

## Used by

[[mstack-implement]] (whole-spec mode) · [[mstack-swarm]] · [[mstack-flow-feature]] (throughput checkpoint) · [[mstack-flow-hillclimb]] (parallel hypotheses) · [[mstack-flow-visual-parity]] (one owner per component) · [[mstack-ref-orchestration]].

## Related

[[mstack-principle-sequence-verifiable-units]] · [[mstack-ref-idempotency]] · [[Cluster - Implementation]]
