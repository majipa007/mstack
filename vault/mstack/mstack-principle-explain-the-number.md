---
type: mstack-target
layer: L3
kind: principle
status: draft
name: principle-explain-the-number
handle: "explain the number"
planned_path: principles/explain-the-number.md
merged_from: ["[[ps-principle-explain-the-number]]", "[[ps-benchmark-checklist]]", "[[ps-playbook-hillclimb]]", "[[ps-playbook-eval]]", "[[ao-performance-optimization]]"]
cluster: "[[Cluster - Performance]]"
tags: [mstack, layer/L3, kind/principle, status/draft]
updated: 26/11/2026
---

# principle: explain-the-number

> **Rule:** Before you trust, report or act on a measured number, name what limits it and rule out everything else it could be measuring; keep the run count, spread and limiter with the number.

Steering handle: **"explain the number"** (or "why not double?").

## Failure it prevents

- A "40% faster" that measured cached work, skipped work, errors or noise.
- Claiming a win from reading the code.
- Stopping early on a lucky run, or chasing an effect smaller than run-to-run spread.

## In practice

1. **Write the decision before you run:** the result that would change it, and the noise floor.
2. **"Why not double?"** Name the resource or code path that bounds the result, from a profile or counters taken during a run. A guess from source is not a limiter.
3. List what else the number could be (errors, cached or skipped work, code that never ran, an untuned side, noise, a piece too small to matter) and rule each out with evidence.
4. Report median of N with the spread. Stop when spread exceeds the effect.
5. For an eval score: did every run do the task, does the gap hold across trials and models, does the scenario matter.

## Merged from

| Source | What it contributes |
|---|---|
| [[ps-principle-explain-the-number]] (base) | "Ask "why not double?"" and the alternatives list (`skills/principle-explain-the-number/SKILL.md:10`) |
| [[ps-benchmark-checklist]] | Harness vetting: A/B alternation, limiter question, error and work counts |
| [[ps-playbook-hillclimb]] | Harness sensitivity proof before freezing |
| [[ps-playbook-eval]] | Blinding rules for eval numbers |
| [[ao-performance-optimization]] | Keep/revert ledger; ""Neutral" is a revert, not a keep." (`skills/performance-optimization/SKILL.md:158`) |

## Used by

[[mstack-measure]] (L1 skill body) · [[mstack-flow-hillclimb]] · [[mstack-flow-bug-fix]] (performance route) · [[mstack-commit-and-pr]] (cite the measurement).

## Related

[[mstack-principle-prove-it-works]] · [[Cluster - Performance]]
