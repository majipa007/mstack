---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: tdd
source_path: skills/engineering/tdd/SKILL.md
upstream_commit: 6f7f783
lines: 38
phase: testing-verification
invocation: model
tier: must
cluster: "[[Cluster - TDD]]"
converges_into: ["[[mstack-test-first]]", "[[mstack-principle-test-behavior]]"]
tags: [skill, pack/mattpocock, phase/testing-verification, tier/must]
updated: 26/11/2026
---

# tdd

> A short reference that makes the red → green loop produce tests worth keeping: test at agreed seams, ban three anti-patterns, keep refactoring out of the loop.

## What it does

Defines what a good test is (behaviour through public interfaces), where tests go (pre-agreed **seams**), three named anti-patterns, and the rules of the loop. Supporting files: `tdd/tests.md` (77 lines, good/bad examples) and `tdd/mocking.md` (59 lines, boundary-only mocking).

## When it fires

Model-invoked. Description: "Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests." Also called by [[mp-implement]] and by every implementer in [[mp-implement-spec]].

## How it works

1. Read `GLOSSARY.md` (if present) and ADRs so test names use domain language.
2. Write down the seams under test, each with a one-line "what it catches / what it misses", and confirm with the user.
3. If the interface shape itself is unclear, consult [[mp-codebase-design]] as vocabulary, not as a session.
4. Loop red → green, one seam, one test, one minimal implementation per cycle (vertical tracer bullets).
5. Leave refactoring to the review stage.

## Notable ideas

- "No test is written at an unconfirmed seam." (`skills/engineering/tdd/SKILL.md:22`)
- Tautological tests: "Expected values must come from an independent source of truth: a known-good literal, a worked example, the spec." (`skills/engineering/tdd/SKILL.md:31`); worked BAD/GOOD example in `skills/engineering/tdd/tests.md:63-77`.
- "Refactoring is not part of the loop. It belongs to the review stage" (`skills/engineering/tdd/SKILL.md:38`). Contradicts its own `agents/openai.yaml` blurb "Test-driven red-green-refactor".
- "Mock at **system boundaries** only" (`skills/engineering/tdd/mocking.md:3`); prefer SDK-style interfaces so each mock returns one shape.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Seam agreement puts test effort on critical paths, not every edge case | Seam confirmation **blocks AFK runs**; unclear who confirms inside background implementers |
| Sharp anti-pattern trio (implementation-coupled, tautological, horizontal slicing) | TS/Jest examples only; nothing on runners, coverage, e2e, flaky tests, perf tests |
| Short (38 lines); composes with codebase-design | No legacy/characterisation-test guidance; bug-fix TDD lives in [[mp-diagnosing-bugs]] Phase 5 |
| Domain-language hook (GLOSSARY, ADRs) | Plain description; measured fire rates for TDD descriptions drift (Osmani's fell 6/6 → 1/12, `00-SYNTHESIS.md` §1) |

## Convergence

**Decision:** MUST, **body base** for [[mstack-test-first]] (`analysis/06` C7; `00-SYNTHESIS.md` §5 row 7).

What goes where:
- **Body** (good test, seams, anti-pattern trio, rules of the loop, refactor out of the loop) → [[mstack-test-first]]. Matt's integration-first stance wins over Osmani's 80/15/5 pyramid (lean on Q6).
- **"Test behaviour; expected values come from the requirement"; mock only at boundaries** → [[mstack-principle-test-behavior]] and one L0 line in [[mstack-always-on]].
- **Seam confirmation** → changed: seams come from the spec/ticket; confirm with the user only when interactive and no spec agreed them.
- **Grafts from other packs:** Osmani description wording + "Discover the Stack" + Prove-It ([[ao-test-driven-development]]); pstack "fail for the intended reason" and "prefer no new test over a bad test" ([[ps-tdd]], [[ps-principle-test-behavior-not-implementation]]).
- **Needs a fires/stays-quiet eval pair** on the user's CLI version before trusting the trigger.

Pipeline role ([[mstack-start]]): default-checked step inside the build stage of [[mstack-flow-feature]] and the regression-test step of [[mstack-flow-bug-fix]].

## Related

- Same pack: [[mp-implement]] · [[mp-implement-spec]] · [[mp-diagnosing-bugs]] · [[mp-codebase-design]] · [[mp-code-review]] · [[mp-domain-modeling]] · [[_Matt Pocock]]
- Cluster: [[Cluster - TDD]]
- Same job elsewhere: [[ao-test-driven-development]] · [[ao-command-test]] · [[ao-agent-test-engineer]] · [[ao-ref-testing-patterns]] · [[ps-tdd]] · [[ps-principle-test-behavior-not-implementation]] · [[ps-create-verification-skill]]
- mstack: [[mstack-test-first]] · [[mstack-principle-test-behavior]] · [[mstack-always-on]] · [[mstack-flow-feature]] · [[mstack-flow-bug-fix]]
