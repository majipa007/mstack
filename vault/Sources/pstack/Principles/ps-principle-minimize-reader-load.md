---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-minimize-reader-load
source_path: skills/principle-minimize-reader-load/SKILL.md
upstream_commit: b1fbf4b
lines: 15
phase: review
invocation: by-reference
tier: must
cluster: "[[Cluster - Simplification]]"
converges_into: ["[[mstack-principle-minimize-reader-load]]", "[[mstack-review-diff]]"]
tags: [skill, principle, pack/pstack, phase/review, tier/must]
updated: 26/11/2026
---

# principle-minimize-reader-load

> Reader load has two axes, layers to trace and hidden mutable state to hold; cut both.

## What it does

Stops code that is hard to trace: forwarding wrappers, single-implementation adapters, wide mutable scope. Gives a 30-second test a refactor must pass.

## When it fires

Never from its description (`disable-model-invocation: true`). Core group of the index in `skills/poteto-mode/SKILL.md:42`. Trigger: reviewing or shaping code that is hard to trace. It is the success measure in `playbooks/refactoring.md:13`: if the diff does not lower reader load somewhere, revert it.

## How it works

1. Collapse layers that only forward (one-caller wrappers, adapters with no second implementation, pass-throughs).
2. Shrink state scope: returns over mutations, locals over fields, fields over module state, module state over globals. Derive instead of sync.
3. Name an invariant once at the boundary, not in every consumer.
4. Test: can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds?

## Notable ideas

- "returns over mutations, locals over fields, fields over module state, module state over globals. Derive instead of sync." (`skills/principle-minimize-reader-load/SKILL.md:12`)
- "can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds?" (`skills/principle-minimize-reader-load/SKILL.md:15`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Measurable 30-second test; two-axis model | "Inline one-caller wrappers" clashes with Matt's deep-module seams, which may have one caller on purpose |
| Strong revert criterion for refactors | |

## Convergence

**Decision:** adopt (MUST, `00-SYNTHESIS.md` §4.2; shipped as a principle file per `analysis/06` C6).

What goes where:
- **Full rule + 30-second test** → [[mstack-principle-minimize-reader-load]], with the tension resolved in the body: inline one-caller wrappers *unless* the wrapper is a deliberate seam that hides complexity (Matt `codebase-design`).
- **Standards-axis check** → [[mstack-review-diff]] can cite the 30-second test as a finding criterion.
- **Cleanup passes** → [[Delegated to Built-ins]] (`/simplify`); callers point it at this principle file.

## Related

- Same pack: [[ps-principle-subtract-before-you-add]] · [[ps-principle-laziness-protocol]] · [[ps-principle-model-the-domain]] · [[ps-playbook-refactoring]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Simplification]]
- Same job elsewhere: [[ao-code-simplification]] · [[ao-code-review-and-quality]] · [[mp-codebase-design]] · [[mp-improve-codebase-architecture]]
- mstack: [[mstack-principle-minimize-reader-load]] · [[mstack-review-diff]] · [[Delegated to Built-ins]]
