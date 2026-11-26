---
type: mstack-target
layer: L3
kind: principle
status: draft
name: principle-data-shape-and-boundaries
handle: "model the domain"
planned_path: principles/data-shape-and-boundaries.md
merged_from: ["[[ps-principle-model-the-domain]]", "[[ps-principle-foundational-thinking]]", "[[ps-principle-type-system-discipline]]", "[[ps-principle-boundary-discipline]]", "[[ps-principle-redesign-from-first-principles]]"]
cluster: "[[Cluster - Architecture]]"
tags: [mstack, layer/L3, kind/principle, status/draft]
updated: 26/11/2026
---

# principle: data-shape-and-boundaries

> **Rule:** Choose the data structure first so invalid states cannot be represented, validate and parse at system boundaries, and trust internal types inside.

Steering handle: **"model the domain"**.

## Failure it prevents

- A feature that grows an if/else chain by one more branch, or a second boolean that must stay in sync with the first.
- Defensive checks scattered through core logic because nothing was parsed at the edge.
- Bolting a new requirement onto a design it does not fit.

## In practice

1. Before writing logic, name the shape: state machine over scattered booleans, typed model over loose parameters, registry or discriminated union over branching spread across files, reducer over ad hoc mutation.
2. Concentrate guards at boundaries (CLI, config, network, external APIs). Parse external data into types there; keep business logic in pure functions.
3. Make illegal states unrepresentable; exhaust variants; derive types from the authoritative schema.
4. New requirement: ask what the design would be if built today, and move toward it.
5. **Do not force it.** Keep boring code when the shape is clear, local and unlikely to grow. Distrust an abstraction that adds indirection without deleting branches or invalid states.

## Merged from

| Source | What it contributes |
|---|---|
| [[ps-principle-model-the-domain]] (base) | "Encode the domain in a data structure instead of scattering it across conditionals." (`skills/principle-model-the-domain/SKILL.md:9`) |
| [[ps-principle-foundational-thinking]] | Data structures before logic; what concurrent actors share |
| [[ps-principle-type-system-discipline]] | Illegal states unrepresentable, branded primitives, exhaustiveness |
| [[ps-principle-boundary-discipline]] | Guards at system edges, trust internal types |
| [[ps-principle-redesign-from-first-principles]] | Integrate a new requirement by redesigning toward today's ideal (closest home) |

Related vocabulary lives in [[mstack-domain-model]] (GLOSSARY, ADRs from [[mp-domain-modeling]]; deep modules and the deletion test from [[mp-codebase-design]]; interface contracts from [[ao-api-and-interface-design]]).

## Used by

[[mstack-domain-model]] · [[mstack-implement]] (delegate brief names the data shape before logic) · [[mstack-flow-feature]] (shape step) · [[mstack-review-diff]].

## Related

[[mstack-principle-minimize-reader-load]] · [[mstack-principle-subtract-first]] · [[Cluster - Architecture]]
