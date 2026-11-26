---
type: source-skill
author: Lauren Tan
pack: pstack
name: typescript-best-practices
source_path: skills/typescript-best-practices/SKILL.md
upstream_commit: b1fbf4b
lines: 31
phase: domain-specific
invocation: user-only
tier: drop
converges_into: ["[[Dropped]]", "[[mstack-principle-data-shape-and-boundaries]]", "[[mstack-principle-test-behavior]]"]
tags: [skill, pack/pstack, phase/domain-specific, tier/drop]
updated: 26/11/2026
---

# typescript-best-practices

> A 16-row rules table for type-system discipline in TypeScript, with worked examples in a 328-line reference.

## What it does

Grounds pstack's `type-system-discipline` principle in TS syntax: discriminated unions, branded types from verifying guards, constructive modelling, "simplest total type", `unknown` over `any`, schemas before guards, no `as`, narrowing hierarchy, honest guards, `never` exhaustiveness, `satisfies`, boundary validation, schema-derived types, object args, real tests, structured telemetry.

## When it fires

- Frontmatter has `paths: ["**/*.ts", "**/*.tsx"]` **and** `disable-model-invocation: true`, so in practice it runs only via `/typescript-best-practices`. The `poteto-mode` router has no route to it; only `poteto-help` lists it (`skills/poteto-help/SKILL.md:84`).
- README: "you're reading or editing typescript".

## How it works

1. Apply the `type-system-discipline` principle first.
2. Check code against the rules table in `SKILL.md`.
3. Read `references/patterns.md` for examples when a rule needs one.

## Notable ideas

- "Strengthen to `NonEmpty<T>` only where the loose type forces `!`, a cast, or a "should never happen" throw." (`skills/typescript-best-practices/SKILL.md:17`)
- "A lying guard is worse than `as` because the bug hides behind a name that says it's safe." (`skills/typescript-best-practices/SKILL.md:22`)
- Annotate the validator with the type it proves: `const userSchema: z.ZodType<User> = z.object(...)` (`skills/typescript-best-practices/references/patterns.md:184`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| "Simplest total type" counters over-typing | Language-specific |
| Constructive modelling is sharper than typical TS guides | "Real tests" and "Structured telemetry" are not TS rules |
| Progressive disclosure: table in SKILL.md, examples in a reference | Leans on principle skills outside the file |

## Convergence

**Decision: DROP as a skill** (synthesis §4.2). The language-agnostic ideas move into a principle; the TS syntax can return later as a path-scoped reference.

- Into [[mstack-principle-data-shape-and-boundaries]]: make illegal states unrepresentable (discriminated unions, constructive modelling), simplest total type, parse at the boundary into a named domain type and trust types inside, guards must verify what they claim.
- "Real tests" goes to [[mstack-principle-test-behavior]] (already covered there).
- Optional later: a `paths: ["**/*.ts", "**/*.tsx"]` rule file in target repos carrying the TS-specific rows. Noted in [[Gaps]] (G9 non-JS / per-stack references).
- No initiator step.

## Related

- pstack: [[ps-principle-type-system-discipline]], [[ps-principle-boundary-discipline]], [[ps-principle-model-the-domain]], [[ps-principle-foundational-thinking]]
- Matt Pocock: [[mp-codebase-design]], [[mp-setup-ts-deep-modules]], [[mp-migrate-to-shoehorn]]
- Addy Osmani: [[ao-api-and-interface-design]]
- mstack: [[mstack-principle-data-shape-and-boundaries]], [[mstack-principle-test-behavior]], [[Dropped]], [[Gaps]]
