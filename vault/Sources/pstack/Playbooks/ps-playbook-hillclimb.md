---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Hillclimb
source_path: skills/poteto-mode/playbooks/hillclimb.md
upstream_commit: b1fbf4b
lines: 21
phase: testing-verification
invocation: by-reference
tier: must
cluster: "[[Cluster - Performance]]"
converges_into: ["[[mstack-flow-hillclimb]]", "[[mstack-measure]]"]
tags: [skill, playbook, pack/pstack, phase/testing-verification, tier/must]
updated: 26/11/2026
---

# Hillclimb

> One change, one measurement, keep or revert: an iterative loop against a frozen, sensitivity-proven harness with a stop predicate that has an attempt floor.

## What it does

Sustained improvement of one measurable thing (latency, size, pass rate) against a target. The lead owns the metric and experiment integrity; subagents make the attempts. A one-off fix belongs to Bug fix or Perf issue.

## When it fires

Read by path when `/poteto-mode` matches the task to "Hillclimb" in its playbook list (`skills/poteto-mode/SKILL.md:110`): "sustained, iterative improvement of one measurable thing against a target" (`hillclimb.md:3`). Also pointed to from Perf issue (`perf-issue.md:23`). Not model-invoked.

## How it works

1. Ground workload and architecture; pick a case that reproduces the complaint. Fix one metric, its direction, and a stop predicate pairing a target with a floor on attempts.
2. Build the harness, prove its sensitivity on contrasting workloads, vet it with `benchmark-checklist`, then freeze it. Record baseline and a green regression gate.
3. Open `decision.tsv` (id, hypothesis, change, before, after, delta, tests, verdict, note), gitignored.
4. Ground each hypothesis in a named mechanism; for perf, order by the seven mantras.
5. Loop: subagent makes one change, measure with the frozen harness, accept only past noise with gate green, else revert in full. One commit per accepted fix, `git add <files>`, never `-A`.
6. Push past the first plateau (pivot category, combine near-misses, try something radical). Correctness and simplicity outrank the number.
7. Stop on predicate, or when remaining ideas are marginal. Never relax the predicate.
8. Opening a PR with accepted commits in landing order.

## Notable ideas

- "one change, one measurement, keep or revert. Never stack untested changes" (`skills/poteto-mode/playbooks/hillclimb.md:5`)
- Stop predicate "pairs a target with a floor on attempts so a lucky early win can't end the run" (`hillclimb.md:7`)
- "If no case reproduces it, fix the repro instead of hillclimbing." (`hillclimb.md:7`)
- "Don't relax the predicate to meet it" (`hillclimb.md:18`): anti-reward-hacking, same theme as Osmani's constraint guard.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Most complete iterative optimisation loop in any pack (analysis/06 §5.3) | Heavy for a single quick win |
| Harness sensitivity proof before freezing | Model slug defaults; Cursor wake mechanism for unattended runs |
| Ledger read before each attempt prevents repeats | Parallel hypotheses need worktree isolation the user must have set up |
| Revert-on-neutral and attempt floor stop gaming | |

## Convergence

**Decision: MUST as an L3 flow ([[mstack-flow-hillclimb]]), used by [[mstack-measure]].**

- Steps 1-2 (metric, harness sensitivity, freeze, baseline) → [[mstack-measure]] together with pstack `benchmark-checklist` and [[mstack-principle-explain-the-number]].
- Step 3 ledger merges with Osmani's keep/revert table and "Neutral is a revert" → [[mstack-measure]].
- Steps 5-7 loop and stop rules → [[mstack-flow-hillclimb]]; "never relax the predicate" also lands in [[mstack-constraints]] and [[mstack-always-on]].
- `git add <files>`, never `-A` → [[mstack-commit-and-pr]].
- Unattended variant borrows only the wake mechanism from [[mstack-flow-autonomous-run]].

## As an mstack flow

Initiator route: **optimise a metric** (iterative). Cues: "keep improving", "get X under N ms", "raise pass rate", eval score, bundle size. If the user wants a single fix, the initiator proposes the [[ps-playbook-perf-issue]] path instead.

- [x] Restate metric, direction, target and attempt floor; agree the stop predicate → [[mstack-always-on]]
- [x] Ground workload; pick a case that reproduces the complaint → [[mstack-measure]]
- [x] Build harness, prove sensitivity, vet it, freeze it → [[mstack-measure]]
- [x] Record baseline and green regression gate → [[mstack-measure]]
- [x] Open the decision ledger (out of tree) → [[mstack-measure]]
- [x] Loop: one hypothesis, one change, measure, keep or revert, log the row → [[mstack-flow-hillclimb]]
- [ ] Fan independent hypotheses to parallel worktrees → [[mstack-swarm]]
- [ ] Unattended run: wake mechanism and checkpoints → [[mstack-flow-autonomous-run]]
- [x] Push past the first plateau before stopping → [[mstack-flow-hillclimb]]
- [x] Explain the final number (why not double? name the limiter) → [[mstack-principle-explain-the-number]]
- [x] Review accepted commits → [[mstack-review-diff]]
- [x] PR with accepted commits in landing order and the ledger path → [[mstack-commit-and-pr]]

## Related

- Siblings: [[ps-playbook-perf-issue]] · [[ps-playbook-autonomous-run]] · [[ps-playbook-trace-forensics]] · [[ps-playbook-eval]] · [[_pstack]]
- pstack skills: [[ps-benchmark-checklist]] · [[ps-show-me-your-work]] · [[ps-principle-explain-the-number]] · [[ps-principle-build-the-lever]] · [[ps-principle-prove-it-works]]
- Cluster: [[Cluster - Performance]]
- Other packs: [[ao-performance-optimization]] · [[ao-constraint-driven-development]] · [[ao-ref-performance-checklist]] · [[mp-diagnosing-bugs]]
