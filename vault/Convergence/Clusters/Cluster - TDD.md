---
type: cluster
name: TDD
cluster_no: 7
members: ["[[mp-tdd]]", "[[ao-test-driven-development]]", "[[ao-command-test]]", "[[ao-agent-test-engineer]]", "[[ao-ref-testing-patterns]]", "[[ps-tdd]]", "[[ps-principle-test-behavior-not-implementation]]"]
base: "[[mp-tdd]]"
target: ["[[mstack-test-first]]", "[[mstack-principle-test-behavior]]"]
tags: [cluster, cluster/tdd, phase/testing-verification]
updated: 26/11/2026
---

# Cluster - TDD

> Failing test first, then the change. Matt's short body is the base; Osmani supplies the only measured trigger wording plus Prove-It and Discover-the-Stack; pstack supplies the test-quality gates.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-tdd]] | 38 lines + `tests.md` + `mocking.md`. Agree seams with the user, red before green, refactor belongs to review, tautological-test rule |
| Addy Osmani | [[ao-test-driven-development]] | 400 lines. Red-green-refactor for any behaviour change, Discover the Stack First, Prove-It pattern for bugs, eval-tuned description |
| Addy Osmani | [[ao-command-test]] | 20-line command invoking the skill above |
| Addy Osmani | [[ao-agent-test-engineer]] | Test-writing persona |
| Addy Osmani | [[ao-ref-testing-patterns]] | Reference: real > fake > stub > mock, DAMP over DRY, pyramid |
| pstack | [[ps-tdd]] | 42 lines, user-only, bug fixes only. Narrowest check, confirm it fails for the intended reason, prefer no test over a bad one |
| pstack | [[ps-principle-test-behavior-not-implementation]] | 16 lines. Two imagined edits: break the behaviour (test must fail), change internals (test must pass) |

## Side-by-side procedure

| Element | [[mp-tdd]] | [[ao-test-driven-development]] | [[ps-tdd]] |
|---|---|---|---|
| Scope | Features and bugs | Any logic, bug or behaviour change | Bug fixes with a cheap local test target |
| Trigger | Model-invoked, plain description | Model-invoked; "even when the code is pasted inline" clause | User-only |
| Before first test | Write down seams, confirm with the user | Discover the stack; never assume `npm test` | Choose the narrowest executable check |
| Red | Red before green | "A test that passes immediately proves nothing" | Confirm it fails for the intended reason |
| Refactor | Not in the loop; belongs to review | Step 3 of the cycle | n/a |
| Test quality | Tautological anti-pattern: expected values from an independent source | Real > fake > stub > mock; DAMP | "Prefer no new test over a bad test" |
| Bug pattern | Via diagnosing-bugs | Prove-It; subagent writes the repro without knowing the fix | Whole skill |
| Report | None | Verification checklist | Name the failing-before test and its failure |

Quotes:

- "**Refactoring is not part of the loop.** It belongs to the review stage" (`skills/engineering/tdd/SKILL.md:38`, Matt)
- "Prefer no new test over a bad test." (`skills/tdd/SKILL.md:26`, pstack)
- "This separation ensures the test is written without knowledge of the fix" (`skills/test-driven-development/SKILL.md:359`, Osmani)

## Best base

[[mp-tdd]] body (resolution C7): short, seam agreement, tautological-test rule, horizontal-slicing anti-pattern. Osmani's description wording is the trigger, because it is the only one with measured fire rates.

## Grafts

| Element | Source | Lands in |
|---|---|---|
| Description clause "even when the code is pasted inline and the request does not mention tests", plus a sentence stating what the skill does ("writes the failing test first ... never the change alone") | [[ao-test-driven-development]] | [[mstack-test-first]] description |
| "Discover the Stack First" (find the real test command) | [[ao-test-driven-development]] | [[mstack-test-first]] step 1 |
| Prove-It pattern + fix-blind reproduction subagent | [[ao-test-driven-development]] | [[mstack-test-first]] bug branch; [[mstack-root-cause-analysis]] Phase 5 |
| "Confirm it fails for the intended reason" | [[ps-tdd]] | [[mstack-test-first]] red step |
| "Prefer no new test over a bad test" + the bad-test list | [[ps-tdd]] | [[mstack-test-first]] quality gate |
| Two imagined edits as the keep-or-delete rule for every test | [[ps-principle-test-behavior-not-implementation]] | [[mstack-principle-test-behavior]]; check inside [[mstack-test-first]] |
| Evidence-shaped reply: failing-before, passing-after, or why failing-before was impossible | [[ps-tdd]] | [[mstack-test-first]] reply contract |
| Checkable red flags: "All tests pass" but none ran; same test command twice with no code change between | [[ao-test-driven-development]] | [[mstack-test-first]] |
| Mocking at boundaries only | [[mp-tdd]] `mocking.md`, [[ao-ref-testing-patterns]] | [[mstack-principle-test-behavior]] |

Eval caveat (`evals/README.md:116-130`, Osmani): the clause took TDD prompts from 6/24 to 19/24 on Claude Code 2.1.283, but the same clause fired 1/12 on 2.1.312 until a "what the skill does" sentence was added. The user runs 2.1.332. Re-measure; do not inherit the numbers.

## Rejected elements and why

- Refactor inside the loop ([[ao-test-driven-development]]): Matt's reason (the implementer has the most context pressure) is consistent across his pack. Refactor stays in review; Osmani's "run tests after every refactor step" applies there.
- Seam confirmation always blocking on the user ([[mp-tdd]]): keep it only when [[mstack-requirements]] did not already record seams.
- Bug-fix-only scope and user-only trigger ([[ps-tdd]]): too narrow; Osmani's scope with pstack's quality gates.
- Long TS examples, pyramid percentages (80/15/5) and browser section ([[ao-test-driven-development]]): move to [[ao-ref-testing-patterns]]-style references, not the skill body.

## Converges into

- [[mstack-test-first]] (L1, model-invoked).
- [[mstack-principle-test-behavior]] (L3).
- [[mstack-always-on]] line: "Tests assert observable behaviour; expected values come from the requirement, not the code under test."

Initiator role ([[mstack-start]]): supplies `- [ ] Failing test first (tdd)`. Draft default: pre-ticked in [[mstack-flow-bug-fix]] (when a cheap local seam exists) and [[mstack-flow-feature]]; the initiator shows the seam it plans to test in the checkbox label so the user can correct it.

## Open questions

1. Q6: TDD philosophy. Matt (integration-first through public interfaces, refactor out of the loop) vs Osmani (pyramid, refactor in the loop). Lean: Matt.
2. Fires/stays-quiet eval pair for [[mstack-test-first]] on 2.1.332 with the installed `mattpocock-skills:tdd` and built-ins competing. Not yet measured.
3. Should the fix-blind repro subagent be default or opt-in (token cost)?

## Related

[[Cluster - Debugging]] · [[Cluster - Implementation]] · [[Cluster - Definition of Done]] · [[Cluster - Spec]] · [[_Matt Pocock]] · [[_Addy Osmani]] · [[_pstack]]
