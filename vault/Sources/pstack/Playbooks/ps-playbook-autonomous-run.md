---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Autonomous run
source_path: skills/poteto-mode/playbooks/autonomous-run.md
upstream_commit: b1fbf4b
lines: 13
phase: implementation
invocation: by-reference
tier: nice
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[mstack-flow-autonomous-run]]"]
tags: [skill, playbook, pack/pstack, phase/implementation, tier/nice]
updated: 26/11/2026
---

# Autonomous run

> Define a checkable exit predicate, pick a wake mechanism, then iterate smallest-change-first until the predicate is met, never relaxing it.

## What it does

The contract for unattended or overnight work. The agent owns the exit condition and drives to it without stopping for reversible decisions.

## When it fires

Read by path when `/poteto-mode` matches the task to "Autonomous run" in its playbook list (`skills/poteto-mode/SKILL.md:108-110`). The hub's session overrides ("Don't stop" / "going to bed" / "run until done", `SKILL.md:80`) mean keep going; note the hub also routes large or unattended work with no fitting playbook to `figure-it-out` (`SKILL.md:108`). Not model-invoked.

## How it works

1. State the exit condition as a checkable predicate before iteration 1 (tests green, repro fixed, N PRs merged, pixel-diff zero).
2. Pick the wake mechanism (Cursor `/loop`): event watcher with a long heartbeat fallback, or a fixed heartbeat sized to when re-checking is worthwhile.
3. Each iteration: smallest change the evidence justifies, verify against the predicate, commit if it advanced, discard if not. Sequence verifiable units.
4. Mid-run discoveries that support the goal are yours; out-of-band fixes go in their own PR. Surface only irreversible actions, true product calls, or a real dead end.
5. Checkpoint every iteration in a decision trail (`show-me-your-work`).
6. Stop when the predicate is met. A plateau is not a stop; never relax the predicate.

## Notable ideas

- "State the exit condition as a checkable predicate before the first iteration" (`skills/poteto-mode/playbooks/autonomous-run.md:5`)
- "A plateau is not a stop ... never relax the predicate to declare victory." (`autonomous-run.md:11`)
- "Do not park reversible work for the human" (`autonomous-run.md:9`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Predicate-first makes "done" falsifiable | Wake mechanism is Cursor `/loop`; Claude Code equivalent is the `loop` skill or background tasks |
| Revert-what-didn't-help keeps the branch clean | "Do not ask" conflicts with InCorp_SG human-review items unless the stop list is explicit |
| Side-fixes in separate PRs | Cost is unbounded without a budget line |

## Convergence

**Decision: NICE, kept as L3 flow [[mstack-flow-autonomous-run]].**

- Predicate-first, smallest-change, revert, never-relax → [[mstack-flow-autonomous-run]]; "never relax the predicate" also in [[mstack-constraints]].
- Graft Osmani `/build auto` contract: hedged answers are not approval, never `git add -A`, stop at anything `git revert` cannot undo (via [[mstack-implement]]).
- Pause list widened for InCorp_SG in [[mstack-always-on]]: production credentials, API keys, live firewall/network rules and PDPA items always stop the run for human review.
- Decision trail → per-iteration row in a ledger file in the repo, next to the plan file.
- Wake mechanism rewritten for Claude Code (`/loop`, background tasks); Cursor specifics dropped.

## As an mstack flow

Initiator route: **autonomous / overnight run**. Cues: "keep going until", "going to bed", "don't stop", a target to hit unattended. The initiator must show the stop list in the checkbox prompt so the user confirms what will still pause.

- [x] Restate goal and write the exit predicate (checkable, not a duration) → [[mstack-always-on]]
- [x] Confirm the pause list (irreversible + InCorp_SG items) → [[mstack-always-on]]
- [x] Fresh worktree off trunk → [[mstack-implement]]
- [ ] Spec at a known path, `Source spec:` stamp → [[mstack-spec]]
- [x] Pick wake mechanism (event watcher or heartbeat) → [[mstack-flow-autonomous-run]]
- [x] Loop: smallest change, verify against predicate, commit or revert → [[mstack-implement]] + [[mstack-principle-sequence-verifiable-units]]
- [x] Checkpoint row per iteration (what changed, did the predicate move) → [[mstack-flow-autonomous-run]]
- [ ] Metric target: use the frozen-harness loop → [[mstack-flow-hillclimb]]
- [ ] Parallel independent slices → [[mstack-swarm]]
- [x] Verify final state on the real artefact → [[mstack-principle-prove-it-works]]
- [x] Review the range → [[mstack-review-diff]]
- [ ] PRs for landed work → [[mstack-commit-and-pr]]
- [ ] User needs to stop mid-run → [[mstack-flow-pause-safely]]

## Related

- Siblings: [[ps-playbook-pause-safely]] · [[ps-playbook-hillclimb]] · [[ps-playbook-autopilot-full]] · [[ps-playbook-session-pickup]] · [[_pstack]]
- pstack skills: [[ps-show-me-your-work]] · [[ps-figure-it-out]] · [[ps-principle-never-block-on-the-human]] · [[ps-principle-sequence-verifiable-units]] · [[ps-principle-outcome-oriented-execution]]
- Cluster: [[Cluster - Implementation]]
- Other packs: [[ao-command-build]] · [[ao-constraint-driven-development]] · [[mp-implement-spec]]
