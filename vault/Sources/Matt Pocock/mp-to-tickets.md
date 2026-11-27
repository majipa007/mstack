---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: to-tickets
source_path: skills/engineering/to-tickets/SKILL.md
upstream_commit: 6f7f783
lines: 105
phase: spec-planning
invocation: user-only
tier: must
cluster: "[[Cluster - Tickets]]"
converges_into: ["[[mstack-task-list]]"]
tags: [skill, pack/mattpocock, phase/spec-planning, tier/must]
updated: 26/11/2026
---

# to-tickets

> Splits a plan, spec or conversation into tracer-bullet vertical slices with explicit blocking edges, each sized to one fresh context window, and publishes them to a tracker.

## What it does

Produces a ticket DAG, not a flat list. Any ticket whose blockers are done is on the **frontier** and can be worked, including by parallel agents (`/implement-spec` consumes this graph).

## When it fires

User-only. Normally right after `/to-spec`, in the same context window.

## How it works

1. Gather context; fetch the referenced spec or issue in full.
2. Optionally explore the codebase; look for prefactoring first.
3. Draft vertical slices: each cuts through every layer, is demoable on its own, fits one fresh context window; prefactoring first.
4. Give each ticket its blocking edges. Wide refactors use **expand-contract** instead of slices.
5. Quiz the user: granularity, edges, merge/split. Iterate until approved.
6. Publish: local `.scratch/<feature>/issues/<NN>-<slug>.md` (blockers first) or one tracker issue per ticket with native blocking links, labelled `ready-for-agent`.

## Notable ideas

- "Make the change easy, then make the easy change." (`skills/engineering/to-tickets/SKILL.md:23`)
- "Each slice is sized to fit in a single fresh context window" (`skills/engineering/to-tickets/SKILL.md:33`)
- Expand-contract: "First expand: add the new form beside the old so nothing breaks." (`skills/engineering/to-tickets/SKILL.md:40`)
- "Do NOT close or modify any parent issue." (`skills/engineering/to-tickets/SKILL.md:67`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Explicit DAG + frontier enables parallel agents | No prioritisation beyond edges; no risk-first order |
| Expand-contract as a named exception to slicing | Acceptance criteria are free-form (testable rule lives in triage's AGENT-BRIEF) |
| One-context-window sizing | Local tracker has no status updates once worked |
| Durable tickets name behaviour, not paths | Hard dependency on `/setup-matt-pocock-skills` |

## Convergence

**Decision:** MUST, as the base of [[mstack-task-list]].

**Why:** Best base in [[Cluster - Tickets]]. The blocking-edge DAG, expand-contract and window sizing are unique; Osmani and pstack add safety and verification rules.

**What goes where (into [[mstack-task-list]]):**

| Kept from to-tickets | Grafted from others |
|---|---|
| Vertical slices, prefactor first, one-window sizing | Osmani "and"-in-title split test; "≤3 acceptance bullets" split test |
| Blocking edges + frontier | Osmani risk-first ordering and a checkpoint every 2-3 tickets |
| Expand-contract for wide refactors | pstack per-ticket unit / live / perf verification boxes |
| Quiz-until-approved | Osmani "never overwrite an incomplete plan" |
| Behaviour, not paths, in durable tickets | triage AGENT-BRIEF acceptance-criteria rules (see [[mp-triage]]) |
| | Osmani task-list-target abstraction → **local markdown** as default target (`.scratch/<feature>/issues/NN-slug.md`, parent spec and "Blocked by" lines in the file); GitHub Issues / Azure DevOps Boards as optional adapters from [[mstack-setup]] |

**Paths conflict:** durable tickets name behaviour and glossary terms; a short-lived executor plan made at [[mstack-build]] time may list paths.

**Pipeline role:** [[mstack-start]] adds "Tickets" after "Spec" in [[mstack-flow-feature]]; [[mstack-flow-multi-phase-plan]] reuses the same DAG rules.

## Related

- Same pack: [[mp-to-spec]] · [[mp-triage]] · [[mp-wayfinder]] · [[mp-implement]] · [[mp-implement-spec]] · [[mp-ask-matt]]
- Cluster: [[Cluster - Tickets]]
- Same job elsewhere: [[ao-planning-and-task-breakdown]] · [[ao-command-plan]] · [[ps-playbook-multi-phase-plan]] · [[ao-deprecation-and-migration]] · [[ps-principle-sequence-verifiable-units]] · [[ps-principle-migrate-callers-then-delete-legacy-apis]]
- Pack overview: [[_Matt Pocock]]
