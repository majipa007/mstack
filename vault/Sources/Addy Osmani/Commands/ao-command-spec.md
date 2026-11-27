---
type: source-command
author: Addy Osmani
pack: osmani
name: /spec
source_path: .claude/commands/spec.md
upstream_commit: e997ac5
lines: 22
phase: spec-planning
invocation: user-only
tier: nice
cluster: "[[Cluster - Spec]]"
converges_into: ["[[mstack-requirements]]", "[[mstack-flow-feature]]"]
tags: [skill, command, pack/osmani, phase/spec-planning, tier/nice]
updated: 26/11/2026
---

# /spec

> User-only entry point to the Define phase: decide between a new spec and a delta spec, then write `SPEC.md` (or `SPEC-<slug>.md`) and confirm before any code.

## What it does

Thin wrapper over [[ao-spec-driven-development]]. It first checks whether a root `SPEC.md` exists, which decides the flow: a full new spec, a capability map for bundled asks, or a delta spec for changes to a shipped spec. Gemini and Antigravity dialects: `.gemini/commands/spec.toml`, `commands/spec.toml`.

## When it fires

Only when the user types `/spec` (`disable-model-invocation: true`). In Claude Code it is namespaced as `/agent-skills:spec`.

## How it works

1. Check for `SPEC.md` at the project root.
2. **New spec:** ask about objective and users, core features and acceptance criteria, tech stack and constraints, and boundaries (always / ask first / never).
3. Generate a six-area spec: objective, commands, project structure, code style, testing strategy, boundaries.
4. **Bundled ask:** first propose a capability map (module ids, dependency direction, build order) per the skill's Phase 0, get it approved, then spec each module in order.
5. Save `SPEC.md` and confirm with the user before proceeding.
6. **Delta spec:** if `SPEC.md` exists and the request changes it, write `SPEC-<change-slug>.md` covering only the change. Never overwrite.

## Notable ideas

- Delta specs instead of overwrites:
  > do not overwrite it — write a delta spec (e.g. SPEC-<change-slug>.md) covering only the change (`.claude/commands/spec.md:22`)
- Capability map before speccing a multi-capability ask (`.claude/commands/spec.md:18`).
- Boundaries split into always / ask first / never (`.claude/commands/spec.md:14`).

## Strengths / Weaknesses

- **Strengths:** the branch on "does a spec already exist" is a cheap, checkable routing decision. Delta specs keep history intact and pair with `/build auto`'s `Source spec:` stamp ([[ao-command-build]]).
- **Weaknesses:** the interview is one generic list, much weaker than [[mp-grilling]]'s frontier rounds. Commands, structure and code style belong in CLAUDE.md, not a per-feature spec. Duplicated in three dialects.

## Convergence

**Decision:** graft into [[mstack-requirements]] (base is [[mp-to-spec]]); the command itself is not kept.

| Part | Goes to |
|---|---|
| "Spec exists?" → new vs delta branch, `SPEC-<slug>.md` with `Status:` line | [[mstack-requirements]] |
| Capability map for bundled asks | [[mstack-requirements]] (Phase 0 option) and [[mstack-start]] (a bundled ask becomes a [[mstack-flow-multi-phase-plan]] proposal) |
| Always / Ask first / Never boundaries, with "Ask first" seeded with production credentials, API keys, live firewall rules and PDPA data | [[mstack-requirements]] |
| Clarifying-question list | Replaced by [[mstack-deep-dive]] |
| Commands / Structure / Code Style sections | [[Dropped]] (belong in CLAUDE.md) |

**Initiator role:** "spec" is a checkbox step in [[mstack-flow-feature]]. The initiator should default it **on** for new capabilities and **off** for 1-2 file changes, and offer "delta spec" when a spec already exists.

## Related

- Same pack: [[ao-spec-driven-development]] · [[ao-interview-me]] · [[ao-idea-refine]] · [[ao-command-plan]] · [[ao-command-build]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Spec]]
- Other packs: [[mp-to-spec]] · [[mp-grill-with-docs]] · [[mp-grilling]] · [[ps-sharpen]]
