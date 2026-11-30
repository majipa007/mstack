---
type: mstack-target
layer: L3
kind: flow
status: retired
name: flow-bug-fix
planned_path: flows/bug-fix.md
instantiated_by: "[[mstack-start]]"
built_from: ["[[ps-playbook-bug-fix]]", "[[mp-diagnosing-bugs]]", "[[mp-tdd]]", "[[ao-debugging-and-error-recovery]]", "[[ao-test-driven-development]]", "[[ps-why]]", "[[ps-playbook-runtime-forensics]]", "[[ps-playbook-trace-forensics]]", "[[ps-playbook-perf-issue]]"]
cluster: "[[Cluster - Debugging]]"
tags: [mstack, layer/L3, kind/flow, status/retired]
updated: 26/11/2026
---

# flow: bug-fix

> [!warning] Retired 27/11/2026
> Preset flows were replaced by dynamic pipelines: [[mstack-start]] builds each task's steps from its step menu. Kept as reference for the disciplines those steps carry.

> **You own the diagnosis.** Reproduce with one red-capable command, find the mechanism with runtime evidence, land the failing test before the fix, verify on the same surface.

Legend: `- [x]` default-on · `- [ ]` optional · **(locked)** cannot be unticked. Each step: what → skill · **gate:** exit condition. The [[mstack-start]] classifies the **bug kind** first, ticks that route's extra steps, then shows the list for confirmation.

## When the initiator picks it

Pasted error or stack trace; "X is broken / throws / returns the wrong value"; "it used to work"; a failing test or CI job; a user report. Not for "make it faster" with no regression (→ [[mstack-flow-hillclimb]]) or "how does X work" (investigation, no flow yet: [[Gaps]]).

## Bug-kind routes

| Kind | Signals | Steps added or changed |
|---|---|---|
| **Crash / wrong output** (default) | Exception, wrong value | Base list |
| **Regression** | "used to work", started after a deploy | Tick 4 (history / bisect) |
| **Flaky / intermittent** | Passes on retry, timing, CI-only | Repro step becomes a repeat-run loop (N runs, failure rate); tick shared-state check ([[mstack-principle-separate-before-serializing]]) |
| **Performance regression** | Slower than before, timeouts | Repro is a measured number → [[mstack-kpi]] + [[mstack-principle-explain-the-number]]; sustained work → [[mstack-flow-hillclimb]] |
| **Security vulnerability** | Injection, auth bypass, leaked secret | Tick [[mstack-ref-security]] and built-in `security-review`; keep exploit detail out of public PR text; human review **(locked)** |
| **Data corruption** | Bad rows, duplicates, lost writes | Tick [[mstack-ref-idempotency]]; backup before any fix; data deletion and personal data need human review / PDPA flag **(locked)** |
| **UI / visual** | Layout broken, wrong render | Repro is a screenshot on the real route; restyle work → [[mstack-flow-visual-parity]] |
| **Config / infra / IaC** | Works locally, fails in Azure; pipeline breaks | `what-if` / `plan` before change; live firewall or network rule changes: human review **(locked)**; [[Gaps]] G2 |
| **Production incident** | Users affected now | Mitigate or roll back first ([[mstack-release-check]] rollback plan), then this flow; postmortem → [[mstack-lessons]]; [[Gaps]] G1 |
| **Cannot reproduce** | Only seen once, no logs | Instrument and wait; document conditions; ask the user only with a specific reason the surface cannot be reached |

## Steps (default route)

**Reproduce**
- [x] 1. Write or pick up the plan file holding this confirmed checklist → [[mstack-start]] · **gate:** plan file exists
- [x] 2. Restate the user's exact symptom: expected vs actual → [[mstack-always-on]] · **gate:** one-line symptom confirmed
- [x] 3. Build a red-capable loop: one command, already run, that asserts this symptom → [[mstack-root-cause-analysis]] · **gate:** command and its red output shown (no command, no diagnosis)
- [ ] 4. History: when did it start (`git log`, bisect, PR archaeology) → [[mstack-root-cause-analysis]] · **gate:** first bad change named, or "not a regression"

**Diagnose**
- [x] 5. Binary-search hypotheses with runtime evidence → [[mstack-root-cause-analysis]] · **gate:** the surviving mechanism is confirmed by a run, not by reading
- [ ] 6. Two failed fixes on one premise → [[mstack-principle-attack-the-premise]] · **gate:** premise written and tested
- [ ] 7. Live process or trace evidence needed → forensics references in [[mstack-root-cause-analysis]] · **gate:** cited diagnosis
- [ ] 8. Fix crosses a function boundary: settle the shape → [[mstack-glossary]] · **gate:** shape chosen

**Fix**
- [x] 9. Failing test that goes red for the intended reason, committed before the fix → [[mstack-test-first]] · **gate:** red test commit exists (skip only when a test would be expensive or unclear, with reason)
- [x] 10. Smallest fix the evidence justifies; revert anything a refuted hypothesis motivated; fix every instance of the pattern → [[mstack-principle-fix-root-causes]] · **gate:** legitimacy test answered
- [ ] 11. Delegate the fix to a fresh subagent → [[mstack-ref-worker]] · **gate:** brief starts with the worker line

**Prove and ship**
- [x] 12. Verify on the same surface: the step-3 command is now green → [[mstack-principle-prove-it-works]] · **gate:** failing-then-passing output shown
- [x] 13. Review the diff → [[mstack-review]] · **gate:** findings fixed
- [ ] 14. Contested fix → [[mstack-stress-test]] · **gate:** findings proved by runs
- [x] 15. **(locked, conditional)** Org-policy gate for credentials, keys, live network rules or personal data → [[mstack-ref-security]] · **gate:** human review recorded
- [x] 16. Definition of Done → [[mstack-ref-definition-of-done]] · **gate:** ticked
- [x] 17. Commit and PR, failing-then-passing output under Verification → [[mstack-commit]] · **gate:** PR opened; step ticked in the plan file
- [ ] 18. The cheap always-on signal that would have shown this at first look (log line, metric, assertion) → [[mstack-principle-fix-root-causes]] · **gate:** proposed or added
- [ ] 19. Recurring bug class → guard → [[mstack-lessons]] · **gate:** new check fails on this bug's history

## Reply contract

What was broken, root cause (mechanism), the fix, how it was verified, failing-then-passing output verbatim (redacted).

## Built from

- [[ps-playbook-bug-fix]]: reproduce yourself, binary search, failing repro lands first, reply contract.
- [[mp-diagnosing-bugs]]: the red-capable Phase 1 gate: "No red-capable command, no Phase 2." (`skills/engineering/diagnosing-bugs/SKILL.md:66`)
- [[mp-tdd]], [[ao-test-driven-development]] (Prove-It), [[ps-tdd]].
- [[ao-debugging-and-error-recovery]]: untrusted error output, non-reproducible tree.
- [[ps-why]] (history), [[ps-playbook-runtime-forensics]], [[ps-playbook-trace-forensics]], [[ps-playbook-perf-issue]] (perf route).

## Related

[[mstack-flow-feature]] · [[mstack-flow-hillclimb]] · [[Cluster - Debugging]] · [[Cluster - TDD]]
