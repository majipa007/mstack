---
type: mstack-target
layer: L3
kind: reference
status: draft
name: ref-orchestration
planned_path: references/orchestration.md
merged_from: ["[[ao-ref-orchestration-patterns]]", "[[ps-principle-guard-the-context-window]]", "[[mp-implement-spec]]", "[[ao-command-ship]]", "[[ps-swarm]]"]
cluster: "[[Cluster - Routing]]"
tags: [mstack, layer/L3, kind/reference, status/draft]
updated: 26/11/2026
---

# reference: orchestration

> How mstack spawns and combines agents: the user (or one flow) is the orchestrator, depth is at most 1, and bulk work goes to subagents while summaries stay in the main thread.

## Doctrine

1. **The user or a slash command orchestrates.** "Personas do not invoke other personas." (`references/orchestration-patterns.md:5`)
2. **Depth at most 1:** command → leaf agents; the merge happens in the main session. Claude Code enforces it: "Subagents cannot spawn other subagents" (`orchestration-patterns.md:145`).
3. **Fan-out with merge** only when each leaf finds a different *kind* of thing (e.g. [[mstack-release-check]]: code, security, test reviewers).
4. **Fresh context, pointers not prose:** pass file paths and the spec path, not a paraphrase. Every brief starts with the [[mstack-ref-worker]] line.
5. **Guard the context window:** route large reads, logs and transcripts to a subagent; keep the reduced result in the main thread.
6. **Research isolation:** use the built-in `Explore` subagent rather than a custom research persona (`orchestration-patterns.md:113`).
7. **Parallel writers** get separate worktrees ([[mstack-principle-separate-before-serializing]]); a frontier of ready tickets drives concurrency ([[mp-implement-spec]]).

## Anti-patterns, and why the initiator is not one of them

Osmani lists four anti-patterns. Two look like [[mstack-start]] at first glance:

| Anti-pattern | Osmani's objection | How the initiator avoids it |
|---|---|---|
| A. Router persona | Pure routing, two paraphrasing hops, about 2x tokens | The initiator runs **in the main session**, once per task, and produces a checklist, not a hand-off. Steps call L1 skills directly. |
| C. Sequential orchestrator that paraphrases | "Loses the human checkpoints that catch wrong-direction work" (`orchestration-patterns.md:321`) | The user confirms the step list via checkboxes before work starts, and approval gates (spec, plan, ship GO) stay in the flow. No step runs in a subagent that summarises for the next. |
| B. Persona calls persona | Lossy chain, hidden cost | Leaf reviewers recommend follow-ups; they never spawn them. |
| D. Deep trees | Latency, lost context | Depth 1, enforced by the harness. |

Open design point for the initiator: a user-only skill cannot call another user-only skill (`MP/.agents/invocation.md:8`). Flows therefore either read L2 skill files by path (pstack pattern) or ask the user to type the next command. See [[mstack-start]].

## Merged from

| Source | What it contributes |
|---|---|
| [[ao-ref-orchestration-patterns]] (base) | Doctrine, anti-patterns, decision flow, Claude Code specifics |
| [[ps-principle-guard-the-context-window]] | Route bulk to subagents; summaries in the main thread |
| [[mp-implement-spec]] | Ticket frontier, worktrees, merger |
| [[ao-command-ship]] | Worked fan-out-with-merge example |
| [[ps-swarm]] | Costly fan-out; when it earns its tokens |

## Used by

[[mstack-start]] · [[mstack-build]] · [[mstack-herd]] · [[mstack-compare-options]] · [[mstack-review]] · [[mstack-release-check]] · [[mstack-flow-feature]] · [[mstack-flow-autonomous-run]].

## Related

[[mstack-ref-worker]] · [[Cluster - Routing]]
