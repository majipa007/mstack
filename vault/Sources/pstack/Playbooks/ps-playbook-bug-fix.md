---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Bug fix
source_path: skills/poteto-mode/playbooks/bug-fix.md
upstream_commit: b1fbf4b
lines: 15
phase: debugging
invocation: by-reference
tier: must
cluster: "[[Cluster - Debugging]]"
converges_into: ["[[mstack-flow-bug-fix]]", "[[mstack-root-cause-analysis]]"]
tags: [skill, playbook, pack/pstack, phase/debugging, tier/must]
updated: 26/11/2026
---

# Bug fix

> Reproduce on the real surface, binary-search the cause with runtime evidence, land the failing repro before the fix, verify on the same surface.

## What it does

The step list `/poteto-mode` copies into the todo list when the task is "something is broken". The lead agent plans, reviews and verifies; investigation and the fix are delegated to subagents. Every shipped line must trace to runtime evidence.

## When it fires

Read by path from `/poteto-mode` when the hub classifies the task as a bug. Never fires on its own (playbooks are not skills, no slash command).

## How it works

1. Reproduce it yourself on the matching surface via a control skill. Ask the user only with a stated reason the surface cannot be reached; otherwise synthesize the trigger or instrument until it fires.
2. Binary-search the cause: list hypotheses, seed with a subsystem trace and the `why` skill (regression history), take the split that cuts the most space, eliminate with runtime evidence. Confirm the surviving *mechanism* before planning.
3. Plan the fix. Crossing a function boundary means `architect` first. Delegate implementation to a subagent with a specific scope.
4. Verify on the same surface. "Inconclusive" or wrong-surface is not a pass.
5. Stage commits so the failing repro lands before the fix (`tdd` cadence when a cheap local test exists; skip when expensive or unclear).
6. Run Opening a PR.

Reply contract: broken, root cause, fix, verification, failing-then-passing output verbatim.

## Notable ideas

- "Belt-and-suspenders that "might help" is a hypothesis, not a fix. It does not ship." (`skills/poteto-mode/playbooks/bug-fix.md:5`)
- "When evidence refutes a hypothesis, revert what it motivated." (`bug-fix.md:5`)
- "Unit tests show branch behavior, not bug absence." (`bug-fix.md:10`)
- Commit order as evidence: the failing repro is visible in history before the fix (`bug-fix.md:11`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Reproduce-yourself rule removes "please try again" round-trips | No checkable gate for the repro (Matt's "red-capable command" gate is sharper) |
| Revert-what-refuted-hypotheses-motivated keeps diffs honest | Hard-codes a model slug (`claude-opus-5-5-xhigh-fast`) and Cursor `/loop` |
| Failing-repro-first commit order | Mandatory delegation is costly for small bugs |
| Fixed reply contract with verbatim output | Depends on Cursor-team-kit control skills |

## Convergence

**Decision: MUST, becomes [[mstack-flow-bug-fix]]; discipline grafted into [[mstack-root-cause-analysis]].**

- Steps 1-2 (reproduce yourself, binary-search, confirm mechanism) graft onto Matt's `diagnosing-bugs` loop-first gate inside [[mstack-root-cause-analysis]]. Matt stays the base because his Phase 1 completion criterion is checkable.
- "Belt-and-suspenders is a hypothesis" and "revert what it motivated" go into [[mstack-principle-fix-root-causes]].
- Step 5 commit order goes into [[mstack-test-first]] (failing test first) and [[mstack-principle-sequence-verifiable-units]].
- Step 6 becomes the terminal [[mstack-commit]] step.
- Reply contract is kept verbatim in shape for the flow file.
- Dropped: model slug, Cursor `/loop`, mandatory delegation (made optional in the flow).

## As an mstack flow

Initiator route: **bug fix**. Cues: pasted error or stack trace, "X is broken", "why does this throw", regression after a change. Sub-routes the initiator can propose: *regression* (add history step), *flaky* (add repeat-run step), *perf* (hand to [[ps-playbook-perf-issue]] path), *prod incident* (flag [[Gaps]] G1).

- [x] Restate the symptom and the smallest fix that would meet it → [[mstack-always-on]]
- [x] Reproduce on the real surface with one red-capable command → [[mstack-root-cause-analysis]]
- [ ] Regression history (git log / PR archaeology) for "it used to work" → [[mstack-root-cause-analysis]]
- [x] Binary-search hypotheses with runtime evidence, confirm the mechanism → [[mstack-root-cause-analysis]]
- [ ] Two failed fixes on one premise: test the premise → [[mstack-principle-attack-the-premise]]
- [ ] Fix crosses a function boundary: settle the shape first → [[mstack-glossary]]
- [x] Write the failing test, commit it before the fix → [[mstack-test-first]]
- [x] Smallest fix the evidence justifies; revert anything a refuted hypothesis motivated → [[mstack-principle-fix-root-causes]]
- [x] Verify on the same surface (original repro now passes) → [[mstack-principle-prove-it-works]]
- [ ] Delegate the fix to a fresh subagent with the worker contract → [[mstack-ref-worker]]
- [ ] Contested fix: run-proof adversarial review → [[mstack-stress-test]]
- [x] Review the diff → [[mstack-review]]
- [x] Commit and PR body (failing-then-passing output in Verification) → [[mstack-commit]]
- [ ] Recurring bug class: turn into a guard → [[mstack-lessons]]

## Related

- Siblings: [[ps-playbook-runtime-forensics]] · [[ps-playbook-trace-forensics]] · [[ps-playbook-perf-issue]] · [[ps-playbook-opening-a-pr]] · [[ps-playbook-feature]] · [[_pstack]]
- pstack skills: [[ps-why]] · [[ps-architect]] · [[ps-interrogate]] · [[ps-tdd]] · [[ps-principle-fix-root-causes]] · [[ps-principle-attack-the-premise]] · [[ps-principle-sequence-verifiable-units]]
- Cluster: [[Cluster - Debugging]]
- Other packs: [[mp-diagnosing-bugs]] · [[mp-tdd]] · [[ao-debugging-and-error-recovery]] · [[ao-test-driven-development]]
