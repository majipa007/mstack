---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-outcome-oriented-execution
source_path: skills/principle-outcome-oriented-execution/SKILL.md
upstream_commit: b1fbf4b
lines: 21
phase: implementation
invocation: by-reference
tier: nice
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[mstack-principle-sequence-verifiable-units]]", "[[mstack-flow-multi-phase-plan]]"]
tags: [skill, principle, pack/pstack, phase/implementation, tier/nice]
updated: 26/11/2026
---

# principle-outcome-oriented-execution

> In a planned rewrite or migration, optimise for the verifiable end state, not smooth intermediate states.

## What it does

Prevents temporary compatibility code, written to keep every intermediate step green, from becoming long-lived debt. Allows planned breakage inside declared fences.

## When it fires

Never from its description (`disable-model-invocation: true`). Core group of the index in `skills/poteto-mode/SKILL.md:43`. Trigger: planned rewrites and migrations with explicit phase boundaries.

## How it works

1. Put end-state integrity over transitional stability.
2. Accept intermediate breakage only when planned, scoped and reversible.
3. Guardrails: use only for planned rewrites with phase boundaries; declare where breakage is allowed; keep high-signal checks on touched areas while migrating.
4. Require full static and runtime verification at plan completion.

## Notable ideas

- "Intermediate breakage is acceptable when it is planned, scoped, and reversible" (`skills/principle-outcome-oriented-execution/SKILL.md:15`)
- "Require full static and runtime verification at plan completion" (`skills/principle-outcome-oriented-execution/SKILL.md:21`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Names the cost of "always green" migrations | In visible tension with [[ps-principle-sequence-verifiable-units]] ("do not advance until green"); only the guardrail reconciles them |
| Guardrails make the breakage auditable | Advice only, no countable trigger |

## Convergence

**Decision:** merge as an explicit carve-out (`research/pstack/03-principles.md` "Merge" item 3; `00-SYNTHESIS.md` §5 row 6).

What goes where:
- **Carve-out** → [[mstack-principle-sequence-verifiable-units]]: green per unit by default; declared, fenced breakage only inside a planned migration (expand-contract); full verification at the end.
- **Phase-boundary guardrails** → [[mstack-flow-multi-phase-plan]] (declare breakage fences per phase; final phase runs full static + runtime checks against [[mstack-ref-definition-of-done]]).
- [[mstack-implement]] default stays "keep it compilable".

## Related

- Same pack: [[ps-principle-sequence-verifiable-units]] · [[ps-principle-migrate-callers-then-delete-legacy-apis]] · [[ps-playbook-multi-phase-plan]] · [[ps-playbook-refactoring]] · [[_pstack]]
- Cluster: [[Cluster - Implementation]]
- Same job elsewhere (opposite default): [[ao-incremental-implementation]] · [[ao-deprecation-and-migration]] · [[mp-to-tickets]]
- mstack: [[mstack-principle-sequence-verifiable-units]] · [[mstack-flow-multi-phase-plan]] · [[mstack-implement]]
