---
type: mstack-target
name: mstack-task-list
aliases: [task-list, tickets, mstack-tickets]
formerly: mstack-tickets
layer: L2
status: built
invocation: user-only
sources: ["[[mp-to-tickets]]", "[[ao-planning-and-task-breakdown]]", "[[ao-command-plan]]", "[[mp-triage]]", "[[ao-deprecation-and-migration]]", "[[ps-playbook-multi-phase-plan]]"]
cluster: "[[Cluster - Tickets]]"
tags: [mstack, layer/L2, status/built, phase/spec-planning]
updated: 27/11/2026
---

# mstack-task-list

> Break a spec into tracer-bullet vertical slices, each sized for one fresh context window, with blocking edges so the open frontier can be worked in parallel. Target: local markdown files in the repo (`.scratch/<feature>/issues/NN-slug.md`); GitHub Issues or Azure DevOps Boards only as optional adapters chosen in [[mstack-setup]].

*Formerly `tickets`. Origin: Matt Pocock's to-tickets, Addy Osmani's planning-and-task-breakdown, Addy Osmani's command-plan, Matt Pocock's triage and others.*

> [!success] Built 27/11/2026
> A close port of `skills/engineering/to-tickets/SKILL.md`, in `skills/task-list/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

A ticket DAG with a frontier is what lets [[mstack-build]] run slices in parallel worktrees. Durable tickets name behaviour and glossary terms, not file paths: "avoid specific file paths or code snippets: they go stale fast" (`MP/skills/engineering/to-tickets/SKILL.md`).

## Typed as / offered when

- Typed: `/mstack:task-list` after [[mstack-requirements]].
- Offered by [[mstack-start]] for L features (same window as grilling and spec).

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-to-tickets]] | Vertical slices; blocking edges; work the frontier; expand-contract for wide refactors; "sized to fit in a single fresh context window" |
| Graft | [[ao-planning-and-task-breakdown]] | "Never overwrite an incomplete plan"; split tests ("and" in the title; >3 acceptance bullets); risk-first order; checkpoint every 2-3 tickets; task-list-target abstraction |
| Merge | [[ao-command-plan]] | Read-only planning entry |
| Graft | [[ps-playbook-multi-phase-plan]] | Per-ticket verification boxes split into unit / live / perf: "Tests alone are not sufficient verification." (the playbook itself becomes [[mstack-flow-multi-phase-plan]]) |
| Graft | [[mp-triage]] | `.out-of-scope/` record for rejected tickets (closest target) |
| Reference | [[ao-deprecation-and-migration]] | Expand / contract, strangler |

## Steps sketch

1. Read the spec and glossary. Refuse to overwrite an open plan; ask instead.
2. Draft vertical slices; apply the split tests; order risk-first.
3. Wire blocking edges in a second pass (ids must exist first).
4. Each ticket: behaviour, acceptance (≤3 bullets), unit / live / perf boxes, blocked-by (a "Blocked by" line or frontmatter field in the ticket file).
5. Wide refactors: expand → migrate in batches sized by blast radius → contract.
6. Publish: one markdown file per ticket under `.scratch/<feature>/issues/NN-slug.md`, parent spec and blocking edges in each file; or through the optional tracker adapter if [[mstack-setup]] chose one.
7. Show the frontier; suggest [[mstack-build]].

## Open questions

1. Q7 task target. Decided 26/11/2026: mstack is skills-only, no gotodo; default is local markdown, trackers are optional adapters.
2. Blocking edges: frontmatter field (`blocked_by: [02, 03]`) or a "Blocked by" line in the body? (Blocking edges are decided to live in the markdown; only the format is open.)
3. One approval covering spec and tickets together (lean) vs two?

## Related

[[Cluster - Tickets]] · [[mstack-requirements]] · [[mstack-build]] · [[mstack-decision-map]] · [[mstack-flow-multi-phase-plan]] · [[mstack-principle-sequence-verifiable-units]]
