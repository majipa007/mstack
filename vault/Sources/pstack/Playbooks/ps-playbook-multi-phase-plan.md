---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Multi-phase or multi-PR plan
source_path: skills/poteto-mode/playbooks/multi-phase-plan.md
upstream_commit: b1fbf4b
lines: 11
phase: spec-planning
invocation: by-reference
tier: nice
cluster: "[[Cluster - Tickets]]"
converges_into: ["[[mstack-flow-multi-phase-plan]]", "[[mstack-task-list]]"]
tags: [skill, playbook, pack/pstack, phase/spec-planning, tier/nice]
updated: 26/11/2026
---

# Multi-phase or multi-PR plan

> The plan is the deliverable: a PR graph with per-PR checkboxes for unit, live and perf verification. Settle questions by prototype first; do not implement.

## What it does

Produces a plan file an owner runs box by box and an operator audits from evidence. pstack's only planning artefact (the pack otherwise rejects planning: "the best spec is code").

## When it fires

Read by path from `/poteto-mode` when the work spans several PRs or phases.

## How it works

1. One or two files with an obvious approach: skip the plan, say so, stop.
2. Settle open questions by prototype; ask the operator only product or preference calls.
3. Write the plan file: what changes, PR ids in landing order, dependency graph (independent vs waiting, files each may touch), then one section per PR with checkboxes for dependencies, files, the one change, the visible result, verification.
4. Tests alone are not verification: each PR needs unit, live and perf boxes. Interaction changes wait for operator review.
5. Hand back the plan path and stop. Execution starts on explicit go.

## Notable ideas

- "The plan is a checklist an owner runs box by box and the operator audits from the evidence." (`skills/poteto-mode/playbooks/multi-phase-plan.md:3`)
- "When the change is one or two files with an obvious approach, skip the plan." (`multi-phase-plan.md:5`)
- "Tests alone are not sufficient verification." (`multi-phase-plan.md:8`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Explicit skip rule for small work | No requirements or spec step |
| Unit / live / perf boxes per PR | PR is the only unit; no ticket DAG with a frontier |
| Prototype-before-plan settles forks cheaply | File-level paths in a durable plan rot (Matt avoids paths) |

## Convergence

**Decision: NICE, L3 flow [[mstack-flow-multi-phase-plan]]; boxes grafted into [[mstack-task-list]].**

- Matt `to-tickets` stays the base (vertical slices, blocking edges, frontier). pstack adds the unit/live/perf boxes per ticket and the skip rule (synthesis cluster 3).
- "Settle by prototype first" → [[mstack-proof-of-concept]]; supports synthesis Q4 lean (keep Matt's chain, allow prototype-first, skip for 1-2 files).
- Task target is local markdown issue files in the repo (e.g. `.scratch/<feature>/issues/NN-slug.md`), one per PR, with parent and blocking edges in frontmatter or "Blocked by" lines; external trackers are optional adapters chosen in [[mstack-setup]] (synthesis Q7, decided 26/11/2026).

## As an mstack flow

Initiator route: **large / multi-PR change**. Cues: "migration", "across services", "several PRs", an epic. The initiator first checks the skip rule and offers [[mstack-flow-feature]] instead when the change is small.

- [x] Restate goal; apply the skip rule (1-2 obvious files → stop) → [[mstack-always-on]]
- [ ] Grill the frontier of open questions → [[mstack-deep-dive]]
- [ ] Glossary and ADRs for new terms or one-way doors → [[mstack-grill-docs]]
- [x] Settle runnable questions by prototype → [[mstack-proof-of-concept]]
- [x] Spec with boundaries and out-of-scope → [[mstack-requirements]]
- [ ] Map the unknowns as decisions first → [[mstack-decision-map]]
- [x] Ticket DAG: vertical slices, blocking edges, unit/live/perf boxes, one markdown issue file per ticket → [[mstack-task-list]]
- [ ] Contested plan: adversarial review against real runs only → [[mstack-stress-test]]
- [x] Hand back the plan path; wait for explicit go → [[mstack-flow-multi-phase-plan]]
- [ ] On go: run each ticket through the feature flow → [[mstack-build]]

## Related

- Siblings: [[ps-playbook-feature]] · [[ps-playbook-prototype]] · [[ps-playbook-shipping]] · [[_pstack]]
- pstack skills: [[ps-figure-it-out]] · [[ps-principle-sequence-verifiable-units]] · [[ps-sharpen]]
- Cluster: [[Cluster - Tickets]] · [[Cluster - Spec]]
- Other packs: [[mp-to-tickets]] · [[mp-to-spec]] · [[mp-wayfinder]] · [[ao-planning-and-task-breakdown]] · [[ao-command-plan]]
