---
type: source-skill
author: Addy Osmani
pack: osmani
name: documentation-and-adrs
source_path: skills/documentation-and-adrs/SKILL.md
upstream_commit: e997ac5
lines: 320
phase: writing
invocation: model
tier: nice
cluster: "[[Cluster - Writing]]"
converges_into: ["[[mstack-domain-model]]", "[[mstack-unslop]]", "[[mstack-writing-for-agents]]", "[[mstack-ship]]", "[[Gaps]]"]
tags: [skill, pack/osmani, phase/writing, tier/nice]
updated: 26/11/2026
---

# documentation-and-adrs

> Document decisions, not just code: ADRs that match the repo's convention, why-comments, API docs, prose review that keeps qualifiers, and a git-ancestry drift check that can say "can't tell".

## What it does

Covers eight documentation jobs in one file: ADRs, inline why-comments and gotchas, API docs (TSDoc / OpenAPI), README structure, changelogs, docs for agents, prose review and documentation drift detection.

## When it fires

Model-invoked. Fires on architecture decisions, public API changes, shipping features, stale docs, "working out which module docs are still accurate, or when setting up a check so docs cannot silently go out of date again." Four eval cases, including an execution eval (`prose-review` fixture) checking that the agent flags an unverified documented command instead of polishing it. When NOT: obvious code, comments that restate code, throwaway prototypes.

## How it works

1. **Match the existing convention first** (location, MD/rST, MADR, `adr-tools`, `.adr-dir`, numbering); surface conflicts.
2. Otherwise use the **default ADR** in `docs/decisions/`: Status, Date, Context, Decision, Alternatives (with rejection reasons), Consequences. Proposed → Accepted → Superseded / Deprecated; never delete.
3. **Comment the why,** document gotchas inline and link to ADRs; no TODOs or commented-out code.
4. **API docs** with `@throws` / `@example`, or OpenAPI.
5. **Prose review** in 3 steps: mark details that must survive, cut boilerplate without inventing, diff against sources and restore lost qualifiers.
6. **Drift check** by git ancestry of the code file vs the doc file.

## Notable ideas

- "If the available evidence conflicts, surface the conflict rather than silently introducing another scheme." (`skills/documentation-and-adrs/SKILL.md:44`)
- Honest drift result: "Unordered history (divergent branches, a rebase, a shallow clone) means "can't tell". Say that; never report it as current." (`skills/documentation-and-adrs/SKILL.md:281`)
- Anti-hallucination editing: "Do not replace an unsupported claim with an invented example or a stronger guarantee." (`skills/documentation-and-adrs/SKILL.md:265`)
- Change logs are append-only: "Never rewrite or collapse earlier entries" (`:283`)
- "Nobody reads docs" | "Agents do." (`:291`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Adapts to the repo's existing ADR scheme | Eight jobs in one skill; changelog duplicated in [[ao-git-workflow-and-versioning]] |
| Drift check with an honest "can't tell" | Drift script compares one file to one file; no doc→code map and no CI hook, despite "setting up a check" in the description |
| Prose review that must not change the decision or its limits | No glossary / ubiquitous language (MP [[mp-domain-modeling]] has it) |
| Execution eval on unverified commands | ADR template is heavy for small decisions; no lightweight variant and no "when NOT to write an ADR" gate like MP's three-part test |

## Convergence

**Decision:** split and graft (`00-SYNTHESIS.md` §5 row 11, `analysis/03` "ADRs exist" → domain-modeling with MP's gate).

What goes where:
- **ADR rules:** "match existing convention first", supersede-don't-delete, Alternatives with rejection reasons → [[mstack-domain-model]], gated by MP's three-part test (hard to reverse, surprising, real trade-off). A **lightweight-ADR variant** is new authoring → [[Gaps]].
- **Prose review that preserves qualifiers + no invented examples** → [[mstack-unslop]] (human-facing prose; base pstack [[ps-unslop]] / [[ps-technical-writing]]).
- **"Documentation for Agents" section** → [[mstack-writing-for-agents]] (base MP [[mp-writing-for-agents]]).
- **Drift detector with "can't tell"** → [[mstack-ship]] pre-release docs check; a doc→code map and CI hook are new authoring → [[Gaps]].
- **Why-not-what comments, gotchas inline** → already covered by the base model; one line in [[mstack-writing-for-agents]].
- **Changelog** → single home in [[mstack-commit-and-pr]] (not here).
- **README / TSDoc / OpenAPI templates** → [[Dropped]] (model already does them).

Pipeline role ([[mstack-start]]): an "architecture decision" step in [[mstack-flow-feature]] is offered (unchecked) when the grilling surfaces a hard-to-reverse choice; a "docs drift check" step is offered in release pipelines.

## Related

- Same pack: [[ao-git-workflow-and-versioning]] · [[ao-api-and-interface-design]] · [[ao-context-engineering]] · [[ao-spec-driven-development]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Writing]] · see also [[Cluster - Architecture]]
- Same job elsewhere: [[mp-domain-modeling]] · [[mp-writing-for-agents]] · [[ps-technical-writing]] · [[ps-unslop]] · [[ps-no-comments]]
- mstack: [[mstack-domain-model]] · [[mstack-unslop]] · [[mstack-writing-for-agents]] · [[mstack-ship]] · [[Gaps]]
