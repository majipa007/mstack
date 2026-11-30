---
type: mstack-target
name: mstack-test-first
aliases: [test-first, tdd, mstack-tdd]
formerly: mstack-tdd
layer: L1
status: built
invocation: user-only
sources: ["[[mp-tdd]]", "[[ao-test-driven-development]]", "[[ao-command-test]]", "[[ps-tdd]]", "[[ps-principle-test-behavior-not-implementation]]", "[[ao-ref-testing-patterns]]"]
cluster: "[[Cluster - TDD]]"
tags: [mstack, layer/L1, status/built, phase/testing-verification]
updated: 27/11/2026
---

> [!note] User-only since 30/11/2026
> Only `start` and `help` are model-invoked, so mstack never takes a request from another skill pack. Run it as `/mstack:test-first` or as a `start` step.

# mstack-test-first

> Red, then green, in vertical slices through public interfaces. The failing test is written first and must fail for the intended reason; the change comes second.

*Formerly `tdd`. Origin: Matt Pocock's tdd, Addy Osmani's test-driven-development, Addy Osmani's command-test, pstack's tdd and others.*

> [!success] Built 27/11/2026
> A close port of [[mp-tdd]], in `skills/test-first/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

The pasted-bug case is where the model most often skips the skill and edits the function directly. Osmani measured this: plain descriptions under-fire, and the TDD clause fell from 6/6 to 1/12 between CLI versions (`AO/evals/README.md:118-126`). So the description wording matters as much as the body.

## Fires on / stays quiet on

| Fires on | Stays quiet on |
|---|---|
| "add tests", "write a failing test for this bug" | A readability refactor with behaviour unchanged |
| Fixing a bug in pasted code, even with no mention of tests | "what broke" before a repro exists ([[mstack-root-cause-analysis]] first) |
| Changing behaviour of existing code | Prototype code ([[mstack-proof-of-concept]]) |

**Draft description:** "Test-driven development for features and bug fixes. Use when adding tests, fixing a bug or changing behaviour, even when the code is pasted inline and the request does not mention tests. The skill writes the failing test first and changes the function second, never the change alone."

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-tdd]] | Seam agreement; tautology rule ("Expected values must come from an independent source of truth"); no horizontal slicing; "Refactoring is not part of the loop. It belongs to the review stage" |
| Graft | [[ao-test-driven-development]] | Eval-tuned description; "Discover the Stack First ... Never assume a default like `npm test`"; Prove-It; fix-blind reproduction subagent; red flag "All tests pass" with none run |
| Merge | [[ao-command-test]] | Feature vs bug entry |
| Graft | [[ps-tdd]] | "Confirm it fails for the intended reason"; "Prefer no new test over a bad test"; reply contract |
| Principle | [[ps-principle-test-behavior-not-implementation]] | Two imagined edits → [[mstack-principle-test-behavior]] |
| Reference | [[ao-ref-testing-patterns]] | Real > fake > stub > mock; DAMP over DRY |

## Steps sketch

1. Discover the stack: find the real test command and runner. Never assume.
2. Seams: reuse those agreed in [[mstack-requirements]]; otherwise confirm the seam with the user once.
3. Red: one failing test through the public interface. Confirm it fails for the intended reason. Bug: Prove-It; optionally a fresh subagent writes the repro without knowing the fix.
4. Green: the smallest change that passes.
5. Next slice. Never write all tests first.
6. Keep a test only if breaking the behaviour fails it and changing internals does not (two imagined edits). No test beats a bad test.
7. Refactor happens in review ([[mstack-review]]), with tests re-run after each step.
8. Reply: failing-before output, passing-after output, or why failing-before was impossible.

## Open questions

1. Q6: Matt's integration-first vs Osmani's 80/15/5 pyramid. Lean: Matt.
2. Seam confirmation blocks the user. Skip when a spec recorded seams; otherwise ask once?
3. Fix-blind repro subagent: default on for bugs, or only for hard ones (cost)?
4. Re-measure the description on CLI 2.1.332 with built-ins present.

## Related

[[Cluster - TDD]] · [[mstack-root-cause-analysis]] · [[mstack-build]] · [[mstack-flow-bug-fix]] · [[mstack-principle-test-behavior]] · [[mstack-ref-definition-of-done]]
