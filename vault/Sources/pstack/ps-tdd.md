---
type: source-skill
author: Lauren Tan
pack: pstack
name: tdd
source_path: skills/tdd/SKILL.md
upstream_commit: b1fbf4b
lines: 42
phase: testing-verification
invocation: user-only
tier: must
cluster: "[[Cluster - TDD]]"
converges_into: ["[[mstack-test-first]]", "[[mstack-flow-bug-fix]]"]
tags: [skill, pack/pstack, phase/testing-verification, tier/must]
updated: 26/11/2026
---

# tdd

> A bug-fix-only TDD loop: make the bug executable as a failing regression test before touching production code, or skip the test when it would be a bad one.

## What it does

Turns a bug into a focused regression test that fails before the fix and passes after it. It is deliberately anti-dogmatic: TDD is a cost/benefit choice, with an explicit off-ramp to "closest useful verification" when a test would be expensive or brittle.

## When it fires

- `disable-model-invocation: true`. Reached by `/tdd` or by the `bug-fix` playbook.
- Description is restrictive: only when the user asks for TDD, a failing test or a regression test, or when the bug has "an obvious cheap local test target".
- `skills/poteto-mode/playbooks/bug-fix.md:11` routes here only "when the bug has a cheap local test path".

## How it works

1. Understand the bug: intended behaviour, current behaviour, affected path, smallest observable repro.
2. Choose the narrowest executable check already used for that code path. Do not invent a test harness from scratch.
3. Write the smallest failing test that encodes intended behaviour, not current implementation.
4. Run it and confirm it fails **for the intended reason**.
5. Make the smallest production fix that preserves nearby contracts.
6. Rerun and confirm it passes.
7. Final response reports evidence: failing-before check and its failure, passing-after run, or why failing-before evidence was impossible.

## Notable ideas

- Fail-for-the-right-reason gate: "If it passes or fails for an unrelated reason, correct the test or reproduction before editing the implementation." (`skills/tdd/SKILL.md:18`)
- Off-ramp: "Prefer no new test over a bad test." followed by a concrete list of what makes a test bad (mocks, implementation details, timing, expensive infra, throwaway). (`skills/tdd/SKILL.md:26`)
- Guardrail: "Do not change tests merely to match a wrong implementation." (`skills/tdd/SKILL.md:30`)
- Evidence-shaped reply instead of "fixed it" (`skills/tdd/SKILL.md:38-42`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Most pragmatic TDD stance of the three packs | Bug fixes only: no feature TDD, no red-green-refactor rhythm, no vertical slices |
| Clear definition of a "bad test" | Behaviour-over-implementation rule lives in a separate principle skill |
| Evidence-shaped final response is checkable | User-only, so it never fires on a pasted bug unless typed or routed |

## Convergence

**Decision: graft (MUST) into [[mstack-test-first]]; MP `tdd` is the body.** Per synthesis cluster 7, mstack TDD takes Matt's red-green-refactor and vertical slices for features, Osmani's description wording and Prove-It, and these pstack parts:

- Into [[mstack-test-first]]: the "fail for the intended reason" gate (step 4), the "Prefer no new test over a bad test" off-ramp with its bad-test list, the "do not change tests to match a wrong implementation" guardrail, and the evidence-shaped final response. This becomes the **bug-fix mode** of a two-mode skill.
- Into [[mstack-flow-bug-fix]]: the conditional routing ("cheap local test path → tdd; otherwise closest executable regression check"). The initiator offers "write failing regression test" as a pre-ticked checkbox for bugs with a cheap test target and unticked otherwise.
- Behaviour-not-implementation lives in [[mstack-principle-test-behavior]], not repeated here.
- Not kept: user-only invocation. mstack `tdd` is model-invoked (L1).

## Related

- pstack: [[ps-playbook-bug-fix]], [[ps-principle-test-behavior-not-implementation]], [[ps-principle-prove-it-works]], [[ps-principle-fix-root-causes]], [[ps-blast-radius]]
- Cluster: [[Cluster - TDD]]
- Matt Pocock: [[mp-tdd]], [[mp-diagnosing-bugs]]
- Addy Osmani: [[ao-test-driven-development]], [[ao-command-test]], [[ao-agent-test-engineer]], [[ao-ref-testing-patterns]]
- mstack: [[mstack-test-first]], [[mstack-root-cause-analysis]], [[mstack-flow-bug-fix]], [[mstack-start]]
