---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Autopilot-stack
source_path: skills/poteto-mode/playbooks/autopilot-stack.md
upstream_commit: b1fbf4b
lines: 8
phase: shipping-ops
invocation: by-reference
tier: drop
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[Dropped]]"]
tags: [skill, playbook, pack/pstack, phase/shipping-ops, tier/drop]
updated: 26/11/2026
---

# Autopilot-stack

> Autopilot-full that stops at verified and never merges; PRs stack only when one builds on another, and unchanged `git patch-id` keeps a verdict across restacks.

## What it does

A delta on [[ps-playbook-autopilot-full]]: same owner-per-PR machinery, but hands verified PRs to the operator instead of merging.

## When it fires

Read by path from `/poteto-mode` when the operator wants an autopilot run without merges.

## How it works

1. Replace Autopilot-full step 5: stop when each PR is verified and green at its head; hand to the operator. After handoff nobody pushes without the operator's go. Every loop tick names this file so the no-merge rule is seen.
2. Stack a PR only when it builds on another (the one exception to "never stacked"); rebase onto the parent branch; a restack with unchanged `git patch-id` keeps its verdict.

## Notable ideas

- "Every loop tick prompt names this file, so each tick sees the no-merge rule." (`skills/poteto-mode/playbooks/autopilot-stack.md:5`)
- "a PR whose `git patch-id` the restack leaves unchanged keeps its verdict" (`autopilot-stack.md:6`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Stop-at-verified matches a human-gated merge policy | Only meaningful on top of Autopilot-full |
| Re-naming the rule file in every loop tick prevents drift | Same Cursor coupling and cost |

## Convergence

**Decision: DROP as written ([[Dropped]]).** Salvaged ideas:

- Stop at verified, hand to the user → default behaviour of [[mstack-release-check]] (merge is always user-confirmed under org policy).
- Patch-id verdict reuse on restack → [[mstack-release-check]].
- "Every loop tick re-reads the rule file" → [[mstack-flow-autonomous-run]] (re-read the flow file each wake).

## As an mstack flow

**Not offered by the initiator.** The stop-at-verified behaviour is already the mstack default for any multi-PR run:

- [ ] Run each ticket to a verified, green PR → [[mstack-flow-feature]]
- [ ] Stack only where a PR builds on another → [[mstack-commit]]
- [ ] Restack: keep verdicts only where patch-id is unchanged → [[mstack-release-check]]
- [ ] Hand the verified set to the user; no merge → [[mstack-release-check]]

## Related

- Siblings: [[ps-playbook-autopilot-full]] · [[ps-playbook-shipping]] · [[ps-playbook-autonomous-run]] · [[_pstack]]
- pstack skills: [[ps-swarm]]
- Cluster: [[Cluster - Implementation]] · [[Cluster - PR and Commit]]
- Other packs: [[mp-implement-spec]] · [[ao-command-ship]]
