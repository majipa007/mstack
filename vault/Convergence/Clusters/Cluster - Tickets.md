---
type: cluster
name: Tickets
cluster_no: 3
members: ["[[mp-to-tickets]]", "[[ao-planning-and-task-breakdown]]", "[[ao-command-plan]]", "[[ps-playbook-multi-phase-plan]]", "[[mp-wayfinder]]", "[[ao-deprecation-and-migration]]", "[[ps-principle-migrate-callers-then-delete-legacy-apis]]"]
base: "[[mp-to-tickets]]"
target: ["[[mstack-task-list]]", "[[mstack-flow-multi-phase-plan]]"]
tags: [cluster, cluster/tickets, phase/spec-planning]
updated: 26/11/2026
---

# Cluster - Tickets

> Break a spec into independently shippable units with dependency edges. Matt's tracer-bullet DAG is the base; Osmani adds split tests and plan safety; pstack adds per-unit unit/live/perf verification boxes.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-to-tickets]] | 105 lines. Tracer-bullet vertical slices, each sized to one fresh context window, blocking edges, expand-contract for wide refactors |
| Addy Osmani | [[ao-planning-and-task-breakdown]] | 259 lines. Vertical slices, XS-XL size table, dependency graph, checkpoints every 2-3 tasks, "files likely touched" |
| Addy Osmani | [[ao-command-plan]] | 19-line command that invokes the skill above |
| pstack | [[ps-playbook-multi-phase-plan]] | Plan file of PRs, dependency graph, each PR verified by unit + live + perf boxes, hand back and stop |
| Matt Pocock | [[mp-wayfinder]] | Adjacent: maps decisions to make, not deliverables |
| Addy Osmani | [[ao-deprecation-and-migration]] | Adjacent reference: expand/contract, strangler, "Zombie Code" |
| pstack | [[ps-principle-migrate-callers-then-delete-legacy-apis]] | Adjacent principle: migrate every caller and delete the old API in one wave |

## Side-by-side procedure

| Element | [[mp-to-tickets]] | [[ao-planning-and-task-breakdown]] | [[ps-playbook-multi-phase-plan]] |
|---|---|---|---|
| Unit | Tracer-bullet slice, "sized to fit in a single fresh context window" | Vertical slice, XS-XL; "An agent performs best on S and M" | One PR = one change with its own evidence |
| Dependencies | Blocking edges; work the frontier | Dependency graph per task | Which PRs branch independently from trunk |
| Files | "avoid specific file paths or code snippets: they go stale fast" | "Files likely touched" per task | Files each PR may touch |
| Wide refactors | Expand-contract, batches sized by blast radius | Not covered | Not covered |
| Verification | Acceptance-criteria checkboxes | Acceptance (≤3) + Verification + checkpoints | Unit, live and perf boxes all checked |
| Safety | Do not close or modify the parent issue | "Never overwrite an incomplete plan" | Hand back the plan path and stop |
| Skip rule | None | Not for single-file changes | Skip the plan for 1-2 files with an obvious approach |

Quotes:

- "In either form, avoid specific file paths or code snippets: they go stale fast." (`skills/engineering/to-tickets/SKILL.md:105`, Matt)
- "Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked." (`skills/poteto-mode/playbooks/multi-phase-plan.md:8`, pstack)

## Best base

[[mp-to-tickets]]: expand-contract handling, a blocking-edge DAG that enables parallel agents, frontier vocabulary shared with [[mp-grilling]], and one-context-window sizing.

Direct contradiction, file paths in tickets: Matt bans them, Osmani and pstack require them. Resolution: durable tickets name behaviour and modules (glossary terms from [[mstack-glossary]]), not paths. A short-lived executor plan generated at [[mstack-build]] time may list paths, because it is consumed within hours.

## Grafts

| Element | Source | Lands in |
|---|---|---|
| "Never overwrite an incomplete plan", applied to the ticket store | [[ao-planning-and-task-breakdown]] | [[mstack-task-list]] safety rule |
| Split tests: "and" in the title; cannot state acceptance in 3 or fewer bullets | [[ao-planning-and-task-breakdown]] | [[mstack-task-list]] sizing step |
| Risk-first ordering ("High-risk tasks are early (fail fast)") and a checkpoint every 2-3 tickets | [[ao-planning-and-task-breakdown]] | [[mstack-task-list]] ordering step |
| Per-ticket verification boxes: unit / live / perf; "Tests alone are not sufficient verification" | [[ps-playbook-multi-phase-plan]] | [[mstack-task-list]] ticket template |
| Task-list-target abstraction (write to the project's designated tracker) so local markdown is the default target and GitHub Issues or Azure DevOps Boards are optional adapters, replacing Matt's hard dependency on his setup skill | [[ao-planning-and-task-breakdown]] | [[mstack-task-list]] output step; [[mstack-setup]] records the target |
| Skip rule for 1-2 obvious files | [[ps-playbook-multi-phase-plan]] | [[mstack-start]] default (no tickets step) |
| Wide-refactor references | [[ao-deprecation-and-migration]], [[ps-principle-migrate-callers-then-delete-legacy-apis]] | Linked from [[mstack-task-list]]; principle folds into [[mstack-principle-subtract-first]] |
| Multi-PR plan with per-PR boxes and "hand back and stop" | [[ps-playbook-multi-phase-plan]] | [[mstack-flow-multi-phase-plan]] |

## Rejected elements and why

- File paths in durable tickets: stale within days (Matt's reason). Allowed only in the executor plan.
- XS-XL size table as a required field: one-context-window sizing plus the two split tests already bound size.
- Separate `/plan` command: [[mstack-task-list]] is the one entry point; [[mstack-start]] decides whether it runs.

## Converges into

- [[mstack-task-list]] (L2, user-only): Matt base + grafts, writing local markdown issues (`.scratch/<feature>/issues/NN-slug.md`, blocking and parent-child edges as "Blocked by" lines or frontmatter) by default; external trackers only via an optional adapter set in [[mstack-setup]].
- [[mstack-flow-multi-phase-plan]] (L3 flow) for work that spans several PRs.
- [[mp-wayfinder]] stays a separate optional command: [[mstack-decision-map]].
- Gap: no shared artefact contract between spec, tickets and implement across packs. Logged in [[Gaps]] (G7).

Initiator role ([[mstack-start]]): supplies `- [ ] Break into tickets`. Draft default: on when the spec has more than one slice; off for 1-2 files. The initiator's own checklist is a lightweight cousin of this cluster: steps are tickets for the session, tickets are steps for the feature.

## Open questions

1. Q7: task target. Decided 26/11/2026: mstack is skills-only, no gotodo; default is local markdown, trackers are optional adapters.
2. Should each ticket carry its own mini-pipeline (for example "this ticket: tdd, review-diff") chosen by the initiator, or inherit the flow's pipeline?
3. Does a test double count as the second adapter when a ticket proposes a new seam? (See [[Cluster - Architecture]].)

## Related

[[Cluster - Spec]] · [[Cluster - Implementation]] · [[Cluster - Architecture]] · [[Cluster - Routing]] · [[_Matt Pocock]] · [[_Addy Osmani]] · [[_pstack]]
