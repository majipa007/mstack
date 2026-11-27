---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Trace forensics
source_path: skills/poteto-mode/playbooks/trace-forensics.md
upstream_commit: b1fbf4b
lines: 14
phase: debugging
invocation: by-reference
tier: nice
cluster: "[[Cluster - Debugging]]"
converges_into: ["[[mstack-root-cause-analysis]]", "[[mstack-kpi]]"]
tags: [skill, playbook, pack/pstack, phase/debugging, tier/nice]
updated: 26/11/2026
---

# Trace forensics

> The capture already exists: load it, dump it into sqlite, query to the hot path or retainer chain, map to source, and label it a hypothesis unless a paired capture confirms it.

## What it does

Diagnosis from a fixed artefact (cpuprofile, `.json.gz` trace, heap snapshot, spindump). Read it, don't re-run it. No fix.

## When it fires

Read by path from `/poteto-mode` when the user hands over a trace or profile.

## How it works

1. Identify the format and load it with the right tool; parse large artefacts in a subagent.
2. Transform into a queryable form: sqlite, one row per sample, frame or node.
3. Narrow: frames holding most time and the call tree; for leaks the retainer chain; for spindumps the stuck thread and wait reason.
4. Attribute to source via the artefact's symbols; an unmapped frame is not yet a diagnosis.
5. Paired capture → diff before/after to confirm; otherwise label as "the strongest hypothesis the artifact supports".
6. Hand back a cited diagnosis; route to Bug fix or Perf issue.

## Notable ideas

- "The artifact is a fixed dataset, read it, don't re-run it." (`skills/poteto-mode/playbooks/trace-forensics.md:5`)
- "Reach the queryable shape before you read." (`trace-forensics.md:8`)
- "A frame with no source mapping is not yet a diagnosis." (`trace-forensics.md:10`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Query-the-trace technique has no equivalent in MP or AO | Needs sqlite and parser tooling to hand |
| Honest confidence labelling without a paired capture | Traces may contain customer data; must stay local |
| Generic across trace formats | |

## Convergence

**Decision: NICE, reference file under [[mstack-root-cause-analysis]] and [[mstack-kpi]]** (analysis/06 §5.3).

- Whole recipe → `diagnose/references/trace-forensics.md`, linked from `measure` for perf traces.
- Confidence label aligns with L0 measured / inferred / guess ([[mstack-always-on]]).
- PDPA: production traces or heap snapshots can hold personal data. Keep them local, do not upload to third-party viewers without compliance review.

## As an mstack flow

Not a standalone route: an optional **sub-path inside bug-fix or perf** when the user supplies an artefact.

- [x] Identify format, load with the right tool (subagent for large files) → [[mstack-root-cause-analysis]]
- [x] Dump into a queryable shape (sqlite) → [[mstack-root-cause-analysis]]
- [x] Query to hot path / retainer chain / stuck thread → [[mstack-root-cause-analysis]]
- [x] Map to source; unmapped means not yet diagnosed → [[mstack-root-cause-analysis]]
- [ ] Paired capture: diff before vs after to confirm → [[mstack-kpi]]
- [x] Label confidence (confirmed vs strongest hypothesis) → [[mstack-always-on]]
- [x] Hand back to bug-fix or perf path → [[mstack-flow-bug-fix]] / [[mstack-kpi]]

## Related

- Siblings: [[ps-playbook-runtime-forensics]] · [[ps-playbook-perf-issue]] · [[ps-playbook-hillclimb]] · [[ps-playbook-bug-fix]] · [[_pstack]]
- pstack skills: [[ps-benchmark-checklist]] · [[ps-principle-guard-the-context-window]] · [[ps-principle-explain-the-number]]
- Cluster: [[Cluster - Debugging]] · [[Cluster - Performance]]
- Other packs: [[mp-diagnosing-bugs]] · [[ao-performance-optimization]] · [[ao-debugging-and-error-recovery]]
