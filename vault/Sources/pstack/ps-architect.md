---
type: source-skill
author: Lauren Tan
pack: pstack
name: architect
source_path: skills/architect/SKILL.md
upstream_commit: b1fbf4b
lines: 11
phase: design
invocation: user-only
tier: nice
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[mstack-domain-model]]", "[[mstack-principle-data-shape-and-boundaries]]"]
tags: [skill, pack/pstack, phase/design, tier/nice]
updated: 26/11/2026
---

# architect

> Before code, trace every touched system, sketch two shapes, and pick by three tie-breakers.

## What it does

A three-sentence design gate: settle types, signatures and module boundaries before implementation. Escalates to [[ps-arena]] for large or contested designs.

## When it fires

User-only: `/architect`, "architect this", "design this". Routed by [[ps-poteto-mode]] ("Across a function boundary → **architect**") and by [[ps-figure-it-out]] for one-way-door decisions.

## How it works

1. Trace every system the change touches.
2. Sketch two different shapes (types, signatures, module boundaries).
3. Pick the shape where each piece of state has one owner, each task has one way to do it, and callers need to know least.
4. If workarounds repeat, redesign instead of patching.
5. Large or contested → run [[ps-arena]].

## Notable ideas

- The three tie-breakers: "each piece of state has one owner, each task has one way to do it, and callers need to know least." (`skills/architect/SKILL.md:9`)
- "Redesign instead of patching if workarounds repeat." (`skills/architect/SKILL.md:9`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Forces at least two candidate shapes | No output contract or deliverable |
| Three crisp, checkable selection criteria | Description promises "stay in the loop while implementation fills in"; the body never explains how |
| Tiny (11 lines) | No vocabulary (deep modules, seams) to reason with |

## Convergence

**Decision: NICE as a graft, not a standalone skill. Folds into [[mstack-domain-model]].**

Why: `00-SYNTHESIS.md` §5 row 4 makes MP `codebase-design` the base for Architecture and grafts "PS `architect` 3 tie-breakers". [[mstack-domain-model]] carries codebase-design and AO api-design as reference files (§8.3).

What goes where:

- Two shapes minimum + the three tie-breakers → [[mstack-domain-model]] design reference, next to Matt's deletion test and "two adapters means a real one".
- "Name the data shape first" and one owner per state → [[mstack-principle-data-shape-and-boundaries]].
- "Large or contested → arena" → [[mstack-domain-model]] points to [[mstack-arena]]; [[mstack-flow-feature]] lists a design step the initiator can toggle.
- "Redesign instead of patching if workarounds repeat" → [[mstack-principle-attack-the-premise]] note as a related trigger.

## Related

- Same pack: [[ps-arena]] · [[ps-poteto-mode]] · [[ps-figure-it-out]] · [[ps-principle-foundational-thinking]] · [[ps-principle-model-the-domain]] · [[ps-principle-type-system-discipline]] · [[ps-playbook-feature]] · [[_pstack]]
- Cluster: [[Cluster - Architecture]]
- Same job elsewhere: [[mp-codebase-design]] · [[mp-domain-modeling]] · [[mp-improve-codebase-architecture]] · [[ao-api-and-interface-design]]
