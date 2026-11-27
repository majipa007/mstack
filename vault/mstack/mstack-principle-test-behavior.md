---
type: mstack-target
layer: L3
kind: principle
status: draft
name: principle-test-behavior
handle: "test behaviour"
planned_path: principles/test-behavior.md
merged_from: ["[[ps-principle-test-behavior-not-implementation]]", "[[mp-tdd]]", "[[ao-ref-testing-patterns]]", "[[ao-test-driven-development]]", "[[ps-tdd]]"]
cluster: "[[Cluster - TDD]]"
tags: [mstack, layer/L3, kind/principle, status/draft]
updated: 26/11/2026
---

# principle: test-behavior

> **Rule:** Tests assert what users of the code can observe through its interface, and expected values come from the requirement, not from the code under test.

Steering handle: **"test behaviour"**. Also an L0 line in [[mstack-always-on]].

## Failure it prevents

- Tests that still pass when the behaviour breaks (loose assertion, expected value computed by the code under test, asserting data the test built itself).
- Tests that break on a refactor that kept every observable result (mocked internal collaborators, private-method tests).

## In practice

1. **Two imagined edits:** break the behaviour (the test must fail) and change the internals (the test must pass). Keep tests that do both; rewrite or delete the rest.
2. Drive the code through its public interface with a concrete input.
3. Mock only at system boundaries. What an external service receives is behaviour; a call to an internal helper is not.
4. Pair "this never happens" with a case where it does. Assert the error type callers branch on, not the message.
5. Prefer no new test over a bad test.

## Merged from

| Source | What it contributes |
|---|---|
| [[ps-principle-test-behavior-not-implementation]] (base) | The two-imagined-edits test |
| [[mp-tdd]] | Integration-first through public interfaces; the "implementation-coupled" tell: "the test breaks when you refactor but behavior hasn't changed" (`skills/engineering/tdd/SKILL.md:30`) |
| [[ao-ref-testing-patterns]] | Pattern catalogue, kept as a reference |
| [[ao-test-driven-development]] | Prove-It pattern for bug repros |
| [[ps-tdd]] | "Fail for the intended reason"; no new test over a bad test |

TDD philosophy (MP integration-first vs AO pyramid) is open question Q6; the lean is MP.

## Used by

[[mstack-test-first]] · [[mstack-review]] (test quality) · [[mstack-flow-feature]] · [[mstack-flow-bug-fix]].

## Related

[[mstack-principle-prove-it-works]] · [[Cluster - TDD]]
