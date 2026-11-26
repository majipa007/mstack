---
type: source-skill
author: Addy Osmani
pack: osmani
name: performance-optimization
source_path: skills/performance-optimization/SKILL.md
upstream_commit: e997ac5
lines: 267
phase: testing-verification
invocation: model
tier: nice
cluster: "[[Cluster - Performance]]"
converges_into: ["[[mstack-measure]]", "[[mstack-flow-hillclimb]]"]
tags: [skill, pack/osmani, phase/testing-verification, tier/nice]
updated: 26/11/2026
---

# performance-optimization

> A measure-first optimisation loop (MEASURE → IDENTIFY → FIX → VERIFY → GUARD) with a strict keep-or-revert rule and an attempt ledger.

## What it does

Turns performance work into an experiment protocol across frontend, backend, queries and databases. SKILL.md holds the loop; worked code lives in `references/optimization-patterns.md` (250 lines) and the shared [[ao-ref-performance-checklist]].

## When it fires

Model-invoked: "when performance requirements exist, when you suspect performance regressions, when Core Web Vitals or load times need improvement, when N+1 query patterns need fixing, or when profiling reveals bottlenecks" (`skills/performance-optimization/SKILL.md:3`). Explicit exclusion: "Don't optimize before you have evidence of a problem." (`:20`)

## How it works

1. **Measure**: baseline with synthetic (Lighthouse, DevTools) and field data (`web-vitals`, CrUX); a symptom tree picks what to measure first.
2. **Identify** the bottleneck from named signatures (N+1, unbounded fetch, ignored index, pool exhaustion, missing cache, images, re-renders, bundles).
3. **Fix only that bottleneck**, one variable at a time.
4. **Verify (keep or revert)** against a strict table; log every attempt, including reverted ones.
5. **Guard** with a synthetic CI budget plus a field p75 alert.

## Notable ideas

- "**'Neutral' is a revert, not a keep.**" (`skills/performance-optimization/SKILL.md:158`)
- "A 3% gain inside ±5% variance is not a gain; it is a different sample." (`:147`)
- Correctness gates the metric: "Improved, but a test went red | **Revert.** A regression wearing a win's clothing." (`:156`)
- Attempt ledger "so a discarded idea stays discarded" (`:164`).
- `EXPLAIN ANALYZE` literacy and pool sizing: "**Bigger is not faster.**" (`references/optimization-patterns.md:86`)
- Cache keys: every input that changes the response belongs in the key (`references/optimization-patterns.md:238`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Keep/revert table and noise floor transfer to any "did this help?" question | Examples are JS/React/Postgres-heavy |
| Correctness gates the metric, so wins cannot hide regressions | Budget numbers (200KB JS, Lighthouse ≥ 90) have no calibration guidance |
| Ledger records reverted attempts that git history loses | CWV targets repeated in three places (this skill, [[ao-agent-web-performance-auditor]], [[ao-ref-performance-checklist]]) |

## Convergence

**Decision: NICE, grafted into [[mstack-measure]].** Base is pstack's [[ps-benchmark-checklist]] + [[ps-principle-explain-the-number]] + [[ps-playbook-hillclimb]]; this skill supplies the loop and the ledger.

| Part | Goes into |
|---|---|
| MEASURE → IDENTIFY → FIX → VERIFY → GUARD loop | [[mstack-measure]] procedure |
| Keep/revert table, "Neutral is a revert", correctness gates the metric | [[mstack-measure]] decision rule + [[mstack-flow-hillclimb]] |
| Beat the noise (variance vs delta) | [[mstack-principle-explain-the-number]] |
| Attempt ledger (PR or `PERF.md`) | [[mstack-measure]] reply contract |
| "No evidence, no optimisation" | [[mstack-measure]] stays-quiet case (unmeasured "make it fast" routes to [[mstack-diagnose]]) |
| Anti-pattern signatures, `EXPLAIN ANALYZE`, pool and cache rules | Lazy reference behind [[mstack-measure]] (from [[ao-ref-performance-checklist]]) |
| CWV budgets and Lighthouse CI guard | Optional web bundle, pending Q8 |

**Initiator step:** for a task classified as "performance", [[mstack-start]] instantiates [[mstack-flow-hillclimb]] with the baseline step pre-ticked and non-removable without an explicit user override.

## Related

- Same pack: [[ao-agent-web-performance-auditor]] · [[ao-ref-performance-checklist]] · [[ao-command-webperf]] · [[ao-browser-testing-with-devtools]] · [[ao-observability-and-instrumentation]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Performance]]
- Other packs, same job: [[ps-benchmark-checklist]] · [[ps-principle-explain-the-number]] · [[ps-playbook-hillclimb]] · [[ps-playbook-perf-issue]] · [[mp-diagnosing-bugs]]
