---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-guard-the-context-window
source_path: skills/principle-guard-the-context-window/SKILL.md
upstream_commit: b1fbf4b
lines: 12
phase: principle
invocation: by-reference
tier: nice
cluster: "[[Cluster - Handoff and Resume]]"
converges_into: ["[[mstack-ref-orchestration]]", "[[mstack-handoff]]"]
tags: [skill, principle, pack/pstack, phase/principle, tier/nice]
updated: 26/11/2026
---

# principle-guard-the-context-window

> Route bulk work to subagents and keep summaries, not raw payloads, in the main thread.

## What it does

Prevents context overflow, which "degrades reasoning quality, creates compression artifacts, and halts progress". Budgets context per phase.

## When it fires

Never from its description (`disable-model-invocation: true`). Delegation group of the index in `skills/poteto-mode/SKILL.md:67`. Trigger: context filling up (large outputs, long files, repeated reads, fan-out planning). Cited in `playbooks/session-pickup.md:5`, `playbooks/trace-forensics.md:7`, `playbooks/runtime-forensics.md:6`, `playbooks/hillclimb.md:12`, `playbooks/worktree-cleanup.md:5` (the most-cited principle in the playbooks).

## How it works

1. **Core rule (description only):** route bulk to subagents; keep summaries in the main thread.
2. Size phases and cap scope: limit files per phase, set turn budgets, account for mechanism costs. (The only body bullet.)

## Notable ideas

- "Size phases and cap scope. Limit files per phase, set turn budgets, account for mechanism costs." (`skills/principle-guard-the-context-window/SKILL.md:12`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Per-phase context budgeting is a useful framing | Very thin: the "Pattern:" list has one item and reads as trimmed |
| | Core rule lives only in the description; lost if ported body-only (`analysis/05` §2.3) |

## Convergence

**Decision:** merge with Osmani `context-engineering` and expand; too thin to stand alone (`research/pstack/03-principles.md` "Merge" item 7). No mstack principle file.

What goes where:
- **"Route bulk to subagents, return summaries"; per-phase file and turn caps** → [[mstack-ref-orchestration]] (with Osmani's depth ≤ 1 doctrine and "pass pointers, not prose").
- **When context is near full** → [[mstack-handoff]] and the phase-boundary tree (continue → clear → handoff → subagent → compact) held by the router (`00-SYNTHESIS.md` §5 row 14).
- Subagent briefs inherit it through [[mstack-ref-worker]].

## Related

- Same pack: [[ps-playbook-session-pickup]] · [[ps-playbook-trace-forensics]] · [[ps-playbook-worktree-cleanup]] · [[ps-swarm]] · [[ps-principle-never-block-on-the-human]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Handoff and Resume]]
- Same job elsewhere: [[ao-context-engineering]] · [[mp-handoff]] · [[mp-research]] · [[ao-ref-orchestration-patterns]]
- mstack: [[mstack-ref-orchestration]] · [[mstack-handoff]] · [[mstack-ref-worker]]
