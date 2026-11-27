---
type: source-command
author: Addy Osmani
pack: osmani
name: /plan
source_path: .claude/commands/plan.md
upstream_commit: e997ac5
lines: 19
phase: spec-planning
invocation: user-only
tier: nice
cluster: "[[Cluster - Tickets]]"
converges_into: ["[[mstack-task-list]]"]
tags: [skill, command, pack/osmani, phase/spec-planning, tier/nice]
updated: 26/11/2026
---

# /plan

> User-only entry point to the Plan phase: read-only planning that slices the spec into vertical, verifiable tasks and writes them to `tasks/` or the project's tracker.

## What it does

Thin wrapper over [[ao-planning-and-task-breakdown]]. Reads `SPEC.md` and the relevant code, then produces an ordered task list with acceptance criteria. The Gemini and Antigravity dialects name it `planning` (`.gemini/commands/planning.toml`, `commands/planning.toml`), probably because `/plan` collides with host built-ins.

## When it fires

Only when the user types `/plan` (`disable-model-invocation: true`).

## How it works

1. Enter plan mode: read only, no code changes.
2. Identify the dependency graph between components.
3. Slice vertically (one complete path per task, not horizontal layers).
4. Write tasks with acceptance criteria and verification steps.
5. Add checkpoints between phases.
6. Present the plan for human review.
7. Save to `tasks/plan.md` + `tasks/todo.md`, or one tracker item per task when the project designates a tracker.

## Notable ideas

- Tracker abstraction:
  > If the project's agent rules or the user designate an issue tracker, create one tracker item per task (`.claude/commands/plan.md:17`)
- Plan safety: "never silently overwrite an incomplete plan" (`.claude/commands/plan.md:19`).

## Strengths / Weaknesses

- **Strengths:** short and checkable. The tracker clause maps directly onto a local markdown tracker. The overwrite guard prevents a common silent loss.
- **Weaknesses:** no blocking edges or frontier (compare [[mp-to-tickets]]); no rule about keeping file paths out of durable tickets. Mostly repeats the skill.

## Convergence

**Decision:** graft into [[mstack-task-list]] (base is [[mp-to-tickets]]).

| Part | Goes to |
|---|---|
| Tracker-target abstraction (one item per task, plan keeps an ordered index of IDs) | [[mstack-task-list]], with local markdown as the default target and trackers as optional adapters |
| Never overwrite an incomplete plan | [[mstack-task-list]] |
| Read-only plan mode, checkpoints between phases | [[mstack-task-list]]; checkpoints also become boundaries in [[mstack-flow-multi-phase-plan]] |
| `tasks/plan.md` / `tasks/todo.md` paths | Replaced by `.scratch/<feature>/issues/NN-slug.md` (see `00-SYNTHESIS.md` Q7) |

**Initiator role:** "tickets" is an optional checkbox in [[mstack-flow-feature]]. Default on when the spec has more than one vertical slice; off for a single-slice change, where [[mstack-build]] runs directly.

## Related

- Same pack: [[ao-planning-and-task-breakdown]] · [[ao-spec-driven-development]] · [[ao-command-spec]] · [[ao-command-build]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Tickets]]
- Other packs: [[mp-to-tickets]] · [[mp-wayfinder]] · [[ps-principle-sequence-verifiable-units]] · [[ps-playbook-multi-phase-plan]]
