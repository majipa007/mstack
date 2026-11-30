---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Runtime forensics
source_path: skills/poteto-mode/playbooks/runtime-forensics.md
upstream_commit: b1fbf4b
lines: 11
phase: debugging
invocation: by-reference
tier: nice
cluster: "[[Cluster - Debugging]]"
converges_into: ["[[mstack-root-cause-analysis]]"]
tags: [skill, playbook, pack/pstack, phase/debugging, tier/nice]
updated: 26/11/2026
---

# Runtime forensics

> Instrument the live process instead of theorising from source: capture a real signal, reduce it to the smoking gun, prove the mechanism by live injection, map it to a source line. No fix.

## What it does

A diagnosis-only recipe for spinning processes, leaks and visual glitches. Hands back to Bug fix or Perf issue once the cause is known.

## When it fires

Read by path when `/poteto-mode` matches the task to "Runtime forensics" in its playbook list (`skills/poteto-mode/SKILL.md:110`): a live process that is spinning, leaking, or glitching (`runtime-forensics.md:5`).

## How it works

1. Capture the live signal via a control skill: CPU profile, heap snapshot, or CDP trace.
2. Reduce to the smoking gun: hot-path function, retainer chain to a GC root, a loop firing without input. Parse large artefacts in a subagent.
3. Prove the mechanism cheaply: inject instrumentation via CDP eval or hot-patch the live code.
4. Map to source: file, symbol, the allocating or scheduling line.
5. Throughput checkpoint: `n/a, read-only forensics`.

## Notable ideas

- "Instrument the live process, don't theorize from source." (`skills/poteto-mode/playbooks/runtime-forensics.md:3`)
- "Prove the mechanism before believing it." (`runtime-forensics.md:7`)
- "The deliverable is a cited diagnosis, not a fix." (`runtime-forensics.md:3`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Covers live CPU/heap/CDP capture that Matt's loop list only touches | JS/Chromium-centric (CDP) |
| Mechanism proof by injection before any fix | Hot-patching live code is risky outside dev; must never target production without human review |
| Subagent parsing protects context | |

## Convergence

**Decision: NICE, a reference file under [[mstack-root-cause-analysis]]** (analysis/06 §5.3).

- Whole recipe becomes `diagnose/references/runtime-forensics.md`, reached when the bug is live and stateful.
- "Prove the mechanism before believing it" reinforces Matt's loop-first gate.
- Org policy: live injection on production processes is a human-review item ([[mstack-always-on]] pause list).

## As an mstack flow

Not a standalone route: the initiator inserts it as an optional **sub-path inside the bug-fix or perf flow** when the problem is live (hang, leak, glitch).

- [x] Capture a live signal (profile, heap snapshot, trace) on a non-production surface → [[mstack-root-cause-analysis]]
- [x] Reduce to the smoking gun in a subagent → [[mstack-root-cause-analysis]]
- [x] Prove the mechanism by live instrumentation → [[mstack-root-cause-analysis]]
- [x] Map to file, symbol, line → [[mstack-root-cause-analysis]]
- [ ] Production process involved: stop for human review → [[mstack-always-on]]
- [x] Hand back to bug-fix or perf path → [[mstack-flow-bug-fix]] / [[mstack-kpi]]

## Related

- Siblings: [[ps-playbook-trace-forensics]] · [[ps-playbook-bug-fix]] · [[ps-playbook-perf-issue]] · [[_pstack]]
- pstack skills: [[ps-principle-guard-the-context-window]] · [[ps-principle-prove-it-works]]
- Cluster: [[Cluster - Debugging]]
- Other packs: [[mp-diagnosing-bugs]] · [[ao-debugging-and-error-recovery]] · [[ao-browser-testing-with-devtools]] · [[ao-observability-and-instrumentation]]
