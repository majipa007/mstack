---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-boundary-discipline
source_path: skills/principle-boundary-discipline/SKILL.md
upstream_commit: b1fbf4b
lines: 11
phase: design
invocation: by-reference
tier: nice
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[mstack-principle-data-shape-and-boundaries]]", "[[mstack-ref-security]]"]
tags: [skill, principle, pack/pstack, phase/design, tier/nice]
updated: 26/11/2026
---

# principle-boundary-discipline

> Validate and handle errors where data crosses a system boundary; inside, trust the types and keep logic in pure functions.

## What it does

Counters the agent habit of defensive coding everywhere. Guards, parsing and error handling sit at system boundaries (CLI args, config, external APIs, network). Inside, code trusts its types. Business logic lives in pure functions behind a thin shell, with no framework or transport types leaking into the public surface.

## When it fires

Never from its description (`disable-model-invocation: true`). Architecture group of the index in `skills/poteto-mode/SKILL.md:51`. Trigger: "wiring validation, error handling, or framework adapters".

## How it works

1. Ask: is this data crossing a boundary right now? If not, the validation is redundant; remove it.
2. At the boundary, parse raw data into domain types and narrow them.
3. Ask: can this be a pure function the shell just calls? If yes, extract it.
4. Keep transport and framework types out of the public surface.

## Notable ideas

- "Inside, trust the types: no re-validation and no redundant nil checks." (`skills/principle-boundary-discipline/SKILL.md:9`)
- "Is this data crossing a boundary right now? If not, the validation is redundant." (`skills/principle-boundary-discipline/SKILL.md:11`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Two crisp yes/no tests | "Parse at the boundary" duplicates [[ps-principle-type-system-discipline]] |
| Direct counterweight to agent over-guarding | No word on where the boundary is in layered or multi-service code |

## Convergence

**Decision:** merge. Not a standalone principle in mstack (`00-SYNTHESIS.md` §8.5; `research/pstack/03-principles.md` "Merge" item 2).

What goes where:
- **Both tests and the "pure core, thin shell" rule** → one section of [[mstack-principle-data-shape-and-boundaries]], merged with [[ps-principle-foundational-thinking]], [[ps-principle-model-the-domain]] and [[ps-principle-type-system-discipline]].
- **"Validate at the boundary" as input-handling guidance** → cross-link from [[mstack-ref-security]] (Osmani security material validates input at boundaries; same rule, security angle).

## Related

- Same pack: [[ps-principle-type-system-discipline]] · [[ps-principle-model-the-domain]] · [[ps-principle-foundational-thinking]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Architecture]]
- Same job elsewhere: [[ao-api-and-interface-design]] · [[ao-security-and-hardening]] · [[mp-codebase-design]]
- mstack: [[mstack-principle-data-shape-and-boundaries]] · [[mstack-ref-security]]
