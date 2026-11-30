---
type: mstack-target
layer: L3
kind: flow
status: retired
name: flow-multi-phase-plan
planned_path: flows/multi-phase-plan.md
instantiated_by: "[[mstack-start]]"
built_from: ["[[ps-playbook-multi-phase-plan]]", "[[mp-to-tickets]]", "[[mp-to-spec]]", "[[mp-wayfinder]]", "[[mp-grilling]]", "[[ao-planning-and-task-breakdown]]", "[[ao-command-plan]]", "[[ao-deprecation-and-migration]]", "[[ps-principle-outcome-oriented-execution]]"]
cluster: "[[Cluster - Tickets]]"
tags: [mstack, layer/L3, kind/flow, status/retired]
updated: 26/11/2026
---

# flow: multi-phase-plan

> [!warning] Retired 27/11/2026
> Preset flows were replaced by dynamic pipelines: [[mstack-start]] builds each task's steps from its step menu. Kept as reference for the disciplines those steps carry.

> **You own the plan, not the code.** The plan is a checklist an owner runs box by box and the user audits from the evidence. Do not implement.

Legend: `- [x]` default-on · `- [ ]` optional · **(locked)** cannot be unticked. Each step: what → skill · **gate:** exit condition.

## When the initiator picks it

| Signal | Example |
|---|---|
| Work spans several PRs or phases | "migrate auth to Entra ID", "split the monolith module", "move from REST to events" |
| "Plan it, don't build it yet" | Roadmap or estimate requests |
| L variant of [[mstack-flow-feature]] | The feature flow hands planning here, then runs once per PR |
| **Not this flow** | One or two files with an obvious approach: say so and route to the feature flow's S variant |

## Steps

**Frame**
- [x] 1. Write the plan file holding this confirmed checklist → [[mstack-start]] · **gate:** plan file exists
- [x] 2. Size check: 1-2 files and obvious → skip the plan, say so, stop → (this flow) · **gate:** decision stated
- [x] 3. Grill the frontier → [[mstack-deep-dive]] · **gate:** frontier empty; Out of scope line confirmed
- [ ] 4. Spec first if none exists → [[mstack-requirements]] · **gate:** approved spec
- [ ] 5. Multi-session decision map for long efforts → [[mstack-decision-map]] · **gate:** map file written
- [x] 6. Settle open questions by prototype; ask the user only about product or preference calls no run can settle → [[mstack-proof-of-concept]] · **gate:** each open question settled or listed

**Write the plan**
- [x] 7. Plan file opens with: what changes, PR ids in landing order, the dependency graph (which PRs branch from trunk, which wait on which, files each may touch) → [[mstack-task-list]] · **gate:** graph present
- [x] 8. One section per PR: depends on, files, the one change, the visible result, and **unit / live / perf** verification boxes; a live box names a real-surface scenario and pass predicate; a perf box names metric, probe, trunk baseline and failing number → [[mstack-task-list]] + [[mstack-ref-definition-of-done]] · **gate:** every PR has all three boxes defined (`n/a: reason` allowed)
- [ ] 9. Wide refactor or API replacement: expand/contract phases; migrate callers then delete; fenced breakage only inside a phase → [[mstack-principle-subtract-first]], [[mstack-principle-sequence-verifiable-units]] · **gate:** each phase lands green
- [ ] 10. Risk-first ordering and the "and"-in-title split test → [[mstack-task-list]] · **gate:** no ticket title contains two changes
- [x] 11. One local markdown ticket file per PR (`.scratch/<feature>/issues/NN-slug.md`), parent plan and "Blocked by" edges in each file → [[mstack-task-list]] · **gate:** one ticket file per PR
- [x] 12. Mark the review-gated PRs (interaction changes, org-policy items) → [[mstack-ref-security]] · **gate:** list in the plan header

**Hand back**
- [x] 13. **(locked)** Hand back the plan path and stop. Execution starts only on the user's explicit go; hedged is not approved → [[mstack-build]] · **gate:** no code written

## Reply contract

Plan path; PR ids with dependencies and the review-gated set; what stays unproven; the suggested next flow (feature per PR, or autonomous run).

## Built from

- [[ps-playbook-multi-phase-plan]] (base): "Tests alone are not sufficient verification." (`skills/poteto-mode/playbooks/multi-phase-plan.md:8`); unit / live / perf boxes; stop after the plan.
- [[mp-to-tickets]] (vertical slices, blocking edges), [[mp-to-spec]], [[mp-wayfinder]], [[mp-grilling]].
- [[ao-planning-and-task-breakdown]] and [[ao-command-plan]] (never overwrite an incomplete plan, risk-first, split test), [[ao-deprecation-and-migration]] (expand/contract).
- [[ps-principle-outcome-oriented-execution]]: no throwaway compatibility code inside a planned rewrite.

## Open

Task target (Q7): Decided 26/11/2026: mstack is skills-only, no gotodo; default is local markdown, trackers are optional adapters. An adapter chosen in [[mstack-setup]] (GitHub Issues, Azure DevOps Boards) changes only step 11.

## Related

[[mstack-flow-feature]] · [[mstack-flow-autonomous-run]] · [[Cluster - Tickets]] · [[Cluster - Spec]]
