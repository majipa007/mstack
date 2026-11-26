---
type: source-command
author: Addy Osmani
pack: osmani
name: /build
source_path: .claude/commands/build.md
upstream_commit: e997ac5
lines: 45
phase: implementation
invocation: user-only
tier: must
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[mstack-implement]]", "[[mstack-flow-autonomous-run]]", "[[mstack-start]]"]
tags: [skill, command, pack/osmani, phase/implementation, tier/must]
updated: 26/11/2026
---

# /build

> Two modes: `/build` implements the next pending task test-first and stops; `/build auto` gets one unambiguous approval and runs the whole plan, one commit per task, stopping only at defined blockers.

## What it does

Invokes [[ao-incremental-implementation]] alongside [[ao-test-driven-development]]. `$ARGUMENTS` picks the mode: `auto` (or `all`) is autonomous, anything else is single-task. Autonomous mode "only removes the human stepping *between* tasks", not verification (`.claude/commands/build.md:13`).

## When it fires

Only when the user types `/build` or `/build auto` (`disable-model-invocation: true`).

## How it works

**Default, one task:** read acceptance criteria → load context → failing test (RED) → minimum code (GREEN) → full suite → build → commit → mark complete and **stop**.

**`/build auto`:**

1. **Require a spec** at a known path only: `SPEC.md`, root `SPEC-<change>.md`, `docs/SPEC.md`, or `spec/`. A README does not count; if none exists, stop and send the user to `/spec`.
2. **Clean baseline:** `git status --porcelain`; stop on unrelated dirty work so per-task commits cannot absorb it.
3. **Plan if needed**, stamping `Source spec: <path>` at the top. If an existing plan's stamp does not match, stop and ask.
4. **Single checkpoint:** present the full plan; only an unambiguous yes counts. Commit a generated plan as its own preparatory commit.
5. **Execute in dependency order**, full loop per task, staging only touched files, one commit per task.
6. **Stop and ask** when a test cannot pass, the spec is ambiguous, or a task is high-risk or irreversible (then route to [[ao-doubt-driven-development]]). Re-invoking resumes from the next pending task.
7. Summarise: tasks, tests, commits, anything skipped or flagged.

## Notable ideas

- Hedged approval is not approval:
  > Treat hedged responses ("looks reasonable", "I guess") as **not** approved. (`.claude/commands/build.md:35`)
- Staging discipline: "never `git add -A` blindly — and make one commit per task so any point is a clean rollback" (`.claude/commands/build.md:36`).
- Irreversibility test: "anything you can't undo with `git revert`" (`.claude/commands/build.md:40`).
- Spec provenance: "never silently execute a plan generated from a different spec" (`.claude/commands/build.md:34`).

## Strengths / Weaknesses

- **Strengths:** the cleanest "autonomy with guardrails" contract in the three packs. Every guard is checkable (path list, porcelain check, stamp match, approval wording, stop list). Resumable by design.
- **Weaknesses:** the per-task loop keeps refactor out but still hard-codes "run the build" for every stack. No review step anywhere in the command, between tasks or at the end; review is left to a separate `/review` run. No delegation or review separation (pstack's [[ps-playbook-feature]] makes delegation mandatory). No InCorp_SG-specific stops (production credentials, API keys, live firewall rules, PDPA data).

## Convergence

**Decision:** MUST. The command's **contract** becomes the safety layer of [[mstack-implement]] and [[mstack-flow-autonomous-run]]; pstack supplies the execution discipline (C4 in `analysis/06` §4).

| Part | Goes to |
|---|---|
| Single-task loop (RED → GREEN → suite → commit → mark done → stop) | [[mstack-implement]] one-ticket mode, with "mark done" = tick the step in the plan file |
| Spec at a known path, `Source spec:` stamp, mismatch → stop | [[mstack-implement]] whole-spec mode and [[mstack-flow-autonomous-run]] |
| Clean-baseline porcelain check | [[mstack-flow-autonomous-run]] |
| One commit per task, never `git add -A` | [[mstack-implement]], [[mstack-commit-and-pr]] |
| Stop list (irreversible, ambiguous, cannot pass) widened with the InCorp_SG list | [[mstack-always-on]] pause rule, [[mstack-ref-worker]] |
| Hedged ≠ approved | [[mstack-start]]: a checkbox pipeline is confirmed only by an explicit yes or an edited list, never by "looks fine I guess" |

**Initiator role:** this is the strongest model for the user's "checkbox confirmation" idea. The initiator presents the whole step list once (like step 4), the user ticks or unticks steps, and that single confirmation authorises the run. Re-confirmation is required only at steps on the stop list.

## Related

- Same pack: [[ao-incremental-implementation]] · [[ao-test-driven-development]] · [[ao-doubt-driven-development]] · [[ao-planning-and-task-breakdown]] · [[ao-debugging-and-error-recovery]] · [[ao-command-spec]] · [[ao-command-plan]] · [[ao-command-test]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Implementation]]
- Other packs: [[mp-implement]] · [[mp-implement-spec]] · [[ps-playbook-feature]] · [[ps-playbook-autonomous-run]] · [[ps-swarm]] · [[ps-principle-sequence-verifiable-units]]
