---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-test-behavior-not-implementation
source_path: skills/principle-test-behavior-not-implementation/SKILL.md
upstream_commit: b1fbf4b
lines: 16
phase: testing-verification
invocation: by-reference
tier: must
cluster: "[[Cluster - TDD]]"
converges_into: ["[[mstack-principle-test-behavior]]", "[[mstack-test-first]]", "[[mstack-always-on]]"]
tags: [skill, principle, pack/pstack, phase/testing-verification, tier/must]
updated: 26/11/2026
---

# principle-test-behavior-not-implementation

> A test is a claim about what users of the code can observe; keep tests that catch broken behaviour and survive internal changes.

## What it does

Stops tautological tests (pass when behaviour is broken) and implementation-pinned tests (break on harmless refactors). One of the strongest leaves in the pack.

## When it fires

Never from its description (`disable-model-invocation: true`). Verification group of the index in `skills/poteto-mode/SKILL.md:62`. Trigger: writing, changing or keeping a test.

## How it works

1. Observable = return values, errors, readable state, effects on outside systems. Private helpers, call order, intermediate data = implementation.
2. Imagined edit A, **break the behaviour**: if the test still passes, it proves nothing.
3. Imagined edit B, **change the internals**: if the test fails, it is pinned.
4. Keep tests that catch A and survive B; rewrite or delete the rest.
5. Drive through the public interface with concrete input; derive expected values from the requirement.
6. Pair "this never happens" with a case where it does; assert the error type callers branch on, not the message.

## Notable ideas

- "The usual causes are a loose assertion, an expected value computed by the code under test, and an assertion on data the test built itself." (`skills/principle-test-behavior-not-implementation/SKILL.md:13`)
- "Assert the error type that callers branch on, not the message." (`skills/principle-test-behavior-not-implementation/SKILL.md:16`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Two-imagined-edits test is a portable, mutation-style check | None significant |
| Names the three common causes of tautological agent tests | |

## Convergence

**Decision:** adopt (MUST, `00-SYNTHESIS.md` §4.2) as the test-quality gate of TDD.

What goes where:
- **Full rule** → [[mstack-principle-test-behavior]] (L3; common ground with Matt `tdd/mocking.md` and Osmani testing patterns).
- **Two-imagined-edits gate** → [[mstack-test-first]] step before green is accepted (`00-SYNTHESIS.md` §5 row 7, with "Prefer no new test over a bad test").
- **L0 line** → [[mstack-always-on]]: "Tests assert observable behaviour; expected values come from the requirement, not the code under test."
- Mutation-probe idea also feeds the Correctness axis of [[mstack-review]].

## Related

- Same pack: [[ps-tdd]] · [[ps-principle-prove-it-works]] · [[ps-principle-migrate-callers-then-delete-legacy-apis]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - TDD]]
- Same job elsewhere: [[mp-tdd]] · [[ao-test-driven-development]] · [[ao-ref-testing-patterns]]
- mstack: [[mstack-principle-test-behavior]] · [[mstack-test-first]] · [[mstack-always-on]] · [[mstack-review]]
