---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Shipping
source_path: skills/poteto-mode/playbooks/shipping.md
upstream_commit: b1fbf4b
lines: 12
phase: shipping-ops
invocation: by-reference
tier: nice
cluster: "[[Cluster - PR and Commit]]"
converges_into: ["[[mstack-release-check]]"]
tags: [skill, playbook, pack/pstack, phase/shipping-ops, tier/nice]
updated: 26/11/2026
---

# Shipping

> Verify each PR with an agent that did not write it, land only the contiguous verified run from the bottom of the stack, re-check verdicts by `git patch-id`, read the PR back after merge.

## What it does

Lands a stack of PRs safely. The agent owns what lands and keeps its hands off the stack while it lands.

## When it fires

Read by path from `/poteto-mode`: "Landing a green stack → the **Shipping** playbook" (`skills/poteto-mode/SKILL.md:27`). Its patch-id rule is also reused by Autopilot-full (`autopilot-full.md:5`).

## How it works

1. Resolve the forge (`gh` default). One independent verifier per PR runs the change as a user would and posts `PASS`, `PASS+NOTES` or `FAIL`. Green CI and bot approvals are not verdicts.
2. Land only the contiguous verified run from the lowest unmerged PR; stop at the first unverified one (the ceiling).
3. Re-check verdicts: compare `git patch-id` at the verdict SHA with the head; differences only in tests/docs/lint may keep a lane's result.
4. Land bottom-up, one PR at a time; read the PR back (merged, base is trunk). Arm auto-merge only where the verdict covers the head. Retarget the next PR, push with `--force-with-lease`.
5. Leave the stack alone while it lands; investigate stalls before changing anything.
6. Stop at the ceiling; extending needs new verdicts.

## Notable ideas

- "Only a verdict from an agent that did not write the code counts" (`skills/poteto-mode/playbooks/shipping.md:5`)
- "A verdict covers a patch" and `git patch-id` decides whether it survives a rebase (`shipping.md:7`)
- Read the PR back "because a merge command can report success when a merge queue only queued the PR" (`shipping.md:8`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Author never issues the verdict | Assumes stacked PRs; most solo work is one PR |
| Patch-id rule is a precise, checkable reuse test | Cursor cloud-agent verifiers and Origin CLI branches |
| Read-back catches queued-not-merged | Merges and force-pushes are irreversible: needs explicit human go |
| | No rollout, rollback or monitoring (Osmani owns that) |

## Convergence

**Decision: NICE; principles grafted into [[mstack-release-check]]** (Osmani `/ship` + `shipping-and-launch` is the base for ship/ops).

- Independent verifier and `PASS / PASS+NOTES / FAIL` vocabulary → [[mstack-release-check]] and [[mstack-ref-orchestration]].
- Patch-id verdict reuse and "read the PR back" → [[mstack-release-check]].
- Contiguous-run landing kept as an optional stacked-PR section only.
- Merge, force-push and deploy always pause for the user ([[mstack-always-on]]); production deploys and anything touching production credentials need human review (org policy).

## As an mstack flow

Initiator route: **ship / release**. Cues: "ship it", "merge and deploy", "release". The initiator adds Osmani's rollout steps by default and the stack steps only when PRs are stacked.

- [x] Restate what ships and the rollback plan → [[mstack-release-check]]
- [x] Independent verifier (did not write the code) runs it as a user would → [[mstack-release-check]]
- [ ] Security pass → built-in security-review + [[mstack-ref-security]] ([[Delegated to Built-ins]])
- [x] Definition of Done check → [[mstack-ref-definition-of-done]]
- [ ] Stacked PRs: land contiguous verified run bottom-up; patch-id check after rebase → [[mstack-release-check]]
- [x] User confirms merge / deploy (irreversible) → [[mstack-always-on]]
- [x] Merge and read the PR back (merged, base trunk) → [[mstack-release-check]]
- [ ] Rollout with numeric rollback triggers and monitoring → [[mstack-release-check]]
- [x] Tick the ship step in the plan file → [[mstack-start]]
- [ ] Post-ship retro → [[mstack-lessons]]

## Related

- Siblings: [[ps-playbook-babysit]] · [[ps-playbook-opening-a-pr]] · [[ps-playbook-autopilot-full]] · [[ps-playbook-autopilot-stack]] · [[_pstack]]
- pstack skills: [[ps-swarm]] · [[ps-blast-radius]] · [[ps-create-verification-skill]]
- Cluster: [[Cluster - PR and Commit]] · [[Cluster - Definition of Done]]
- Other packs: [[ao-shipping-and-launch]] · [[ao-command-ship]] · [[ao-ci-cd-and-automation]] · [[mp-pr]]
