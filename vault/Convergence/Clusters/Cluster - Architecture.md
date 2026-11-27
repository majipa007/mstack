---
type: cluster
name: Architecture
cluster_no: 4
members: ["[[mp-codebase-design]]", "[[mp-improve-codebase-architecture]]", "[[ps-architect]]", "[[ps-arena]]", "[[ao-api-and-interface-design]]", "[[ps-principle-model-the-domain]]", "[[ps-principle-boundary-discipline]]", "[[ps-principle-type-system-discipline]]", "[[ps-principle-foundational-thinking]]", "[[ps-principle-make-operations-idempotent]]", "[[ps-principle-minimize-reader-load]]"]
base: "[[mp-codebase-design]]"
target: ["[[mstack-glossary]]", "[[mstack-compare-options]]", "[[mstack-principle-data-shape-and-boundaries]]", "[[mstack-ref-idempotency]]"]
tags: [cluster, cluster/architecture, phase/design]
updated: 26/11/2026
---

# Cluster - Architecture

> Decide module shape and interfaces before code. Matt's deep-module vocabulary is the base; pstack supplies the tie-breakers and a "build several, graft one" bake-off; Osmani's API design stays a reference.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-codebase-design]] | 114 lines + `DEEPENING.md` + `DESIGN-IT-TWICE.md`. Deep modules, deletion test, two-adapter rule, 3+ radically different designs by subagents |
| Matt Pocock | [[mp-improve-codebase-architecture]] | 71 lines, user-only. Scan for deepening opportunities, HTML report, grill the one you pick |
| pstack | [[ps-architect]] | 11 lines. Trace systems, sketch two shapes, pick by three criteria |
| pstack | [[ps-arena]] | 48 lines, user-only. N runners build candidates, hidden rubric, pick a base, graft one or two parts per loser |
| Addy Osmani | [[ao-api-and-interface-design]] | 369 lines. Contract first, Hyrum's Law, addition over modification, idempotency |
| pstack | [[ps-principle-model-the-domain]] | Name the structure (state machine, table, typed model) before logic |
| pstack | [[ps-principle-boundary-discipline]] | Validate at the boundary, trust inside |
| pstack | [[ps-principle-type-system-discipline]] | Make invalid states unrepresentable |
| pstack | [[ps-principle-foundational-thinking]] | Data shape first |
| pstack | [[ps-principle-make-operations-idempotent]] | Retries must be safe |
| pstack | [[ps-principle-minimize-reader-load]] | Collapse forwarding layers; 30-second reader test |

## Side-by-side procedure

| Element | [[mp-codebase-design]] | [[ps-architect]] | [[ps-arena]] | [[ao-api-and-interface-design]] |
|---|---|---|---|---|
| Alternatives | "Spawn 3+ sub-agents ... radically different interface", each under a different constraint | Sketch two shapes | N runners, ideally multi-vendor | Not a procedure |
| Selection | Depth, locality, seam placement; "Be opinionated" | One owner per state, one way per task, callers know least | Hidden 3-6 criteria rubric; base a maintainer can extend most easily | Hyrum's Law, contract first |
| Synthesis | "propose a hybrid" | n/a | Port one or two things per loser; divergence means re-frame | n/a |
| Verification | None | None | Phase F prove-it-works | n/a |

Quotes:

- "One adapter means a hypothetical seam. Two adapters means a real one." (`skills/engineering/codebase-design/SKILL.md:65`, Matt)
- "If they wildly diverge, Phase A was under-specified. Reframe and re-run rather than averaging." (`skills/arena/SKILL.md:40`, pstack)
- "a timestamp is randomUUID() wearing a hat" (`skills/api-and-interface-design/SKILL.md:165`, Osmani)

Supposed tension that is not one: [[ps-principle-minimize-reader-load]] ("adapters with no second implementation" get inlined) agrees with Matt's deletion test and two-adapter rule. One edge differs: Matt's `DEEPENING.md` counts a test double as the second adapter; pstack is silent. mstack must state this once.

## Best base

[[mp-codebase-design]] as a vocabulary reference that [[mstack-glossary]] loads. It is concrete, testable and already shared by Matt's other skills (code-review smells, to-tickets, improve-codebase-architecture).

## Grafts

| Element | Source | Lands in |
|---|---|---|
| Three selection criteria as the tie-breaker in design-it-twice | [[ps-architect]] | codebase-design reference inside [[mstack-glossary]] |
| Base + graft synthesis (pick by rubric, port one or two parts per loser, divergence means re-frame) replacing "propose a hybrid" | [[ps-arena]] | design-it-twice step; full bake-off in [[mstack-compare-options]] |
| Hidden rubric and convergence signal | [[ps-arena]] | [[mstack-compare-options]] |
| Hyrum's Law, contract first, addition over modification | [[ao-api-and-interface-design]] | reference file linked from [[mstack-glossary]] for public/HTTP APIs |
| Idempotency section (check-then-act is a race; timestamps are not keys) | [[ao-api-and-interface-design]] + [[ps-principle-make-operations-idempotent]] | [[mstack-ref-idempotency]] |
| Smell: an if/else chain grows by one branch, or a second boolean must stay in sync | [[ps-principle-model-the-domain]] | [[mstack-principle-data-shape-and-boundaries]] |
| Boundary, type-system and foundational-thinking rules merged | [[ps-principle-boundary-discipline]], [[ps-principle-type-system-discipline]], [[ps-principle-foundational-thinking]] | [[mstack-principle-data-shape-and-boundaries]] |
| Reader-load test | [[ps-principle-minimize-reader-load]] | [[mstack-principle-minimize-reader-load]] |

## Rejected elements and why

- Cross-vendor judging in [[ps-arena]] as a default: Claude Code drops non-Claude model slugs (`docs/harness/claude-code.md`, pstack). Sending code to another vendor is third-party sharing and needs PDPA / compliance review. Optional only.
- "Propose a hybrid" (Matt): too loose; averaging designs produces neither. Replaced by base + graft.
- [[mp-improve-codebase-architecture]] as a core command: NICE. Its scan-and-report is useful occasionally; decision recorded in [[Dropped]] unless the user wants it as an optional L2.
- A separate L1 `codebase-design` skill: folded into [[mstack-glossary]] as a reference to save always-loaded description tokens.

## Converges into

- [[mstack-glossary]] (L1): glossary + ADR gate, with codebase-design and API design as reference files.
- [[mstack-compare-options]] (L2): bake-offs when a design fork is contested.
- [[mstack-principle-data-shape-and-boundaries]], [[mstack-principle-minimize-reader-load]] (L3).
- [[mstack-ref-idempotency]] (L3 reference).

Initiator role ([[mstack-start]]): supplies `- [ ] Design the shape (domain-model)` and, when two credible shapes exist, `- [ ] Bake-off (arena)`. Draft default in [[mstack-flow-feature]]: shape step on when the change crosses a module boundary; arena off unless the user ticks it (costly).

## Open questions

1. Does a test double count as the second adapter? Matt says yes; pstack is silent. Pick one and write it into the reference.
2. Should `codebase-design` stay a separate model-invoked skill (as in Matt) instead of a reference under [[mstack-glossary]]? Q3 in the synthesis lists it as borderline.
3. Keep [[mp-improve-codebase-architecture]] as an optional L2?

## Related

[[Cluster - Prototype]] · [[Cluster - Tickets]] · [[Cluster - Simplification]] · [[Cluster - Grilling and Intent]] · [[mp-domain-modeling]] · [[_Matt Pocock]] · [[_pstack]] · [[_Addy Osmani]]
