---
type: mstack-target
layer: L3
kind: flow
status: retired
name: flow-autonomous-run
planned_path: flows/autonomous-run.md
instantiated_by: "[[mstack-start]]"
built_from: ["[[ps-playbook-autonomous-run]]", "[[ao-command-build]]", "[[ps-playbook-autopilot-full]]", "[[ps-playbook-autopilot-stack]]", "[[ps-ketchup]]", "[[ps-principle-never-block-on-the-human]]", "[[ao-doubt-driven-development]]", "[[mp-implement-spec]]"]
cluster: "[[Cluster - Implementation]]"
tags: [mstack, layer/L3, kind/flow, status/retired, org-policy]
updated: 26/11/2026
---

# flow: autonomous-run

> [!warning] Retired 27/11/2026
> Preset flows were replaced by dynamic pipelines: [[mstack-start]] builds each task's steps from its step menu. Kept as reference for the disciplines those steps carry.

> **You own the exit condition.** Define done as a checkable predicate, get one explicit approval, then drive to it without stopping, except at the pause list.

Legend: `- [x]` default-on · `- [ ]` optional · **(locked)** cannot be unticked. Each step: what → skill · **gate:** exit condition.

## When the initiator picks it

"Keep going until it's done", "run this overnight", "fix CI until green", "implement all the tickets", "merge all N PRs". Usually a **wrapper**: the user approves a spec and tickets from [[mstack-flow-feature]] or [[mstack-flow-multi-phase-plan]], then the build steps run under this flow. Also wraps [[mstack-flow-hillclimb]] for its wake mechanism.

Precondition: an approved spec or plan file at a known path. No plan → run the planning steps of the feature flow first.

## Steps

**Before the run**
- [x] 1. Write or pick up the plan file holding this confirmed checklist; ticket files link to it as parent → [[mstack-start]] · **gate:** plan file exists
- [x] 2. State the exit condition as a checkable predicate (tests green, repro fixed, all N PRs merged, pixel diff zero) → [[mstack-build]] · **gate:** predicate is a command or observation that can pass or fail
- [x] 3. Plan stamped with its source spec; never silently run a plan made from a different spec; never overwrite an incomplete plan → [[mstack-build]] · **gate:** `Source spec:` line matches
- [x] 4. **(locked)** Single checkpoint: present the full plan and wait for an unambiguous yes. "Looks reasonable" or "I guess" is not approval → [[mstack-build]] · **gate:** explicit go recorded
- [x] 5. Pick the wake mechanism: an event watcher (CI, merge) or a fixed heartbeat → built-in `/loop` ([[Delegated to Built-ins]]) · **gate:** mechanism stated

**Each iteration**
- [x] 6. Smallest change the evidence justifies; verify against the predicate; commit if it advanced (`git add <files>`, one commit per unit); discard what didn't help → [[mstack-build]] + [[mstack-test-first]] + [[mstack-principle-sequence-verifiable-units]] · **gate:** unit green before the next
- [x] 7. Checkpoint row per iteration: what changed, did the predicate move → trail format from [[mstack-figure-it-out]] · **gate:** row written
- [x] 8. Mid-run discoveries that support the goal (flaky check, broken tool, related bug) are yours; fix them in their own PR, then return to the predicate → [[mstack-always-on]] · **gate:** side fix isolated
- [x] 9. **(locked)** Pause list: stop and report before anything `git revert` cannot undo, deploys, data deletion, force-push, external messages, and org-policy items (production credentials, API keys, live firewall/network rules, personal-data retention, cross-border transfer, third-party sharing) → [[mstack-ref-worker]] · **gate:** no such action taken unattended
- [ ] 10. High-risk task (auth, payments, destructive migration): doubt pass and sign-off → [[mstack-review]] (doubt step) · **gate:** sign-off recorded
- [x] 11. A plateau is not a stop; pivot. Never relax the predicate → [[mstack-quality-bar]] · **gate:** predicate text unchanged since step 2

**After the run**
- [x] 12. Independent verification: a fresh-context reviewer that did not write the code → [[mstack-review]] · **gate:** verdict per PR
- [ ] 13. Bar-lowering scan over the whole range → [[mstack-quality-bar]] · **gate:** none of the five moves
- [x] 14. Definition of Done → [[mstack-ref-definition-of-done]]
- [x] 15. Commits and PRs → [[mstack-commit]] · **gate:** PRs open; steps ticked in the plan file
- [x] 16. Catch-up reply for a human returning cold → reply contract below
- [ ] 17. Context running low or user says stop → [[mstack-flow-pause-safely]]

## Reply contract

Exit condition and its final state; iterations run; what landed (PR links); what was discarded and why; side fixes; anything paused on the pause list, waiting for a human.

## Built from

- [[ps-playbook-autonomous-run]] (base): predicate first, wake mechanism, never relax the predicate, plateau is not a stop.
- [[ao-command-build]]: the contract. "Treat hedged responses ("looks reasonable", "I guess") as **not** approved." (`.claude/commands/build.md:35`); `Source spec:` stamp; never `git add -A`; stop at the `git revert` limit.
- [[ps-playbook-autopilot-full]], [[ps-playbook-autopilot-stack]]: principles only (one owner per PR, independent verifier).
- [[ps-ketchup]]: catch-up reply shape. [[ps-principle-never-block-on-the-human]]: proceed on reversible work. [[ao-doubt-driven-development]]: sign-off on high-risk tasks. [[mp-implement-spec]]: ticket frontier.

## Open

Q5: how much pstack-style autonomy for overnight runs (e.g. "don't ask before committing")? The locked pause list holds regardless.

## Related

[[mstack-flow-feature]] · [[mstack-flow-pause-safely]] · [[mstack-ref-orchestration]] · [[Cluster - Implementation]]
