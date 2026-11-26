---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-explain-the-number
source_path: skills/principle-explain-the-number/SKILL.md
upstream_commit: b1fbf4b
lines: 14
phase: testing-verification
invocation: by-reference
tier: must
cluster: "[[Cluster - Performance]]"
converges_into: ["[[mstack-principle-explain-the-number]]", "[[mstack-measure]]", "[[mstack-flow-hillclimb]]"]
tags: [skill, principle, pack/pstack, phase/testing-verification, tier/must]
updated: 26/11/2026
---

# principle-explain-the-number

> Before trusting, reporting or acting on a measured number, name what limits it and rule out that it measured something else.

## What it does

Stops reported speedups or eval wins that are really noise, cached or skipped work, code that never ran, or an untuned baseline. Applies equally to benchmarks and eval results.

## When it fires

Never from its description (`disable-model-invocation: true`). Verification group of the index in `skills/poteto-mode/SKILL.md:63`, plus the poteto-mode non-negotiable routing any measured number to `benchmark-checklist`. Trigger: before you measure, and before you trust, report or act on a number.

## How it works

1. Write the decision before you run: the result that would change it, and the noise floor. Stop when spread exceeds the effect.
2. Ask "why not double?": name the limiting resource from a profile or counters taken during a run.
3. List what else the number could be measuring (errors, cached work, code that never ran, untuned side, noise) and rule each out with evidence.
4. Keep run count, spread and limiter with the number.
5. Performance → run `benchmark-checklist`. Evals → did every run do the task; does the gap hold across trials and models?

## Notable ideas

- "A guess from reading the code is not a limiter." (`skills/principle-explain-the-number/SKILL.md:10`)
- "Keep the run count, the spread, and the limiter with the number." (`skills/principle-explain-the-number/SKILL.md:12`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| "Why not double?" limiter probe; pre-registered decision | Procedure delegated to `benchmark-checklist` (outside this leaf) |
| Treats eval numbers with benchmark rigour; no other pack has this | |

## Convergence

**Decision:** adopt (MUST, `00-SYNTHESIS.md` §4.2 via the benchmark-checklist row) and make it the spine of `measure`.

What goes where:
- **Full rule** → [[mstack-principle-explain-the-number]] (L3).
- **Procedure** → [[mstack-measure]] (L1): pstack `benchmark-checklist` + this principle + Osmani MEASURE → IDENTIFY → FIX → VERIFY → GUARD, keep/revert ledger, "Neutral is a revert" (`00-SYNTHESIS.md` §5 row 17).
- **Loop** → [[mstack-flow-hillclimb]] (each iteration reports run count, spread, limiter).
- **Eval clause** → also used when re-measuring mstack trigger fire rates (`00-SYNTHESIS.md` §7.2 item 4).

Pipeline role ([[mstack-start]]): for a "performance" task type the initiator proposes measure → hillclimb; any step that reports a number inherits this gate.

## Related

- Same pack: [[ps-benchmark-checklist]] · [[ps-playbook-hillclimb]] · [[ps-playbook-perf-issue]] · [[ps-principle-prove-it-works]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Performance]]
- Same job elsewhere: [[ao-performance-optimization]] · [[ao-ref-performance-checklist]] · [[mp-diagnosing-bugs]]
- mstack: [[mstack-principle-explain-the-number]] · [[mstack-measure]] · [[mstack-flow-hillclimb]]
