---
type: source-reference
author: Addy Osmani
pack: osmani
name: testing-patterns
source_path: references/testing-patterns.md
upstream_commit: e997ac5
lines: 236
phase: testing-verification
invocation: by-reference
tier: nice
cluster: "[[Cluster - TDD]]"
converges_into: ["[[mstack-test-first]]", "[[mstack-principle-test-behavior]]"]
tags: [skill, reference, pack/osmani, phase/testing-verification, tier/nice]
updated: 26/11/2026
---

# testing-patterns

> JavaScript/TypeScript testing reference: Arrange-Act-Assert, naming, assertions, mock at boundaries only, component, API and E2E patterns, anti-patterns.

## What it does

A generic but solid lookup reference for writing tests in JS/TS, byte-copied into [[ao-test-driven-development]]'s `references/shared/`. [[ao-agent-test-engineer]] does not cite it, though its rules overlap.

## When it fires

By reference, while writing or reviewing tests.

## How it works

1. AAA structure and naming pattern `[unit] [expected behavior] [condition]` (`references/testing-patterns.md:36`).
2. Common assertions.
3. Mocking: functions, modules, and **mock at boundaries only** (`:114`).
4. Component tests by role (RTL), API tests (Supertest status codes), E2E by role (Playwright).
5. Test anti-patterns table.

## Notable ideas

- Mock at boundaries only, with a two-column "mock these / don't mock these" list.
- Query UI by role, not test IDs, in both component and E2E tests.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Concrete, copyable patterns | JS/TS only ([[Gaps]] G9) |
| Agrees with MP and PS on boundaries-only mocking | Little that the base model does not already know |

## Convergence

**Decision: NICE.** The rule survives; the code mostly does not.

| Part | Goes into |
|---|---|
| Mock at boundaries; test behaviour not implementation | [[mstack-principle-test-behavior]] (common ground across all three packs) |
| Naming pattern, anti-pattern table | [[mstack-test-first]] short reference |
| Framework-specific snippets (RTL, Supertest, Playwright) | [[Dropped]] unless a per-stack reference is added |

**Initiator step:** none directly; loaded by [[mstack-test-first]] when the initiator schedules a TDD step.

## Related

- Same pack: [[ao-test-driven-development]] · [[ao-agent-test-engineer]] · [[ao-command-test]] · [[ao-browser-testing-with-devtools]] · [[_Addy Osmani]]
- Cluster: [[Cluster - TDD]]
- Other packs, same job: [[mp-tdd]] · [[ps-tdd]] · [[ps-principle-test-behavior-not-implementation]]
