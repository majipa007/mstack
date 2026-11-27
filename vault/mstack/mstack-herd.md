---
type: mstack-target
name: mstack-herd
aliases: [herd, swarm, mstack-swarm]
formerly: mstack-swarm
layer: L2
status: draft
invocation: user-only
sources: ["[[ps-swarm]]"]
cluster: "[[Cluster - Implementation]]"
tags: [mstack, layer/L2, status/draft, phase/implementation]
updated: 27/11/2026
---

# mstack-herd

> Fan out N parallel workers over slices or a race, with the done predicate and race selection rule declared before spawning, then aggregate into one report where missing evidence counts as a gap, not a pass.

*Formerly `swarm`. Origin: pstack's swarm.*

## Purpose

Costly parallel fan-out for independent slices (migrations, many files) or a race (several approaches, first to pass wins). Also usable for parallel verification.

## Typed as / offered when

- Typed: `/mstack:herd <goal>`.
- Offered by [[mstack-start]] when the throughput checkpoint finds independent workstreams.

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[ps-swarm]] | Frame / Fan out / Aggregate / Report; selection rule declared up front (`first pass`, `rank all`, `best-of`); each worker has its own writable output; `PASS` / `ISSUES` / `BLOCKED` |

Key lines: "A worker that can prove a defect reports `ISSUES` and lists every issue it can prove, not only the first." (`PS/skills/swarm/SKILL.md:31`); "A gap does not count as a pass." (`:37`).

## Steps sketch

1. Frame: done predicate, shape (slices, race, mixed), selection rule for races.
2. Partition along seams only ([[mstack-principle-separate-before-serializing]]).
3. Spawn all workers in one turn, each brief starting with [[mstack-ref-worker]]; for measurements, give exact SHAs and method.
4. Drop a result missing its SHAs or method; respawn once; a second miss is a recorded gap.
5. Aggregate into one report.

## Open questions

1. Cloud vs local subagents; cost cap.
2. Depth ≤ 1 (orchestration doctrine): workers never spawn workers.
3. Merge with [[mstack-build]] whole-spec mode?

## Related

[[Cluster - Implementation]] · [[mstack-build]] · [[mstack-compare-options]] · [[mstack-ref-orchestration]] · [[ao-ref-orchestration-patterns]]
