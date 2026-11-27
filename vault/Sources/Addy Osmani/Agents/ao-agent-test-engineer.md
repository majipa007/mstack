---
type: source-agent
author: Addy Osmani
pack: osmani
name: test-engineer
source_path: agents/test-engineer.md
upstream_commit: e997ac5
lines: 95
phase: testing-verification
invocation: user-only
tier: nice
cluster: "[[Cluster - TDD]]"
converges_into: ["[[mstack-test-first]]", "[[mstack-release-check]]"]
tags: [skill, agent, pack/osmani, phase/testing-verification, tier/nice]
updated: 26/11/2026
---

# test-engineer

> QA persona that picks the lowest test level that captures the behaviour, writes Prove-It failing tests for bugs and hands over without fixing.

## What it does

A leaf persona for test design, coverage-gap analysis and Prove-It tests. Outputs a coverage analysis with recommended tests and priorities.

## When it fires

User-driven. Spawned by `/ship` ([[ao-command-ship]]) for coverage-gap analysis, or invoked directly for test design or a Prove-It test. `/test` runs [[ao-test-driven-development]] in the main session and does not spawn it.

## How it works

1. Analyse the code and existing tests before writing.
2. Choose the level: pure logic → unit; crosses a boundary → integration; critical user flow → E2E.
3. For bugs, Prove-It: write a test that fails on current code, confirm it fails, report it ready for the fix. The persona does not fix.
4. Cover the scenario matrix: happy path, empty, boundary, error, concurrency.
5. Report current coverage, recommended tests and priority.

## Notable ideas

- "Pure logic, no I/O          → Unit test" (`agents/test-engineer.md:23`)
- "A test that never fails is as useless as a test that always fails" (`agents/test-engineer.md:89`)
- Concurrency row: "Rapid repeated calls, out-of-order responses" (`agents/test-engineer.md:57`)
- Fix-blind handover: the test writer is not the fixer.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Fix-blind Prove-It separates reproduction from repair | Does not use the mutation probe from [[ao-code-review-and-quality]] |
| Concurrency is an explicit scenario | JS-flavoured (`describe`/`it` template); priority tiers are generic |
| "Lowest level that captures the behaviour" is a good default | Duplicates the TDD skill in thinner form |

## Convergence

**Decision: NICE.** Two homes:

| Part | Goes into |
|---|---|
| Prove-It, fix-blind reproduction sub-agent | [[mstack-test-first]] and [[mstack-root-cause-analysis]] (repro before fix) |
| Scenario matrix incl. concurrency | [[mstack-test-first]] checklist |
| "Never fails = useless" | [[mstack-principle-test-behavior]] (fail for the intended reason) |
| Coverage-gap leaf in the fan-out | [[mstack-release-check]] (only when the skip heuristic says non-trivial) |
| Test-level ladder | [[mstack-test-first]], subordinate to MP's integration-first stance |

**Initiator step:** in [[mstack-flow-bug-fix]], [[mstack-start]] pre-ticks "failing repro test first (fix-blind)" before the fix step.

## Related

- Same pack: [[ao-test-driven-development]] · [[ao-ref-testing-patterns]] · [[ao-command-test]] · [[ao-command-ship]] · [[ao-agent-code-reviewer]] · [[ao-agent-security-auditor]] · [[_Addy Osmani]]
- Cluster: [[Cluster - TDD]]
- Other packs, same job: [[mp-tdd]] · [[ps-tdd]] · [[ps-principle-test-behavior-not-implementation]] · [[mp-diagnosing-bugs]]
