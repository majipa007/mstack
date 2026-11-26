---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: implement-spec
source_path: skills/engineering/implement-spec/SKILL.md
upstream_commit: 6f7f783
lines: 42
phase: implementation
invocation: user-only
tier: nice
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[mstack-implement]]", "[[mstack-ref-orchestration]]", "[[mstack-flow-multi-phase-plan]]"]
tags: [skill, pack/mattpocock, phase/implementation, tier/nice]
updated: 26/11/2026
---

# implement-spec

> User-only parallel orchestrator: implements a whole spec on one integration branch by scheduling tickets off a dependency-graph frontier, one fresh subagent and worktree per ticket.

## What it does

Takes the output of `/to-spec` and `/to-tickets` and drives it to a single integration branch with every ticket resolved. Tickets are a task graph, not a list; ready tickets form a **frontier** that background implementer subagents pick up concurrently. Roles are split: explorer, implementer, merger, fixer.

## When it fires

User only (`disable-model-invocation: true`, `allow_implicit_invocation: false`). Typed as `/implement-spec`. Requires a tracker configured by [[mp-setup-matt-pocock-skills]]; otherwise it tells the user to run that.

## How it works

1. Read the spec and tickets; build the task graph.
2. (Optional) Exploration subagent writes markdown notes to a directory **outside the repo** that every later subagent can read.
3. Create the integration branch. Open a draft PR only after the first merge (an empty branch cannot open one).
4. One fresh implementer subagent per ticket, each in its own worktree and branch: check base (reset if wrong), run `tdd`, merge the integration tip in before reporting done.
5. A merger subagent merges each finished ticket into the integration branch.
6. Re-check the frontier; start implementers for newly unblocked tickets.
7. Run `code-review` on the integration branch; fix all findings in one fresh implementer subagent.
8. Mark the draft PR ready, or close tickets the tracker's way.
9. Clean up worktrees.

## Notable ideas

- "The tickets are not a list of steps. They are a **task graph** with blocking relationships between them." (`skills/engineering/implement-spec/SKILL.md:13`)
- "Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits." (`skills/engineering/implement-spec/SKILL.md:17`)
- "Start every subagent with a fresh context window." (`skills/engineering/implement-spec/SKILL.md:15`)
- Practical git edge case: draft PR only "after the first merge in step 5 (a branch with no commits ahead of main can't open one)" (`:27`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Clearest parallel-agent recipe in the shard: frontier scheduling, worktree per ticket, separate merger | No conflict-resolution policy for the merger; no concurrency cap |
| Shared exploration notes keep implementers lean | No failure path for a stuck implementer or a wrong ticket |
| Review-then-single-fixer pass; no `implement`-style ordering defect | One review at the very end; a bad early ticket is caught only after everything merges |
| Context pointers over pasted prose | Hard-coupled to `/to-spec`, `/to-tickets` and Matt's tracker conventions; holds no execution *discipline* (`analysis/01` §4.2) |

## Convergence

**Decision:** merge as the **whole-spec mode** of [[mstack-implement]] (NICE tier, `00-SYNTHESIS.md` §4.1 and §5 row 6).

What goes where:
- **Frontier scheduling + worktree per ticket + merger subagent + single fresh fixer after review** → [[mstack-implement]] whole-spec mode.
- **Fresh context per subagent, context pointers not prose, explorer notes outside the repo, role separation** → [[mstack-ref-orchestration]] (alongside Osmani's depth ≤ 1 doctrine). Every subagent brief starts with the [[mstack-ref-worker]] pointer.
- **Spec → tickets → parallel build → review → close** as a reusable pipeline → [[mstack-flow-multi-phase-plan]].
- **Drop:** hard dependency on `/to-spec`/`/to-tickets`; accept any spec or ticket source, with local markdown issues (default) or the optional tracker adapter from [[mstack-setup]] as the task target.
- **Add in mstack:** a failure path (stuck implementer → mark ticket `blocked`, continue frontier), a concurrency cap, and an early review checkpoint after the first merged ticket. Optional fan-out for unrelated tasks stays in [[mstack-swarm]].

Pipeline role ([[mstack-start]]): offered when the classified task is a multi-ticket feature or epic; the initiator lists "implement (whole-spec, parallel)" as an unticked alternative to single-ticket mode so the user opts in to the token cost.

## Related

- Same pack: [[mp-implement]] · [[mp-to-spec]] · [[mp-to-tickets]] · [[mp-wayfinder]] · [[mp-tdd]] · [[mp-code-review]] · [[mp-setup-matt-pocock-skills]] · [[_Matt Pocock]]
- Cluster: [[Cluster - Implementation]]
- Same job elsewhere: [[ps-swarm]] · [[ps-playbook-multi-phase-plan]] · [[ps-playbook-autopilot-stack]] · [[ps-playbook-worktree-cleanup]] · [[ao-command-build]] · [[ao-planning-and-task-breakdown]] · [[ao-ref-orchestration-patterns]]
- mstack: [[mstack-implement]] · [[mstack-ref-orchestration]] · [[mstack-ref-worker]] · [[mstack-flow-multi-phase-plan]] · [[mstack-swarm]]
