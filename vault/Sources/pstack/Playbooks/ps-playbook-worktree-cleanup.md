---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Worktree and simulator cleanup
source_path: skills/poteto-mode/playbooks/worktree-cleanup.md
upstream_commit: b1fbf4b
lines: 12
phase: shipping-ops
invocation: by-reference
tier: drop
converges_into: ["[[Dropped]]"]
tags: [skill, playbook, pack/pstack, phase/shipping-ops, tier/drop]
updated: 26/11/2026
---

# Worktree and simulator cleanup

> Reclaim disk: audit worktrees with a script, treat its bucket as advice, cross-check pinned chats, pause on uncommitted work, prune the confirmed set, then clear simulators and caches.

## What it does

Housekeeping for machines that accumulate agent worktrees, iOS simulators and editor caches. "The one playbook that deletes user state with no code review to catch a slip."

## When it fires

Read by path when `/poteto-mode` matches the task to "Worktree cleanup" in its playbook list (`skills/poteto-mode/SKILL.md:110`): reclaiming disk from agent worktrees, simulators and caches.

## How it works

1. Record `df -h /`; run `scripts/worktree-audit.sh` (reads paths from `git worktree list`, never hand-typed); background the slow transcript scan.
2. "The bucket is advice, not permission." Pinned and active chats win over the script.
3. Verify usage of doubtful rows by subagents reading transcripts.
4. Pause on irreversible loss: `wip:N` (uncommitted tracked edits) needs a decision; `scratch:N` is safe but named.
5. Prune: `git worktree remove --force`, `rm -rf` leftovers, `git worktree prune`; confirm with `df -h /`.
6. Simulators and caches (`xcrun simctl`, DerivedData, Cursor app support, package caches).

## Notable ideas

- "The bucket is advice, not permission." (`skills/poteto-mode/playbooks/worktree-cleanup.md:4`)
- Paths from `git worktree list`, "never hand-typed" (`worktree-cleanup.md:3`)
- Gates are the review when no code review exists (`worktree-cleanup.md:10`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Script output treated as advice, human set wins | macOS / Xcode / Cursor specific |
| Pause on uncommitted work | `rm -rf` and `--force` on user state; destructive |
| Before/after disk numbers | Reads chat transcripts across sessions (PDPA concern) |

## Convergence

**Decision: DROP ([[Dropped]])**: macOS simulator and Cursor cache steps are explicitly dropped in synthesis §4.2; the rest is housekeeping, not engineering workflow.

- "Tool output is advice, not permission" is already covered by [[mstack-always-on]] (pause for data deletion).
- If worktree sprawl becomes a problem under [[mstack-herd]] / [[mstack-compare-options]], a cleanup step can be added to those skills; note in [[Gaps]] only if it recurs.
- Any deletion step remains a user-confirmed, irreversible action.

## As an mstack flow

**Not offered by the initiator.** If the user asks, the safe composition is:

- [ ] Record disk usage; list worktrees from `git worktree list` → (no skill)
- [ ] Classify: merged, clean, uncommitted, in use → (no skill)
- [ ] User confirms the delete set; uncommitted work shown first → [[mstack-always-on]]
- [ ] Prune confirmed set; report before/after → (no skill)

## Related

- Siblings: [[ps-playbook-pause-safely]] · [[ps-playbook-session-pickup]] · [[_pstack]]
- pstack skills: [[ps-principle-build-the-lever]] · [[ps-principle-encode-lessons-in-structure]] · [[ps-principle-guard-the-context-window]]
- Cluster: none
- Other packs: [[mp-git-guardrails-claude-code]]
