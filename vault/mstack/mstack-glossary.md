---
type: mstack-target
name: mstack-glossary
aliases: [glossary, domain-model, mstack-domain-model]
formerly: mstack-domain-model
layer: L1
status: built
invocation: user-only
sources: ["[[mp-domain-modeling]]", "[[mp-codebase-design]]", "[[mp-improve-codebase-architecture]]", "[[ps-architect]]", "[[ao-api-and-interface-design]]", "[[ao-documentation-and-adrs]]"]
cluster: "[[Cluster - Architecture]]"
tags: [mstack, layer/L1, status/built, phase/design]
updated: 27/11/2026
---

> [!note] User-only since 30/11/2026
> Only `start` and `help` are model-invoked, so mstack never takes a request from another skill pack. Run it as `/mstack:glossary` or as a `start` step.

# mstack-glossary

> Keep a persistent shared language (`GLOSSARY.md` with `_Avoid_` lists) and record only the decisions that pass a three-part ADR gate. Carries the design vocabulary (deep modules, seams, two shapes) as reference files.

*Formerly `domain-model`. Origin: Matt Pocock's domain-modeling, Matt Pocock's codebase-design, Matt Pocock's improve-codebase-architecture, pstack's architect and others.*

> [!success] Built 27/11/2026
> A close port of `skills/engineering/domain-modeling/SKILL.md`, `skills/engineering/domain-modeling/GLOSSARY-FORMAT.md`, `skills/engineering/domain-modeling/ADR-FORMAT.md`, in `skills/glossary/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

The only persistent vocabulary in any pack, and the one other skills reuse: [[mstack-requirements]], [[mstack-task-list]] and [[mstack-review]] all read the glossary. Design vocabulary from [[mp-codebase-design]] and [[ps-architect]] rides along as reference files so interface decisions use the same terms.

## Fires on / stays quiet on

| Fires on | Stays quiet on |
|---|---|
| A term used two ways, a rename, "what do we call X" | Passive reading of the glossary by another skill |
| A hard-to-reverse decision just made | Ordinary edits inside an agreed design |
| "where should this seam go", "design this module's interface" | Pure implementation inside one function |

**Draft description:** "Maintain the project glossary and ADRs, and settle interface and seam decisions. Use when a term is ambiguous or renamed, a hard-to-reverse trade-off is made, or a module boundary is being chosen, even when the answer looks obvious. The skill updates GLOSSARY.md or writes an ADR only when all three ADR tests pass, never as a side note in chat."

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-domain-modeling]] | `GLOSSARY.md` with `_Avoid_` lists; ADR only when "Hard to reverse", "Surprising without context" and "The result of a real trade-off" all hold |
| Reference | [[mp-codebase-design]] | Deletion test, "Two adapters means a real one", design-it-twice |
| Graft | [[ps-architect]] | Sketch two shapes; pick where "each piece of state has one owner, each task has one way to do it, and callers need to know least" (`PS/skills/architect/SKILL.md:9`) |
| Optional mode | [[mp-improve-codebase-architecture]] | Deepening survey (closest target) |
| Reference | [[ao-api-and-interface-design]] | Hyrum's Law, contract first; idempotency moves to [[mstack-ref-idempotency]] |
| Graft | [[ao-documentation-and-adrs]] | "Match the existing convention first"; supersede, don't delete |

## Steps sketch

1. Read `GLOSSARY.md` and existing ADRs. If missing, proceed silently and create lazily.
2. Term work: define the term in one line, add an `_Avoid_` list of synonyms, update in place.
3. Decision work: apply the three-part gate. Fail any part → no ADR.
4. ADR location: match the repo's existing convention, else `docs/adr/`. Supersede old ADRs, never delete them.
5. Interface work: sketch two different shapes; pick by the three tie-breakers; apply the deletion test; add a seam only where two adapters exist. State the edge: does a test double count as the second adapter?
6. Large or contested design → suggest [[mstack-compare-options]]. Public or HTTP API → read the API reference.

## Open questions

1. L1 or reference-only? It is borderline in Q3 (each L1 description costs always-loaded tokens).
2. Test double as second adapter: Matt says yes, pstack is silent. Pick one.
3. Glossary filename and monorepo layout (one per context vs one root file).
4. Should [[mstack-principle-data-shape-and-boundaries]] be loaded from here by pointer?

## Related

[[Cluster - Architecture]] · [[Cluster - Writing]] · [[mstack-grill-docs]] · [[mstack-compare-options]] · [[mstack-proof-of-concept]] · [[ps-principle-model-the-domain]] · [[ps-principle-boundary-discipline]] · [[ps-arena]]
