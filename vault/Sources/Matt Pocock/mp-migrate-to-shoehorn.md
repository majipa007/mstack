---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: migrate-to-shoehorn
source_path: skills/misc/migrate-to-shoehorn/SKILL.md
upstream_commit: 6f7f783
lines: 118
phase: domain-specific
invocation: model
tier: drop
converges_into: ["[[Dropped]]"]
tags: [skill, pack/mattpocock, phase/domain-specific, tier/drop]
updated: 26/11/2026
---

# migrate-to-shoehorn

> Replace `as` assertions in TypeScript tests with `@total-typescript/shoehorn` helpers.

## What it does

Migrates test files from `as Type` / `as unknown as Type` to `fromPartial()`, `fromAny()` and `fromExact()`. A before/after pattern catalogue plus a decision table.

## When it fires

- Model-invoked: "Use when user mentions shoehorn, wants to replace `as` in tests, or needs partial test data."

## How it works

1. Ask which test files have problem `as` assertions.
2. Install `@total-typescript/shoehorn`.
3. Find candidates: `grep -r " as [A-Z]"` in `*.test.ts` / `*.spec.ts`.
4. `as Type` → `fromPartial()`; `as unknown as Type` → `fromAny()`.
5. Add imports; run the type check.

## Notable ideas

- "**Test code only.** Never use shoehorn in production code." (`skills/misc/migrate-to-shoehorn/SKILL.md:12`)
- A clean template for a library-migration skill: why, install, patterns, decision table, checklist.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Clear before/after catalogue | Promotes the author's own library |
| Ends on a type check | Grep misses lowercase types and multi-line casts; hardcodes `npm` |
| | Too narrow for a general pack |

## Convergence

**Decision: DROP** (synthesis §4.1). Listed in [[Dropped]]. The "library migration" shape (why, install, patterns, decision table, verify) is worth remembering if mstack later authors a dependency-upgrade skill (gap G4, see [[Gaps]]).

## Related

- Same pack: [[mp-tdd]], [[mp-scaffold-exercises]]
- Other packs: [[ao-test-driven-development]], [[ao-deprecation-and-migration]], [[ps-tdd]]
- Pack overview: [[_Matt Pocock]]
