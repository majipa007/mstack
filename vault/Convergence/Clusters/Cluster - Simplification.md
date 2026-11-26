---
type: cluster
name: Simplification
cluster_no: 10
members: ["[[ao-code-simplification]]", "[[ao-command-code-simplify]]", "[[ps-no-comments]]", "[[ps-agent-comment-sicko]]", "[[ps-principle-laziness-protocol]]", "[[ps-principle-subtract-before-you-add]]", "[[ps-principle-minimize-reader-load]]", "[[ps-playbook-refactoring]]", "[[mp-codebase-design]]"]
base: "[[Delegated to Built-ins]] (built-in /simplify); [[ao-code-simplification]] was the analysis base"
target: ["[[Delegated to Built-ins]]", "[[mstack-principle-subtract-first]]", "[[mstack-principle-minimize-reader-load]]"]
tags: [cluster, cluster/simplification, phase/review]
updated: 26/11/2026
---

# Cluster - Simplification

> Reduce complexity without changing behaviour. The head-to-head picked Osmani's process with pstack's tests, but the final call (resolution C6) is: no mstack skill, delegate to Claude Code's built-in `/simplify`, and ship the pstack rules as principle files.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Addy Osmani | [[ao-code-simplification]] | 331 lines. Chesterton's Fence (incl. git blame), preserve exact behaviour, revert on red, Rule of 500 |
| Addy Osmani | [[ao-command-code-simplify]] | 23-line command invoking the skill above |
| pstack | [[ps-no-comments]] | 24 lines, user-only. Spawn Comment Sicko, act on accepted findings, offer encodings for constraint comments |
| pstack | [[ps-agent-comment-sicko]] | 32 lines. Persona that deletes comments it cannot prove after investigating |
| pstack | [[ps-principle-laziness-protocol]] | 10 lines. Smallest change that solves the problem |
| pstack | [[ps-principle-subtract-before-you-add]] | 18 lines. Sequence removal before construction |
| pstack | [[ps-principle-minimize-reader-load]] | 15 lines. Collapse forwarding layers; 30-second reader test |
| pstack | [[ps-playbook-refactoring]] | 16 lines. Pin the behaviour contract first, subtract, move in green steps, revert if reader load did not drop |
| Matt Pocock | [[mp-codebase-design]] | Deletion test ("If complexity vanishes, it was a pass-through") and Middle Man smell |

## Side-by-side procedure

| Element | [[ao-code-simplification]] | pstack principles + [[ps-playbook-refactoring]] | [[ps-no-comments]] |
|---|---|---|---|
| First step | Chesterton's Fence; "Check git blame" | Pin the behaviour contract; subtract before adding | Spawn Comment Sicko |
| Success test | "Would a new team member understand this faster?" (vague) | Can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds | Deletion count |
| Safety | Tests fail → revert; red flag if tests must change to pass | "Type check and lint are not a pin"; equivalence check on the real artefact | One-retry audit of the subagent |
| Scale | Rule of 500: above 500 lines, automate (codemods) | `build-the-lever` | n/a |

Quotes:

- "The test: can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds?" (`skills/principle-minimize-reader-load/SKILL.md:15`, pstack)
- "The Rule of 500: If a refactoring would touch more than 500 lines, invest in automation" (`skills/code-simplification/SKILL.md:171`, Osmani)
- "Imagine deleting the module. If complexity vanishes, it was a pass-through." (`skills/engineering/codebase-design/SKILL.md:63`, Matt)

Direct contradiction, comments you do not understand: Osmani says do not remove them (scope discipline during other work). pstack's comment-sicko treats `IMPORTANT` / `do not remove` as "scent, not conviction" (`agents/comment-sicko.md:26`) and deletes what it cannot prove. The clash is narrow: pstack deletes only inside an explicit user-invoked `/no-comments` pass, after tracing with `/why`, with an approval step for constraint comments.

## Best base

Analysis/02 picked [[ao-code-simplification]] (behaviour-preservation questions, Chesterton's Fence, revert on red, Rule of 500) with pstack's 30-second test as the success criterion. Analysis/06 C6 overrides that: the built-in `/simplify` is present in this harness and already does the job, so mstack ships **no simplification skill**. See [[Delegated to Built-ins]].

## Grafts

| Element | Source | Lands in |
|---|---|---|
| 30-second two-question reader test as the success criterion | [[ps-principle-minimize-reader-load]] | [[mstack-principle-minimize-reader-load]] (point `/simplify` callers at it) |
| Laziness + subtract-before-you-add + migrate-callers-then-delete merged into one rule ("subtract first, smallest diff") | [[ps-principle-laziness-protocol]], [[ps-principle-subtract-before-you-add]] | [[mstack-principle-subtract-first]]; L0 line in [[mstack-always-on]] |
| Deletion test and two-adapter rule | [[mp-codebase-design]] | [[mstack-principle-minimize-reader-load]] (shared rule stated once) |
| Chesterton's Fence and Rule of 500 | [[ao-code-simplification]] | one line each in [[mstack-principle-subtract-first]] |
| "Don't remove comments you don't fully understand" during normal work | Osmani `incremental-implementation` / `using-agent-skills` | [[mstack-always-on]] scope discipline |
| Pin-the-contract-first refactor procedure | [[ps-playbook-refactoring]] | no flow target; closest is [[mstack-principle-subtract-first]]. Logged in [[Gaps]] as a candidate `flow-refactor` |

## Rejected elements and why

- An mstack `simplify` skill: duplicates the built-in `/simplify` and would compete with its description ([[Delegated to Built-ins]]).
- [[ps-no-comments]] / [[ps-agent-comment-sicko]] as a default behaviour: deletes comments the user may rely on; comment-sicko's persona voice is dropped. If kept at all, it stays user-only and limited to the user's own diff. See [[Dropped]].
- Osmani's vague success test ("faster than the original"): replaced by the 30-second test.

## Converges into

- [[Delegated to Built-ins]]: `/simplify`.
- [[mstack-principle-subtract-first]], [[mstack-principle-minimize-reader-load]] (L3).
- [[mstack-always-on]]: "Subtract before you add; smallest diff that solves it. Out-of-scope findings: Noticed, not touching."

Initiator role ([[mstack-start]]): supplies `- [ ] Simplify pass (built-in /simplify)`, unticked by default, proposed after implementation when the diff grew past a threshold. A pure-refactor task has no dedicated flow yet; the initiator would need one (see open question 1).

## Open questions

1. Add a `mstack-flow-refactor` built on [[ps-playbook-refactoring]] (pin contract → subtract → green steps → reader-load check)? Not in the current target list; tracked in [[Gaps]].
2. Keep `/no-comments` as an optional L2, or drop it entirely?
3. Does a test double count as the second adapter (shared with [[Cluster - Architecture]])?

## Related

[[Cluster - Code Review]] · [[Cluster - Architecture]] · [[Cluster - Implementation]] · [[_Addy Osmani]] · [[_pstack]] · [[_Matt Pocock]]
