---
type: source-skill
author: Lauren Tan
pack: pstack
name: poteto-mode
source_path: skills/poteto-mode/SKILL.md
upstream_commit: b1fbf4b
lines: 110
phase: meta-routing
invocation: user-only
tier: must
cluster: "[[Cluster - Routing]]"
converges_into: ["[[mstack-start]]", "[[mstack-always-on]]", "[[mstack-ref-worker]]", "[[mstack-ref-orchestration]]"]
tags: [skill, pack/pstack, phase/meta-routing, tier/must]
updated: 26/11/2026
---

# poteto-mode

> The pstack hub: one user-typed mode that matches a task to a playbook, copies its steps into the todo list, and pulls in principles and other skills as each step needs them.

## What it does

Turns the agent into a disciplined senior engineer for one task. It holds five things in 110 lines: a trigger-to-action list ("Non-negotiables"), a lazy index of 24 principles, autonomy and subagent rules, a reply style, and a list of 22 playbooks (plain step files in `playbooks/`, not skills). Every spawned agent gets `worker.md` as its first instruction.

## When it fires

User-only (`disable-model-invocation: true`). Typed as `/poteto-mode` (or `/pstack:poteto-mode` in Claude Code). In Cursor it can be made "sticky" as a Custom Mode, otherwise it fades as the chat moves on. Saying "new task" mid-chat re-routes to a fresh playbook.

## How it works

1. Restate the user's goal and the smallest change that meets it, then proceed.
2. Match the task to one of 22 playbooks and open `playbooks/<title>.md`.
3. Copy the playbook's steps into the todo list before doing anything else.
4. Run steps, pulling in routed skills on triggers: function boundary → `architect`, fan-out → `swarm`, bakeoff → `arena`, contested design → `interrogate`, measured number → `benchmark-checklist`.
5. Read the leaf `principle-<x>` skill for any principle applied, and cite it in the reply with the choice it changed.
6. Proceed on reversible work; pause only for irreversible writes.
7. Spawn subagents in the background with `Read <path>/worker.md before anything else.` as line one, file pointers instead of pasted context, and an explicit model per role.
8. No playbook fits, or the work is large, cross-cutting or unattended → route to [[ps-figure-it-out]].
9. Reply in short declarative sentences, each claim with evidence or a label (measured, inferred, guess).

## Notable ideas

- Goal restatement as step zero: "First message → restate the user's goal and the smallest change that meets it, then proceed." (`skills/poteto-mode/SKILL.md:19`)
- Citation makes activation visible: "name each principle that shaped a decision and the specific choice it changed." (`skills/poteto-mode/SKILL.md:15`)
- Rules reach subagents only by pointer: "the first line of its kickoff is `Read <path>/worker.md before anything else.`" (`skills/poteto-mode/SKILL.md:20`)
- Prototype instead of asking: "A fork you could settle by running something → prototype it per `playbooks/prototype.md` instead of asking." (`skills/poteto-mode/SKILL.md:21`)
- Steps become todos: "Copy its steps into the todolist tool first." (`skills/poteto-mode/SKILL.md:108`)
- Anti-sycophancy: "Agreement is not the default, candor over sycophancy." (`skills/poteto-mode/SKILL.md:82`)
- Run the check yourself: "Never hand the human a check you could run." (`skills/poteto-mode/SKILL.md:104`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| One front door keeps the slash menu small and routing explicit | Nothing fires unless you remember to type it |
| Task type → step list is exactly the "pipeline per task" idea | Routing is silent: the user never sees or edits the chosen steps before they run |
| Lazy principle index costs ~15 tokens per rule | Pins model slugs ("Fable 5.2 is an exception") that rot fast |
| `worker.md` solves rule propagation to subagents | Cursor-coupled (Custom Modes, cloud agents, `cursor-team-kit` skills like `/deslop`) |
| Owner line plus fixed Reply shape per playbook | Expensive defaults (xhigh, three-vendor panels) |

## Convergence

**Decision: MUST. Split across four mstack targets. This is the closest ancestor of [[mstack-start]].**

Why: poteto-mode already does "classify the task, pick a step list, put steps in the todo list". What it lacks is the part the user asked for: showing the proposed pipeline as an editable checklist and waiting for the user to add or remove steps before running. mstack keeps the hub mechanism and adds that confirmation step.

| Part of poteto-mode | Goes to |
|---|---|
| Playbook matching + "copy steps into the todo list" | [[mstack-start]]: classify the task, pick a flow, render its steps as checkboxes, let the user add/remove, then write the confirmed steps to the plan file and mirror them into the session todo list |
| Playbook list (22 files) | [[mstack-flow-feature]], [[mstack-flow-bug-fix]], [[mstack-flow-hillclimb]], [[mstack-flow-autonomous-run]], [[mstack-flow-pause-safely]], [[mstack-flow-multi-phase-plan]], [[mstack-flow-visual-parity]]; the rest go to L1/L2 skills or [[Dropped]] (see each `ps-playbook-*` note) |
| "No playbook fits → figure-it-out" | [[mstack-start]] fallback: draft a custom flow, routed to [[mstack-figure-it-out]] for large or unattended work |
| Non-negotiables: restate goal, prototype instead of asking, evidence labels, autonomy and pause list, "No is an acceptable answer" | [[mstack-always-on]] (widened pause list for InCorp_SG) |
| Principles index (when-it-applies lines + leaf files) | [[mstack-always-on]] index pointing at L3 principle files such as [[mstack-principle-prove-it-works]] |
| Cite the principle that changed a decision | [[mstack-always-on]] (one-clause light form) |
| `worker.md` kickoff line | [[mstack-ref-worker]] |
| Subagent defaults (background, pointers, fresh subagent per retry, "You own every subagent's work") | [[mstack-ref-orchestration]]; model slug tables go to [[Dropped]] |
| "Prose → unslop", "Docs/PR → technical-writing" | [[mstack-unslop]], [[mstack-commit-and-pr]] |

## Related

- Same pack: [[ps-poteto-help]] · [[ps-figure-it-out]] · [[ps-architect]] · [[ps-swarm]] · [[ps-arena]] · [[ps-interrogate]] · [[ps-in-your-own-words]] · [[ps-agent-poteto-agent]] · [[ps-playbook-feature]] · [[ps-playbook-bug-fix]] · [[ps-playbook-prototype]] · [[ps-principle-prove-it-works]] · [[_pstack]]
- Cluster: [[Cluster - Routing]]
- Same job elsewhere: [[mp-ask-matt]] (user-only map) · [[ao-using-agent-skills]] (description-routed meta skill) · [[ao-ref-orchestration-patterns]]
