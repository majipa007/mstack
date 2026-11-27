---
type: source-command
author: Addy Osmani
pack: osmani
name: /test
source_path: .claude/commands/test.md
upstream_commit: e997ac5
lines: 20
phase: testing-verification
invocation: user-only
tier: nice
cluster: "[[Cluster - TDD]]"
converges_into: ["[[mstack-test-first]]", "[[mstack-flow-bug-fix]]"]
tags: [skill, command, pack/osmani, phase/testing-verification, tier/nice]
updated: 26/11/2026
---

# /test

> User-only TDD entry point: red-green-refactor for features, and the Prove-It pattern (reproduce the bug as a failing test before fixing) for bugs.

## What it does

Thin wrapper over [[ao-test-driven-development]] with two short recipes. For browser issues it also invokes [[ao-browser-testing-with-devtools]].

## When it fires

Only when the user types `/test` (`disable-model-invocation: true`). The underlying TDD skill is model-invoked and is where the eval-tuned description lives.

## How it works

**Features:** write failing tests for the expected behaviour → implement until they pass → refactor while green.

**Bugs (Prove-It):**

1. Write a test that reproduces the bug (must fail).
2. Confirm it fails.
3. Implement the fix.
4. Confirm it passes.
5. Run the full suite for regressions.

## Notable ideas

- The bug recipe in five steps (`.claude/commands/test.md:13-18`): the order is the whole point, and it is what the TDD description had to state outright before the skill would fire ("writes the failing test first and changes the function second, never the change alone", `skills/test-driven-development/SKILL.md:3`; measured in `evals/README.md:126`).
- Eval data on the skill behind this command: TDD firing on a pasted bug fell from 6/6 (CLI 2.1.283) to 1/12 (2.1.312) with an unchanged description (`evals/README.md:126`). A user-only command is the stable fallback when model routing drifts.

## Strengths / Weaknesses

- **Strengths:** Prove-It is the clearest one-screen statement of "reproduce before fix" in any pack.
- **Weaknesses:** refactor sits inside the loop, which conflicts with [[mp-tdd]] (refactor out of the loop; synthesis Q6 leans MP). No "fail for the intended reason" check (pstack [[ps-tdd]]). Adds little beyond the skill.

## Convergence

**Decision:** command not kept; content grafted.

| Part | Goes to |
|---|---|
| Prove-It five steps | [[mstack-test-first]] and as the "reproduce" step of [[mstack-flow-bug-fix]] |
| "Confirm it fails" | Strengthened to "fails for the intended reason" in [[mstack-test-first]] |
| Refactor inside the loop | [[Dropped]] (MP philosophy kept; refactor is a separate step) |
| Browser-issue hand-off | Optional web bundle, parked ([[Dropped]], Q8) |

**Initiator role:** for a bug task the initiator's default pipeline is diagnose → reproduce as a failing test → fix → full suite → review. The Prove-It steps are the middle three checkboxes of [[mstack-flow-bug-fix]].

## Related

- Same pack: [[ao-test-driven-development]] · [[ao-debugging-and-error-recovery]] · [[ao-browser-testing-with-devtools]] · [[ao-agent-test-engineer]] · [[ao-ref-testing-patterns]] · [[ao-command-build]] · [[_Addy Osmani]]
- Cluster: [[Cluster - TDD]]
- Other packs: [[mp-tdd]] · [[mp-diagnosing-bugs]] · [[ps-tdd]] · [[ps-principle-test-behavior-not-implementation]] · [[ps-playbook-bug-fix]]
