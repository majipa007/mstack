---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-separate-before-serializing-shared-state
source_path: skills/principle-separate-before-serializing-shared-state/SKILL.md
upstream_commit: b1fbf4b
lines: 11
phase: design
invocation: by-reference
tier: must
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[mstack-principle-separate-before-serializing]]", "[[mstack-ref-orchestration]]", "[[mstack-swarm]]"]
tags: [skill, principle, pack/pstack, phase/design, tier/must]
updated: 26/11/2026
---

# principle-separate-before-serializing-shared-state

> When concurrent actors might write the same target, remove the sharing first; serialise only when one shared writer is a real invariant.

## What it does

Prevents parallel agents or workers overwriting each other, and fake fixes such as instructions acting as locks or one `state.json` with a field per worker.

## When it fires

Never from its description (`disable-model-invocation: true`). Architecture group of the index in `skills/poteto-mode/SKILL.md:55`. Trigger: concurrent actors might write the same file, branch, key or state object. Also a `poteto-help` troubleshooting row ("give each agent its own worktree").

## How it works

1. Ask whether actors need one shared object or are publishing independent facts.
2. Default: each actor gets its own file, key, branch or state directory; merge only where the state is read.
3. Only when one shared write target is a real invariant, serialise structurally (lockfile, single writer, sequential phases, compare-and-swap).
4. Treat "we need a lock" as a smell to check first.

## Notable ideas

- "Two workers writing their own field into one `state.json` is still shared mutation." (`skills/principle-separate-before-serializing-shared-state/SKILL.md:9`)
- "Instructions are not concurrency control, and "we need a lock" is a smell to check first." (`skills/principle-separate-before-serializing-shared-state/SKILL.md:11`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Directly relevant to multi-agent fan-out; no other pack states it | None significant; short and specific |

## Convergence

**Decision:** adopt nearly verbatim (MUST, `00-SYNTHESIS.md` §4.2).

What goes where:
- **Full rule** → [[mstack-principle-separate-before-serializing]] (L3), also absorbing the concurrency question from [[ps-principle-foundational-thinking]].
- **Fan-out rule ("one worktree / output file per agent")** → [[mstack-ref-orchestration]] and [[mstack-swarm]]; [[mstack-implement]] whole-spec mode (Matt `implement-spec` worktrees + merger) follows it.

Pipeline role ([[mstack-start]]): whenever a proposed flow includes parallel subagents, the initiator's plan names the per-agent worktree or output path as part of that step.

## Related

- Same pack: [[ps-swarm]] · [[ps-principle-make-operations-idempotent]] · [[ps-principle-foundational-thinking]] · [[ps-poteto-help]] · [[_pstack]]
- Cluster: [[Cluster - Implementation]]
- Same job elsewhere: [[mp-implement-spec]] · [[mp-software-factory]] · [[ao-planning-and-task-breakdown]] · [[ao-ref-orchestration-patterns]]
- mstack: [[mstack-principle-separate-before-serializing]] · [[mstack-ref-orchestration]] · [[mstack-swarm]] · [[mstack-implement]]
