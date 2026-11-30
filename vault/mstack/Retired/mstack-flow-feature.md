---
type: mstack-target
layer: L3
kind: flow
status: retired
name: flow-feature
planned_path: flows/feature.md
instantiated_by: "[[mstack-start]]"
built_from: ["[[ps-playbook-feature]]", "[[mp-ask-matt]]", "[[mp-grilling]]", "[[mp-to-spec]]", "[[mp-to-tickets]]", "[[mp-implement]]", "[[mp-implement-spec]]", "[[mp-code-review]]", "[[mp-pr]]", "[[ao-command-spec]]", "[[ao-command-plan]]", "[[ao-command-build]]", "[[ao-command-ship]]", "[[ao-incremental-implementation]]", "[[ao-ref-definition-of-done]]"]
cluster: "[[Cluster - Implementation]]"
tags: [mstack, layer/L3, kind/flow, status/retired]
updated: 26/11/2026
---

# flow: feature

> [!warning] Retired 27/11/2026
> Preset flows were replaced by dynamic pipelines: [[mstack-start]] builds each task's steps from its step menu. Kept as reference for the disciplines those steps carry.

> **You own the design. Plan, review, verify.** Add new behaviour, from a one-line ask to a feature release, with the planning depth scaled to the size.

Legend: `- [x]` default-on · `- [ ]` optional · **(locked)** the user cannot untick it (safety or org-policy gate). Each step reads: what → skill · **gate:** exit condition. The [[mstack-start]] copies this list, applies the variant, and asks the user to tick or untick before work starts.

## When the initiator picks it

| Signal | Example |
|---|---|
| New behaviour requested | "add an export button", "support SSO for the admin app", "build a CLI command for X" |
| A release or epic | "ship v2 of the onboarding flow" |
| Approved spec or ticket exists | "implement ticket #12" |
| **Not this flow** | broken behaviour → [[mstack-flow-bug-fix]]; a number to move → [[mstack-flow-hillclimb]]; many PRs or "plan only" → [[mstack-flow-multi-phase-plan]]; pixel-identical migration → [[mstack-flow-visual-parity]] |

## Variants (the initiator proposes one; the user can switch)

| Variant | Signals | What changes |
|---|---|---|
| **S: small** | 1-2 files, obvious approach | Untick grilling, spec, tickets, throughput checkpoint. Keep TDD, prove, review, commit. |
| **M: standard** (default list below) | One PR, some design | As listed |
| **L: large** | Several PRs, migration, cross-team | Replace spec + tickets with [[mstack-flow-multi-phase-plan]], then run this flow once per PR |
| **UI** | Screens, layout, interaction | Tick prototype (UI variants on the real route); add [[mstack-flow-visual-parity]] if restyling existing screens |
| **Unattended** | "run it overnight" after approval | Steps 9-14 run under [[mstack-flow-autonomous-run]] |
| **Infra / IaC** | Bicep, Terraform, pipelines | Tick security and idempotency steps; live network changes locked to human review ([[Gaps]] G2) |

## Steps (variant M)

**Begin**
- [x] 1. Write or pick up the plan file holding this confirmed checklist → [[mstack-start]] · **gate:** plan file exists
- [x] 2. Restate goal, user, smallest change and an **Out of scope** line → [[mstack-always-on]] · **gate:** user confirms the restate
- [x] 3. Grill the open frontier (facts found by the agent, decisions asked of the user) → [[mstack-deep-dive]] · **gate:** frontier empty
- [ ] 4. New or contested domain terms, or a decision worth an ADR → [[mstack-glossary]] · **gate:** glossary entry or ADR written
- [ ] 5. Version-dependent framework or API code → [[mstack-check-docs]] · **gate:** every API claim cited or marked `UNVERIFIED:`
- [ ] 6. A design fork you can settle by building → [[mstack-proof-of-concept]] (or [[mstack-compare-options]] for competing implementations) · **gate:** decision recorded; prototype thrown away
- [x] 7. Spec with Always / Ask first / Never boundaries and success criteria → [[mstack-requirements]] · **gate:** unambiguous user approval ("hedged is not approved")
- [x] 8. Vertical-slice tickets with blocking edges, as local markdown ticket files → [[mstack-task-list]] · **gate:** every slice is end-to-end and has a check

**Build**
- [x] 9. Throughput checkpoint: blocking first steps, independent workstreams, shared mutable state, smallest safe decomposition (`n/a: reason` allowed) → [[mstack-build]] · **gate:** four items written
- [x] 10. Implement slice by slice, test first, one commit per slice → [[mstack-build]] + [[mstack-test-first]] · **gate:** each slice red then green, committed alone; "Noticed, not touching" list kept
- [ ] 11. Delegate slices to fresh subagents (worktree each if parallel) → [[mstack-ref-worker]], [[mstack-principle-separate-before-serializing]] · **gate:** each brief starts with the worker line
- [ ] 12. Bar-lowering check (skipped tests, loosened asserts, widened types) → [[mstack-quality-bar]] · **gate:** none of the five moves in the diff

**Prove and review**
- [x] 13. Prove it on the matching surface → [[mstack-principle-prove-it-works]] · **gate:** real output shown; wrong surface is not a pass
- [x] 14. Review the range on Standards, Spec and Correctness axes → [[mstack-review]] · **gate:** findings fixed before the final commit
- [ ] 15. Contested design: adversarial review with run-proof → [[mstack-stress-test]] · **gate:** every kept finding reproduced by a run
- [ ] 16. Risky change: evidence ladder → [[mstack-impact-check]] · **gate:** "the one fact it's safe because of" named
- [ ] 17. Cleanup pass → built-in `/simplify` ([[Delegated to Built-ins]]) · **gate:** behaviour unchanged, tests green
- [x] 18. **(locked, conditional)** Org-policy gate: change touches production credentials, API keys, live firewall/network rules or personal data → [[mstack-ref-security]] · **gate:** human review recorded; PDPA items flagged for compliance

**Ship and learn**
- [x] 19. Definition of Done → [[mstack-ref-definition-of-done]] · **gate:** checklist ticked
- [x] 20. Commits and PR body (Why first, Verification with real output) → [[mstack-commit]] · **gate:** PR opened; step ticked in the plan file
- [ ] 21. Release: fan-out review, GO/NO-GO with rollback plan → [[mstack-release-check]] · **gate:** GO plus a human approval **(locked if it deploys)**
- [ ] 22. Recurring lesson → [[mstack-lessons]] · **gate:** lesson encoded as a check or dropped

## Reply contract

What was built; what was chosen and why (table for alternatives); the throughput checkpoint; evidence (commands and output); open decisions; plan-file status (steps ticked and open).

## Built from

- [[ps-playbook-feature]]: owner stance, throughput checkpoint, mandatory review separation (made optional here), "Verify on the matching surface".
- [[mp-ask-matt]] and Matt's chain [[mp-grilling]] → [[mp-to-spec]] → [[mp-to-tickets]] → [[mp-implement]] / [[mp-implement-spec]] → [[mp-code-review]] → [[mp-pr]].
- [[ao-command-spec]], [[ao-command-plan]], [[ao-command-build]] (single checkpoint, hedged is not approved, `Source spec:` stamp), [[ao-command-ship]], [[ao-incremental-implementation]], [[ao-ref-definition-of-done]].
- [[ps-arena]], [[ps-interrogate]], [[ps-blast-radius]], [[ps-playbook-opening-a-pr]].

## Open

- Planning ceremony depth (Q4): the S variant is the "skip planning for 1-2 obvious files" answer.
- How L2 steps run inside a flow (read by path vs user types the command): see [[mstack-ref-orchestration]] and [[mstack-start]].

## Related

[[mstack-flow-bug-fix]] · [[mstack-flow-multi-phase-plan]] · [[mstack-flow-autonomous-run]] · [[Cluster - Implementation]] · [[Cluster - Spec]] · [[Cluster - Tickets]]
