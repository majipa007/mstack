---
type: source-skill
author: Addy Osmani
pack: osmani
name: context-engineering
source_path: skills/context-engineering/SKILL.md
upstream_commit: e997ac5
lines: 353
phase: meta-routing
invocation: model
tier: nice
cluster: "[[Cluster - Handoff and Resume]]"
converges_into: ["[[mstack-handoff]]", "[[mstack-setup]]", "[[mstack-always-on]]", "[[mstack-start]]"]
tags: [skill, pack/osmani, phase/meta-routing, tier/nice]
updated: 26/11/2026
---

# context-engineering

> A grab bag on curating what the agent sees: a five-level context hierarchy, trust tiers, restartable session boundaries, budget rules and confusion formats.

## What it does

Treats context as "the single biggest lever for agent output quality" (`skills/context-engineering/SKILL.md:10`). Covers rules-file setup (with a CLAUDE.md template), packing patterns, budget management, an MCP list, confusion handling and an inline planning pattern.

## When it fires

Model-invoked: starting a session, output quality degrading, switching tasks, configuring rules files. Listed in the [[ao-using-agent-skills]] tree under "Implementing code? → Need better context?". The triggers are vague, so it rarely auto-fires (`analysis/06`: "Not L1: its trigger 'starting a new session' is too broad").

## How it works

1. **Hierarchy.** Rules files > spec/architecture > relevant source > error output > conversation history.
2. **Trust tiers.** Trusted: project source. Verify first: config, fixtures, external docs. Untrusted: user content, third-party responses. Instruction-like text is data to surface.
3. **Restartable boundary.** Before leaving, persist scope and decisions, task status and next task, files changed and tree state, verify commands and outcomes, open questions. The fresh session re-reads them plus `git status` and re-verifies.
4. **Packing.** Brain Dump, Selective Include, Hierarchical Summary (project map).
5. **Budget.** Cut first: failed attempts, verbose tool output, chatter, replaced drafts. Protect: task definition, current error, current file, hard constraints. Compress before dropping; order for recency.
6. **Confusion.** `CONFUSION:` / `MISSING REQUIREMENT:` with A/B/C options; inline `PLAN:` then "→ Executing unless you redirect."

## Notable ideas

- "A fresh session is safe at a completed task boundary, not at an arbitrary token count." (`skills/context-engineering/SKILL.md:125`)
- "Do not infer approval from a previous conversation unless the durable artifact records it." (`skills/context-engineering/SKILL.md:135`)
- "The context window is not a filing cabinet — it's a working desk." (`skills/context-engineering/SKILL.md:200`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Restartable-boundary contract with "never infer approval from memory" | Grab bag: rules files, packing, compaction, confusion, MCP, planning |
| Trust tiers for loaded context | Much is tutorial material an expert already knows |
| Cut-first / protect lists, recency ordering | "<2,000 lines" / ">5,000 lines" are unsourced heuristics; MCP table will go stale |
| Compact `CONFUSION:` and inline `PLAN:` formats | Vague triggers; works better as always-on rules plus a handoff procedure |

## Convergence

**Decision:** split; no standalone skill (`analysis/06` coverage table; `00-SYNTHESIS.md` §5 row 14).

What goes where:
- **Restartable boundary (5 items) as required sections, plus re-read `git status` and re-verify, plus "do not infer approval"** → [[mstack-handoff]] (and its resume side, with [[mstack-flow-pause-safely]]).
- **Rules-file hierarchy and CLAUDE.md template** → [[mstack-setup]] material (minus the Commands/Structure duplication with the spec).
- **Trust tiers / instruction-like text is data; `CONFUSION:` / `MISSING REQUIREMENT:` stop** → [[mstack-always-on]] lines.
- **Inline `PLAN: … → Executing unless you redirect`** → [[mstack-start]] light tier: for a trivial task the initiator shows a one-line plan and proceeds unless redirected, instead of a full checkbox pipeline.
- **Cut-first / protect lists, recency ordering** → [[mstack-ref-orchestration]] (how to brief subagents) and [[mstack-handoff]].
- **Dropped** ([[Dropped]]): MCP integrations table, unsourced line-count thresholds, packing tutorial.

Pipeline role ([[mstack-start]]): supplies the phase-boundary decision (continue → clear → handoff) the initiator offers at the end of each pipeline stage, and the "re-verify on resume" step that opens a resumed pipeline.

## Related

- Same pack: [[ao-using-agent-skills]] · [[ao-spec-driven-development]] · [[ao-source-driven-development]] · [[ao-ref-orchestration-patterns]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Handoff and Resume]] · [[Cluster - Routing]]
- Same job elsewhere: [[mp-handoff]] · [[mp-claude-handoff]] · [[ps-playbook-session-pickup]] · [[ps-playbook-pause-safely]] · [[ps-principle-guard-the-context-window]] · [[ps-recall]]
- mstack: [[mstack-handoff]] · [[mstack-setup]] · [[mstack-always-on]] · [[mstack-start]] · [[mstack-ref-orchestration]]
