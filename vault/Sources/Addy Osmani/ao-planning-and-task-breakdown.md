---
type: source-skill
author: Addy Osmani
pack: osmani
name: planning-and-task-breakdown
source_path: skills/planning-and-task-breakdown/SKILL.md
upstream_commit: e997ac5
lines: 259
phase: spec-planning
invocation: model
tier: nice
cluster: "[[Cluster - Tickets]]"
converges_into: ["[[mstack-task-list]]", "[[mstack-ref-definition-of-done]]"]
tags: [skill, pack/osmani, phase/spec-planning, tier/nice]
updated: 26/11/2026
---

# planning-and-task-breakdown

> Read-only planning that turns a spec into vertically sliced, sized, risk-ordered tasks with checkpoints, written to whatever tracker the project names.

## What it does

Breaks a spec into small, ordered, verifiable tasks with acceptance criteria and checkpoints. Ships a shared `references/shared/definition-of-done.md` (byte-identical copy of the repo-level [[ao-ref-definition-of-done]]).

## When it fires

Model-invoked: a spec needs tasks, a task feels too large, scope needs estimating, or work could run in parallel. Not for single-file changes with obvious scope, or when the spec already contains well-defined tasks. Also behind `/plan` ([[ao-command-plan]]); `/build` invokes it when `tasks/plan.md` is missing ([[ao-command-build]]).

## How it works

1. **Enter plan mode.** Read-only; write no code.
2. **Dependency graph.** Build bottom-up.
3. **Slice vertically.** "User can create an account (schema + API + UI)", not layers.
4. **Write each task:** Description, Acceptance criteria (≤3), Verification, Dependencies, Files likely touched, Estimated scope.
5. **Order and checkpoint.** High-risk first; a human checkpoint every 2-3 tasks.
6. **Size.** XS-M fine, L break down, XL "too large"; split on >2 hours, >3 criteria, two subsystems, or "and" in the title.
7. **Write output** to `tasks/plan.md` plus the **task list target**: `tasks/todo.md`, or the tracker named in CLAUDE.md/AGENTS.md (one item per task; plan keeps the ordered IDs). Never overwrite an incomplete plan.

## Notable ideas

- "You find yourself writing 'and' in the task title (a sign it is two tasks)" (`skills/planning-and-task-breakdown/SKILL.md:141`)
- "**Never overwrite an incomplete plan.**" (`skills/planning-and-task-breakdown/SKILL.md:150`)
- Tracker abstraction: if CLAUDE.md/AGENTS.md designate a tracker, "create one tracker item per task instead of writing `tasks/todo.md`" (`skills/planning-and-task-breakdown/SKILL.md:162`)
- "Context windows are finite. Written plans survive session boundaries and compaction." (`skills/planning-and-task-breakdown/SKILL.md:230`)
- DoD vs acceptance criteria: "A Definition of Done that is renegotiated every sprint is not a Definition of Done." (`skills/planning-and-task-breakdown/references/shared/definition-of-done.md:59`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Task-list-target abstraction fits a local markdown tracker directly | File-count sizing is a crude proxy |
| Never-overwrite rule is safe across sessions | Fixed Foundation / Core / Polish template slightly contradicts vertical slicing |
| "and"-in-title split test; risk-first order | Repeats [[ao-spec-driven-development]] Phases 2-3 |
| Clear DoD vs acceptance-criteria split | No tracer-bullet first task; no blocking-edge frontier for parallel agents |

## Convergence

**Decision:** graft onto Matt's `to-tickets` base (`00-SYNTHESIS.md` §5 row 3).

What goes where:
- **Never-overwrite-incomplete-plan, "and"-in-title split test, risk-first order, task-list-target abstraction** → [[mstack-task-list]]; the task target defaults to local markdown (one `issues/NN-slug.md` file per ticket, parent epic named in frontmatter); optional tracker adapters are configured by [[mstack-setup]].
- **Vertical slicing** → already in [[mstack-task-list]] and [[mstack-principle-sequence-verifiable-units]] (one line, common ground).
- **Checkpoint every 2-3 tasks** → [[mstack-flow-multi-phase-plan]] review points.
- **DoD reference** → [[mstack-ref-definition-of-done]] (single copy; drop the per-skill duplicate).
- **Rejected:** fixed Foundation / Core / Polish phases; file paths in durable tickets (tickets name behaviour; a short-lived executor plan may list paths); file-count sizing as the only measure.

Pipeline role ([[mstack-start]]): "break into tickets" is pre-checked after a spec on multi-slice features, unchecked for single-ticket work; the initiator's own step list is itself a lightweight plan and must respect never-overwrite when a plan file or issue set already exists.

## Related

- Same pack: [[ao-command-plan]] · [[ao-command-build]] · [[ao-spec-driven-development]] · [[ao-ref-definition-of-done]] · [[ao-incremental-implementation]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Tickets]] · [[Cluster - Definition of Done]]
- Same job elsewhere: [[mp-to-tickets]] · [[mp-triage]] · [[mp-wayfinder]] · [[ps-principle-sequence-verifiable-units]] · [[ps-playbook-multi-phase-plan]]
- mstack: [[mstack-task-list]] · [[mstack-ref-definition-of-done]] · [[mstack-flow-multi-phase-plan]] · [[mstack-start]]
