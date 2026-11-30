---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Autopilot-full
source_path: skills/poteto-mode/playbooks/autopilot-full.md
upstream_commit: b1fbf4b
lines: 25
phase: shipping-ops
invocation: by-reference
tier: drop
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[Dropped]]"]
tags: [skill, playbook, pack/pstack, phase/shipping-ops, tier/drop]
updated: 26/11/2026
---

# Autopilot-full

> A root agent that owns verdicts, never PRs: one owner agent per PR builds to merge in parallel off trunk, a swarm that never wrote the code verifies, and an hourly audit loop catches stuck agents.

## What it does

Runs a queue of PRs end to end without the operator: build, open, prove, babysit, verify, merge. The root only issues verdicts and countersigns gate-loosening changes.

## When it fires

Read by path from `/poteto-mode` when the operator grants an autopilot run over a queue.

## How it works

1. Operator's gates first; items they name as theirs stop at merge-ready. "A request to state the plan is not a go."
2. One owner agent per PR (Cursor cloud agent): build, open PR, prove on the real artefact, babysit, merge after steps 4-5. Push early, keep a decision trail, record each spawned agent's id and stuck-after runtime.
3. Owners run in parallel off trunk, never stacked.
4. Swarm-verify once at the code-ready head; a single verifier for rebases or minor fixes. Block only on a provable problem.
5. Merge only verified code tested on the trunk it lands on. "Green CI alone never authorizes a merge."
6. Root layer: anything that loosens a gate needs a verifier's proof plus the root's countersign. Hourly `/loop` audit judges agents by side effects.
7. Stand down at once on the operator's stop.

## Notable ideas

- "Green CI alone never authorizes a merge." (`skills/poteto-mode/playbooks/autopilot-full.md:17`)
- Gate-loosening needs a countersign "because the owner is the one who wants green" (`autopilot-full.md:20`)
- Judge agents "by its side effects, because status text and summaries can hide a stuck child" (`autopilot-full.md:22`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Verification separation at fleet scale | Too dense to audit for a personal pack (synthesis §4.2 Drop) |
| Countersign rule for anything that loosens a gate | Cursor cloud agents, Origin CLI, `/loop 1h`, `ketchup`, `cursor-team-kit` |
| Side-effect audit instead of trusting status text | Autonomous merges and force-pushes conflict with org human-review policy |
| | Very high token cost |

## Convergence

**Decision: DROP as written ([[Dropped]]).** Salvaged ideas only:

- One owner per PR, independent verifier, patch-id verdict rule → [[mstack-release-check]] and [[mstack-ref-orchestration]].
- "Green CI alone never authorizes a merge" → [[mstack-release-check]].
- Countersign for gate-loosening → [[mstack-quality-bar]] (Osmani: "loosening it should be loud").
- Judge subagents by side effects, not summaries → [[mstack-ref-orchestration]].
- "A request to state the plan is not a go" → [[mstack-start]] (confirmation must be explicit).

## As an mstack flow

**Not offered by the initiator.** If the user later wants a fleet mode, the closest composition is below; every merge step stays user-confirmed.

- [ ] Explicit operator go on a named queue (stating the plan is not a go) → [[mstack-start]]
- [ ] One owner subagent per ticket in its own worktree → [[mstack-herd]] + [[mstack-ref-worker]]
- [ ] Each owner runs the feature flow to a PR → [[mstack-flow-feature]]
- [ ] Independent verification at the code-ready head → [[mstack-release-check]]
- [ ] Gate-loosening changes need proof plus countersign → [[mstack-quality-bar]]
- [ ] User confirms each merge → [[mstack-always-on]]

## Related

- Siblings: [[ps-playbook-autopilot-stack]] · [[ps-playbook-shipping]] · [[ps-playbook-babysit]] · [[ps-playbook-autonomous-run]] · [[_pstack]]
- pstack skills: [[ps-swarm]] · [[ps-show-me-your-work]] · [[ps-ketchup]]
- Cluster: [[Cluster - Implementation]] · [[Cluster - PR and Commit]]
- Other packs: [[mp-implement-spec]] · [[ao-command-build]] · [[ao-ref-orchestration-patterns]] · [[ao-command-ship]]
