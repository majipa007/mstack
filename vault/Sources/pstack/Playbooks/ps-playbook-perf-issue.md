---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Perf issue
source_path: skills/poteto-mode/playbooks/perf-issue.md
upstream_commit: b1fbf4b
lines: 25
phase: debugging
invocation: by-reference
tier: nice
cluster: "[[Cluster - Performance]]"
converges_into: ["[[mstack-measure]]"]
tags: [skill, playbook, pack/pstack, phase/debugging, tier/nice]
updated: 26/11/2026
---

# Perf issue

> Baseline trace first, then the seven performance mantras cheapest-first, a post-fix trace, and the measurement cited in the PR.

## What it does

A one-off performance fix where every change is tied to a measurement. The lead owns the "measurement story"; a subagent writes the fix.

## When it fires

Read by path when `/poteto-mode` matches the task to "Perf issue" in its playbook list (`skills/poteto-mode/SKILL.md:110`): a one-off performance fix. Sustained improvement goes to Hillclimb (`perf-issue.md:23`).

## How it works

1. Capture a baseline trace via the control skill; vet it (and each later number) with `benchmark-checklist`.
2. Trace the code to ground hypotheses; never claim a ceiling without running. Try the mantras in order: don't do it, don't do it again, do it less, do it later, do it when they're not looking, do it concurrently, do it cheaper. Stop when an earlier one meets the target.
3. Plan from the trace (`architect` if crossing a function boundary), delegate, review the diff, capture a post-fix trace.
4. Parse and compare artifacts (JSON to sqlite, diff). Inconclusive or wrong-surface is flagged.
5. Cite the measurement in the PR.
6. Opening a PR.

Reply: baseline, post-fix, delta, artifact path.

## Notable ideas

- "Tie every fix to a measurement, don't read source instead of measuring." (`skills/poteto-mode/playbooks/perf-issue.md:3`)
- Mantra 1: "Don't do it. Stop work whose result nothing uses rather than cheapening it." (`perf-issue.md:8`)
- "When an earlier mantra meets the target, stop." (`perf-issue.md:16`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Ordered mantras give a cheap-first search order | Assumes trace tooling (CDP, profiles) is wired up |
| Baseline and post-fix are mandatory | Overlaps Hillclimb; the boundary depends on intent, not shape |
| Measurement cited in the PR | No regression guard after the fix (Osmani's GUARD step) |

## Convergence

**Decision: NICE; folded into [[mstack-measure]]. No dedicated flow file in the draft list.**

- The seven mantras (ordered) → [[mstack-measure]] as the hypothesis order.
- Baseline/post-fix/delta reply → [[mstack-measure]] and [[mstack-principle-explain-the-number]].
- Osmani's MEASURE → IDENTIFY → FIX → VERIFY → GUARD adds the missing guard step.
- The initiator composes a "perf fix" path from existing skills; if the user wants it as a named flow file, log it in [[Gaps]] (candidate `mstack-flow-perf-fix`).

## As an mstack flow

Initiator route: **perf fix** (one-off). Cues: "slow", "janky", "takes N seconds", a profile attached. If the user names a target to keep chasing, the initiator proposes [[mstack-flow-hillclimb]] instead.

- [x] Restate the symptom as a number and the target → [[mstack-always-on]]
- [x] Capture and vet a baseline on the real surface → [[mstack-measure]]
- [ ] Existing trace or profile: read it, don't re-run → [[mstack-diagnose]] (trace-forensics reference)
- [ ] Live process: instrument it → [[mstack-diagnose]] (runtime-forensics reference)
- [x] Hypotheses in mantra order, cheapest first → [[mstack-measure]]
- [ ] Fix crosses a function boundary: settle shape → [[mstack-domain-model]]
- [x] Implement the smallest fix → [[mstack-implement]]
- [x] Post-fix measurement and delta, explain the number → [[mstack-principle-explain-the-number]]
- [ ] Add a regression guard (perf budget or test) → [[mstack-constraints]]
- [x] Review the diff → [[mstack-review-diff]]
- [x] PR with baseline, post-fix, delta, artifact path → [[mstack-commit-and-pr]]

## Related

- Siblings: [[ps-playbook-hillclimb]] · [[ps-playbook-runtime-forensics]] · [[ps-playbook-trace-forensics]] · [[ps-playbook-bug-fix]] · [[_pstack]]
- pstack skills: [[ps-benchmark-checklist]] · [[ps-principle-explain-the-number]] · [[ps-architect]]
- Cluster: [[Cluster - Performance]] · [[Cluster - Debugging]]
- Other packs: [[ao-performance-optimization]] · [[ao-command-webperf]] · [[ao-agent-web-performance-auditor]] · [[mp-diagnosing-bugs]]
