---
type: mstack-target
layer: L3
kind: flow
status: retired
name: flow-hillclimb
planned_path: flows/hillclimb.md
instantiated_by: "[[mstack-start]]"
built_from: ["[[ps-playbook-hillclimb]]", "[[ps-playbook-perf-issue]]", "[[ps-benchmark-checklist]]", "[[ps-principle-explain-the-number]]", "[[ps-principle-build-the-lever]]", "[[ps-show-me-your-work]]", "[[ps-playbook-eval]]", "[[ps-playbook-trace-forensics]]", "[[ao-performance-optimization]]", "[[ao-ref-performance-checklist]]"]
cluster: "[[Cluster - Performance]]"
tags: [mstack, layer/L3, kind/flow, status/retired]
updated: 26/11/2026
---

# flow: hillclimb

> [!warning] Retired 27/11/2026
> Preset flows were replaced by dynamic pipelines: [[mstack-start]] builds each task's steps from its step menu. Kept as reference for the disciplines those steps carry.

> **You own the metric and the experiment's integrity.** One change, one measurement, keep or revert. Never stack untested changes, never claim a win from reading code.

Legend: `- [x]` default-on · `- [ ]` optional · **(locked)** cannot be unticked. Each step: what → skill · **gate:** exit condition.

## When the initiator picks it

| Signal | Example |
|---|---|
| A number to move toward a target | "get p95 under 200 ms", "cut bundle size 30%", "raise the eval pass rate" |
| Sustained, iterative improvement | "keep optimising until...", "see how far you can push it" |
| **Not this flow** | a one-off slowdown after a change → performance route of [[mstack-flow-bug-fix]]; "make it fast" with no number → agree a metric first or use [[mstack-root-cause-analysis]] |

Variants: **perf** (order hypotheses by the seven performance mantras: don't do it, don't do it again, do less, later, when nobody is looking, concurrently, cheaper); **eval score** (add blinding rules from [[ps-playbook-eval]]); **unattended** (borrow the wake mechanism from [[mstack-flow-autonomous-run]], not its stop rule).

## Steps

**Frame**
- [x] 1. Write or pick up the plan file holding this confirmed checklist → [[mstack-start]] · **gate:** plan file exists
- [x] 2. Ground the workload: trace the target, name what moves the result (data size, state, concurrency), pick a case that reproduces the complaint → [[mstack-kpi]] · **gate:** reproducing case named (none reproduces → fix the repro, do not climb)
- [x] 3. Fix the metric, its direction and a **stop predicate** pairing a target with a floor on attempts → [[mstack-kpi]] · **gate:** user agrees the numbers (planning asks)

**Harness**
- [x] 4. Build the harness, prove it separates contrasting workloads, then freeze it; it prints an error count and a count of work done → [[mstack-kpi]] + [[mstack-principle-explain-the-number]] · **gate:** sensitivity shown; one command emits median of N
- [x] 5. Record baseline and a green regression gate before any change → [[mstack-kpi]] · **gate:** both recorded
- [x] 6. Open the decision ledger (`decision.tsv`, gitignored): id, hypothesis, change, before, after, delta, tests, verdict, note → [[mstack-kpi]] · **gate:** file exists, read before each attempt
- [x] 7. **(locked)** Anti-tamper: no harness edits, no predicate relaxing, no baseline changes after freeze → [[mstack-quality-bar]] · **gate:** stated in the ledger header

**Loop** (repeat)
- [x] 8. One hypothesis naming a specific mechanism → change → measure → keep only if past noise **and** the regression gate is green, otherwise full revert → [[mstack-kpi]] + [[mstack-principle-sequence-verifiable-units]] · **gate:** ledger row written either way; one commit per kept change (`git add <files>`, never `-A`)
- [ ] 9. Delegate each attempt to a subagent and review its diff → [[mstack-ref-worker]] · **gate:** diff reviewed before measuring
- [ ] 10. Several independent hypotheses live: parallel attempts, one worktree each → [[mstack-principle-separate-before-serializing]] / [[mstack-herd]] · **gate:** no shared writes
- [ ] 11. Trace or heap evidence: query it, don't eyeball it → [[mstack-root-cause-analysis]] forensics reference · **gate:** limiter named from data
- [x] 12. Push past the first plateau: pivot category, combine near-misses, re-read the source → [[mstack-principle-attack-the-premise]] · **gate:** cheap untried hypotheses exhausted
- [x] 13. Correctness and simplicity outrank the number: revert a win that breaks behaviour; keep a simplification that holds the number → [[mstack-principle-subtract-first]]

**Finish**
- [x] 14. Stop when the predicate is met, or remaining ideas are marginal; surface a dead end instead of spinning → [[mstack-kpi]] · **gate:** predicate state reported honestly
- [x] 15. Review the accepted commits → [[mstack-review]] · **gate:** findings fixed
- [x] 16. Definition of Done → [[mstack-ref-definition-of-done]]
- [x] 17. PR with accepted commits in landing order; cite the measurement → [[mstack-commit]] · **gate:** baseline, final, delta, run count and spread in Verification

## Reply contract

Metric and target; baseline to final with percent delta; iterations run (kept vs reverted); each accepted fix on one line; the ledger path; the best next idea.

## Built from

- [[ps-playbook-hillclimb]] (base): "one change, one measurement, keep or revert. Never stack untested changes" (`skills/poteto-mode/playbooks/hillclimb.md:5`).
- [[ps-playbook-perf-issue]] (mantras), [[ps-benchmark-checklist]], [[ps-principle-explain-the-number]], [[ps-principle-build-the-lever]], [[ps-show-me-your-work]] (ledger), [[ps-playbook-eval]], [[ps-playbook-trace-forensics]].
- [[ao-performance-optimization]]: MEASURE → IDENTIFY → FIX → VERIFY → GUARD, keep/revert, ""Neutral" is a revert" (`skills/performance-optimization/SKILL.md:158`); [[ao-ref-performance-checklist]].

## Related

[[mstack-flow-bug-fix]] · [[mstack-flow-autonomous-run]] · [[Cluster - Performance]]
