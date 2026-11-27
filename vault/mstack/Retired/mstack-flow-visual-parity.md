---
type: mstack-target
layer: L3
kind: flow
status: retired
name: flow-visual-parity
planned_path: flows/visual-parity.md
instantiated_by: "[[mstack-start]]"
optional: true
built_from: ["[[ps-playbook-visual-parity]]", "[[ao-browser-testing-with-devtools]]", "[[ao-frontend-ui-engineering]]", "[[ao-constraint-driven-development]]"]
cluster: "[[Cluster - Prototype]]"
tags: [mstack, layer/L3, kind/flow, status/retired, optional]
updated: 26/11/2026
---

# flow: visual-parity

> [!warning] Retired 27/11/2026
> Preset flows were replaced by dynamic pipelines: [[mstack-start]] builds each task's steps from its step menu. Kept as reference for the disciplines those steps carry.

> **You own pixel-exact equivalence. The baseline is the spec, and you do not touch it.** Equivalence is proved by image diff, not by eye.

Optional flow: ship only if you do frontend work (Q8, optional web bundle).

Legend: `- [x]` default-on · `- [ ]` optional · **(locked)** cannot be unticked. Each step: what → skill · **gate:** exit condition.

## When the initiator picks it

"Migrate these components to the new design system / framework, nothing should look different", "port the page from X to Y", "upgrade the UI library". Also a sub-step of [[mstack-flow-feature]] (UI variant) when existing screens must not change. Not for new UI design (→ [[mstack-proof-of-concept]]).

## Steps

- [x] 1. Write or pick up the plan file holding this confirmed checklist → [[mstack-start]] · **gate:** plan file exists
- [x] 2. Build the baseline first: a visual regression harness that screenshots the current component across its states (and the target, when matching two implementations) → (this flow) · **gate:** baseline images committed; no baseline, no parity claim
- [x] 3. **(locked)** Anti-shortcut clauses, stated and held: no harness modifications, no baseline tampering, no component restructuring to make a diff pass → [[mstack-quality-bar]] · **gate:** clauses written in the plan
- [x] 4. Shared primitives migrate first, as a blocking phase → [[mstack-principle-sequence-verifiable-units]] · **gate:** primitives at zero diff
- [x] 5. Migrate one component at a time → [[mstack-build]] · **gate:** one component per unit
- [ ] 6. Parallelise across worktrees, one owner per component → [[mstack-principle-separate-before-serializing]] / [[mstack-herd]] · **gate:** no shared writes
- [x] 7. Image diff each component against its baseline on the matching surface; a nonzero diff is a fail; investigate the pixel delta and loop until zero → [[mstack-principle-prove-it-works]] · **gate:** diff is zero
- [ ] 8. The baseline itself looks wrong → stop and ask; never edit it → (planning ask) · **gate:** user decision recorded
- [x] 9. Review the diff → [[mstack-review]] · **gate:** findings fixed
- [x] 10. Definition of Done → [[mstack-ref-definition-of-done]]
- [x] 11. PR per component or per safe batch → [[mstack-commit]] · **gate:** diff results in Verification

## Reply contract

Components migrated; the diff result for each; the baseline harness location; what is left.

## Built from

- [[ps-playbook-visual-parity]] (base): "No baseline, no parity claim." (`skills/poteto-mode/playbooks/visual-parity.md:5`); anti-shortcut clauses (`:6`).
- [[ao-browser-testing-with-devtools]]: screenshot-based verification, which lacks a zero-diff gate (dropped by default with the web bundle; see [[Dropped]]).
- [[ao-frontend-ui-engineering]]: component conventions (web bundle, dropped by default).
- [[ao-constraint-driven-development]]: the bar-lowering guard behind step 3.

## Related

[[mstack-flow-feature]] · [[mstack-proof-of-concept]] · [[Cluster - Prototype]]
