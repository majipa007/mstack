---
type: mstack-target
name: mstack-figure-it-out
layer: L2
status: retired
invocation: user-only
sources: ["[[ps-figure-it-out]]", "[[ps-show-me-your-work]]"]
cluster: "[[Cluster - Implementation]]"
tags: [mstack, layer/L2, status/retired, phase/spec-planning]
updated: 26/11/2026
---

# mstack-figure-it-out

> [!warning] Retired 27/11/2026
> Merged into [[mstack-start]]: building a custom plan for each task is now what `start` does.

> When no flow fits (a large migration, an ambitious change, unattended work), design an auditable custom playbook with a falsifiable done predicate and a rigor level, then run it as a hypothesis-test loop with a decision trail.

## Purpose

The escape hatch for the [[mstack-start]]: if classification finds no matching `mstack-flow-*`, it borrows this skill's Frame and Design phases to build a custom pipeline, which still goes through the checkbox confirm. Typed directly, it runs the whole thing.

## Typed as / offered when

- Typed: `/mstack:figure-it-out <goal>`.
- Offered by [[mstack-start]] when no flow fits, or the task is cross-cutting or unattended.

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[ps-figure-it-out]] | Phase A Frame (falsifiable done, quantified scope, rigor "biased high"); B Design (atomic units, riskiest unknown first, harness and baseline before work); C loop (hypothesis, smallest change, measure, keep or revert); D trail; E verify on the real product |
| Graft | [[ps-show-me-your-work]] | Decision-trail format for Phase D |

Key lines: "Rigor is gates and artifacts, not 'try harder'." and "Inconclusive is not a pass." (`PS/skills/figure-it-out/SKILL.md:40-42`).

## Steps sketch

1. Frame: done as a predicate that can fail; scope in numbers; rigor level.
2. Design: atomic units, riskiest first; build and baseline the harness; [[mstack-glossary]] only for one-way doors; write the phase list. Show it as checkboxes (same UI as the initiator).
3. Loop: hypothesis → smallest change → measure → keep or revert.
4. Keep a decision trail (what was tried, why kept or reverted).
5. Verify on the real product; verdict VERIFIED, NOT VERIFIED or INCONCLUSIVE.
6. Recurring corrections become gates ([[mstack-lessons]]).
7. If the custom playbook proves reusable, offer to save it as a new `mstack-flow-*`.

## Open questions

1. Is this a separate command, or only the initiator's fallback mode?
2. Decision-trail file location and whether it is committed.
3. Cost cap for long runs.

## Related

[[Cluster - Implementation]] · [[Cluster - Routing]] · [[mstack-start]] · [[mstack-flow-autonomous-run]] · [[mstack-flow-multi-phase-plan]] · [[mstack-decision-map]]
