---
type: cluster
name: Performance
cluster_no: 17
members: ["[[ps-benchmark-checklist]]", "[[ps-principle-explain-the-number]]", "[[ps-playbook-hillclimb]]", "[[ps-playbook-perf-issue]]", "[[ps-playbook-trace-forensics]]", "[[ps-playbook-runtime-forensics]]", "[[ao-performance-optimization]]", "[[ao-ref-performance-checklist]]", "[[ao-agent-web-performance-auditor]]", "[[ao-command-webperf]]", "[[mp-diagnosing-bugs]]"]
base: "[[ps-benchmark-checklist]]"
target: ["[[mstack-kpi]]", "[[mstack-flow-hillclimb]]", "[[mstack-principle-explain-the-number]]", "[[mstack-root-cause-analysis]]"]
tags: [cluster, cluster/performance, phase/testing-verification]
updated: 26/11/2026
---

# Cluster - Performance

> Trust a number only after you can explain it. pstack's measurement vetting (benchmark-checklist, explain-the-number, hillclimb) is the base; Osmani supplies the MEASURE → GUARD loop, the keep/revert ledger and "Neutral is a revert". This is pstack's unique strength and the reason `measure` stays an L1 skill.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| pstack | [[ps-benchmark-checklist]] | 39 lines. Seven questions every reported number must survive ("Why not double?", "Did it even happen?") |
| pstack | [[ps-principle-explain-the-number]] | 14 lines. Write the decision before you run; name the limiter from a profile, not a guess |
| pstack | [[ps-playbook-hillclimb]] | 21 lines. One change, one measurement, keep or revert; stop predicate with a floor on attempts; `decision.tsv` |
| pstack | [[ps-playbook-perf-issue]] | 25 lines. Seven mantras cheapest first ("Don't do it" ... "Do it cheaper") |
| pstack | [[ps-playbook-trace-forensics]] · [[ps-playbook-runtime-forensics]] | Query a trace as data; instrument the live process; deliverable is a cited diagnosis |
| Addy Osmani | [[ao-performance-optimization]] | 267 lines. MEASURE → IDENTIFY → FIX → VERIFY → GUARD; ledger; correctness gates the metric |
| Addy Osmani | [[ao-ref-performance-checklist]] · [[ao-agent-web-performance-auditor]] · [[ao-command-webperf]] | Web-vitals checklist, persona and command; web-only |
| Matt Pocock | [[mp-diagnosing-bugs]] | Perf branch only: baseline measurement, then bisect (full note in [[Cluster - Debugging]]) |

## Side by side

| Element | [[ps-benchmark-checklist]] + [[ps-playbook-hillclimb]] | [[ao-performance-optimization]] | [[mp-diagnosing-bugs]] perf branch |
|---|---|---|---|
| Loop | One change, one measurement, keep or revert | MEASURE → IDENTIFY → FIX → VERIFY → GUARD | Baseline, then bisect |
| Noise | ≥5 runs each side, alternating; median and range | Compare delta to run-to-run variance | Not covered |
| Limiter | "Why not double? Name the limiter" from a profile | Find the actual bottleneck | Profiler / query plan |
| Sanity bounds | Arithmetic limits (10% piece → ≤ ~11% faster); "Did it even happen?" | Correctness gates the metric | n/a |
| Stop rule | Target + floor on attempts; never relax the predicate | Not stated | n/a |
| Neutral result | Revert | "'Neutral' is a revert, not a keep" | n/a |
| Ledger | `decision.tsv` out of tree | Short ledger of discarded ideas | n/a |

Quotes:

- "**Why not double?** Name the limiter." (`skills/benchmark-checklist/SKILL.md:21`, pstack)
- "Removing a piece that takes 10% of the run can make the run at most about 11% faster." (`skills/benchmark-checklist/SKILL.md:23`, pstack)
- "one change, one measurement, keep or revert. Never stack untested changes" (`skills/poteto-mode/playbooks/hillclimb.md:5`, pstack)
- "**"Neutral" is a revert, not a keep.**" (`skills/performance-optimization/SKILL.md:158`, Osmani)
- "**Correctness gates the metric.**" (`skills/performance-optimization/SKILL.md:160`, Osmani)

## Best base

pstack: [[ps-benchmark-checklist]] + [[ps-principle-explain-the-number]] + [[ps-playbook-hillclimb]]. Note the disagreement: analysis 02 picked Osmani's process as base; the synthesis (§5 row 17) and 06 §5.3 pick pstack, because `hillclimb` goes further than Osmani's loop (harness sensitivity proof, attempt floor, plateau pushing). This note follows the synthesis.

## Grafts

| Element | Source | Lands in |
|---|---|---|
| MEASURE → IDENTIFY → FIX → VERIFY → GUARD as the outer frame | [[ao-performance-optimization]] | [[mstack-kpi]] |
| "Neutral is a revert"; correctness gates the metric | [[ao-performance-optimization]] | [[mstack-kpi]] + [[mstack-flow-hillclimb]] |
| Keep/revert ledger merged with `decision.tsv` | [[ao-performance-optimization]] + [[ps-playbook-hillclimb]] | [[mstack-flow-hillclimb]] |
| Seven questions as a required sub-step for every reported number | [[ps-benchmark-checklist]] | [[mstack-kpi]] |
| Write the decision before running; noise floor | [[ps-principle-explain-the-number]] | [[mstack-principle-explain-the-number]] |
| Seven mantras, cheapest first, in IDENTIFY | [[ps-playbook-perf-issue]] | [[mstack-kpi]] |
| Trace-as-dataset and live-process forensics | [[ps-playbook-trace-forensics]] · [[ps-playbook-runtime-forensics]] | References from [[mstack-root-cause-analysis]] and [[mstack-kpi]] |
| "Measure first, fix second" for perf regressions | [[mp-diagnosing-bugs]] | [[mstack-root-cause-analysis]] perf branch, hands off to [[mstack-kpi]] |
| `git add <files>`, never `-A` | [[ps-playbook-hillclimb]] | [[mstack-commit]] |

## Rejected

- Unmeasured "make it fast" inside `measure`: it routes to [[mstack-root-cause-analysis]] first to find a repro.
- Osmani web-only items in core ([[ao-ref-performance-checklist]], [[ao-agent-web-performance-auditor]], [[ao-command-webperf]]): part of the optional web bundle (synthesis Q8), parked in [[Gaps]].
- pstack's per-role model slugs for perf runs: Cursor-specific.

## Converges into

- [[mstack-kpi]] (L1, model-invoked): fires on "X% faster", benchmarks, eval numbers, even when the number is pasted and looks obvious. Stays quiet on unmeasured "make it fast".
- [[mstack-flow-hillclimb]] (L3): the iterative optimisation flow.
- [[mstack-principle-explain-the-number]] (L3).
- [[mstack-root-cause-analysis]]: perf regressions start here.

Initiator role ([[mstack-start]]): a "perf" task type. Regression with a known-good commit → `diagnose (perf branch) → measure → review-diff → commit-and-pr`. Open-ended "make X faster" with a target → [[mstack-flow-hillclimb]], and the checklist asks for the metric, direction, target and attempt floor before step 1.

## Open questions

1. Is a separate perf-issue flow needed, or do bug-fix (regression) and hillclimb (target) cover it?
2. Where does the decision ledger live so retro can read it (out of tree, per pstack)?
3. Include the web bundle (Q8)? Only if InCorp_SG work includes customer-facing web UIs.

## Related

[[Cluster - Debugging]] · [[Cluster - Definition of Done]] · [[Cluster - Simplification]] · [[_Matt Pocock]] · [[_pstack]] · [[_Addy Osmani]]
