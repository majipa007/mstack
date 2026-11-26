---
type: source-reference
author: Addy Osmani
pack: osmani
name: performance-checklist
source_path: references/performance-checklist.md
upstream_commit: e997ac5
lines: 239
phase: testing-verification
invocation: by-reference
tier: nice
cluster: "[[Cluster - Performance]]"
converges_into: ["[[mstack-measure]]"]
tags: [skill, reference, pack/osmani, phase/testing-verification, tier/nice]
updated: 26/11/2026
---

# performance-checklist

> Frontend and backend performance checklist: CWV targets, TTFB diagnosis, query plans, pooling, caching patterns, measurement commands and anti-patterns.

## What it does

The lookup table behind [[ao-performance-optimization]] and [[ao-agent-web-performance-auditor]]. Pure checklist, no workflow.

## When it fires

By reference, when the optimisation loop reaches the IDENTIFY or FIX step, or during a pre-launch performance check.

## How it works

1. CWV targets and TTFB diagnosis.
2. Frontend: images, JavaScript (incl. `scheduler.yield`), CSS, fonts, network, rendering/bfcache.
3. Backend: query plans, index strategy, connection pooling, API, infrastructure.
4. Caching: cache-aside, read-through, write-through, write-behind, negative caching, request coalescing, cache checklist.
5. Measurement commands (INP attribution, Lighthouse CLI, bundle analysis).
6. Anti-pattern table (e.g. "N+1 queries | Linear DB load growth" at `references/performance-checklist.md:226`).

## Notable ideas

- Request coalescing (stampede protection) and negative caching are covered, which most checklists skip.
- Anti-patterns are listed by signature and fix, so they can be matched against measurements.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Broad and current (bfcache, `scheduler.yield`, INP) | JS/React/Postgres examples |
| Backend and caching depth | Generic budgets without calibration |
| | Overlaps the skill's own `optimization-patterns.md` and the persona |

## Convergence

**Decision: NICE, lazy reference behind [[mstack-measure]].** Never loaded until the loop identifies a bottleneck class.

| Part | Goes into |
|---|---|
| Backend: query plans, indexes, pools, caching | [[mstack-measure]] reference file (stack-neutral wording) |
| Anti-pattern signatures | [[mstack-measure]] IDENTIFY step |
| Frontend / CWV sections | Optional web bundle (Q8) |
| Measurement commands | [[mstack-measure]] per-stack appendix ([[Gaps]] G9 for non-JS stacks) |

**Initiator step:** none directly; loaded by [[mstack-measure]] within [[mstack-flow-hillclimb]].

## Related

- Same pack: [[ao-performance-optimization]] · [[ao-agent-web-performance-auditor]] · [[ao-command-webperf]] · [[ao-shipping-and-launch]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Performance]]
- Other packs, same job: [[ps-benchmark-checklist]] · [[ps-playbook-perf-issue]] · [[ps-playbook-hillclimb]]
