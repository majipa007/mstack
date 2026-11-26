---
type: source-agent
author: Lauren Tan
pack: pstack
name: poteto-agent
source_path: agents/poteto-agent.md
upstream_commit: b1fbf4b
lines: 10
phase: implementation
invocation: by-reference
tier: drop
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[Dropped]]", "[[mstack-ref-worker]]"]
tags: [skill, agent, pack/pstack, phase/implementation, tier/drop]
updated: 26/11/2026
---

# poteto-agent

> The named delegate subagent for every helper spawned inside a `/poteto-mode` playbook step. Its whole job is to force-read the hub skill before doing any work.

## What it does

- Gives delegates a fixed identity (`subagent_type: "poteto-agent"`) so they run with pstack's rules instead of a generic agent's.
- Tells the delegate to read [[ps-poteto-mode]] `SKILL.md` in full, including its inline principles index, before anything else.
- Pins defaults in frontmatter: `is_background: true` and a hard-coded Cursor model slug (`claude-opus-5-5-xhigh-fast`).
- It is not the runner. The chat that received `/poteto-mode` owns the playbook, the todo list and every spawn.

## When it fires

- Only when a parent poteto-mode chat spawns a subagent directly inside a playbook step. From the hub: "Use `subagent_type: "poteto-agent"` for any subagent you spawn directly inside a playbook step." (`skills/poteto-mode/SKILL.md:86`)
- Routed skills that set their own agent type ([[ps-interrogate]], [[ps-swarm]]) do not use it.
- Never to run the playbook itself (`README.md:213-219`).

## How it works

1. Parent spawns it with the absolute path of `poteto-mode/SKILL.md` in the kickoff (the hub says to put "this file's absolute path in every `poteto-agent` prompt", `skills/poteto-mode/SKILL.md:11`).
2. The kickoff's first line is also `Read <path>/worker.md before anything else.` (the worker contract, see [[_pstack#The worker.md contract]]).
3. If no path was passed, it searches `~/.cursor/plugins/` for `skills/poteto-mode/SKILL.md` and picks the copy whose `.cursor-plugin/plugin.json` has the highest `version`.
4. If nothing is found, it stops and tells the parent.
5. While working, it opens a leaf `principle-*` skill whenever it applies that principle.
6. Parent reviews its diff and writes its own summary ("You own every subagent's work", `skills/poteto-mode/SKILL.md:98`).

## Notable ideas

- User-only skills are invisible to subagents, so the wrapper reads the file directly: "Your skill catalog hides this skill, so a missing catalog entry does not mean pstack is absent." (`agents/poteto-agent.md:10`)
- Why a named agent at all: "Substituting `generalPurpose` skips that read and drifts." (`agents/poteto-agent.md:3`)
- Fresh delegates by default; resume only when the needed state (checkout, uncommitted changes, a running process) is costly to move (`skills/poteto-mode/SKILL.md:100`).

## Strengths / Weaknesses

**Strengths**

- Solves a real harness problem: rules that load only from a slash command never reach a subagent unless something forces the read.
- Ten lines. Cheap to keep and easy to audit.
- Clear ownership split between the parent (plan, todo list, review) and the delegate (do the task).

**Weaknesses**

- Model is hard-coded as a Cursor slug. The Claude Code adapter must override it with `model` and `effort` on every spawn (`docs/harness/claude-code.md:21`, mapped via its Models table), and slugs churn across versions.
- The filesystem-search fallback is fragile and Cursor-path specific (`~/.cursor/plugins/`).
- Reading the whole hub (110 lines plus principles) on every spawn costs tokens. The separate `worker.md` line already carries the rules a delegate needs.
- In Claude Code it only works through the adapter's rename (`poteto-agent` → `pstack:poteto-agent`, `docs/harness/claude-code.md:20`) plus the per-call model override above: two translation steps for a ten-line file.

## Convergence

**Decision: drop the agent file. Keep its one idea inside [[mstack-ref-worker]].** (`00-SYNTHESIS.md` §4.2 DROP "`poteto-agent`"; `analysis/03` "Vendor slugs churn ... Claude Code collapses panels to one vendor".)

Why:

- In Claude Code, global `~/.claude/CLAUDE.md` already reaches workflow subagents (`analysis/06` §5.1), and model-invoked skills are visible to subagents. The force-read wrapper is only needed for user-only rules.
- The synthesis chooses a single kickoff line instead of a named agent: "Every subagent brief starts with `Read <abs path>/worker.md first.`" (`00-SYNTHESIS.md` §7.2 item 8).
- Hard-coded model slugs are dropped across the board; effort is picked per job, not pinned in agent frontmatter.

What goes where:

| Part | Goes to | Form |
|---|---|---|
| "Subagents cannot see user-only skills; force the read" | [[mstack-ref-worker]] | Rationale paragraph and the first-line kickoff rule |
| Kickoff pointer line | [[mstack-always-on]] | Last L0 line: "Subagent briefs start with: Read ~/.claude/mstack/worker.md first." |
| Parent owns the diff and writes its own summary; fresh delegates by default | [[mstack-ref-orchestration]] | Two rules |
| Pass a pointer (absolute path), not inlined context | [[mstack-ref-orchestration]] | Rule, shared with Osmani orchestration doctrine |
| Named agent type, Cursor model slug, plugin-directory search | [[Dropped]] | Not adopted |

## Related

- Same pack: [[ps-poteto-mode]] (the hub it reads), [[ps-agent-comment-sicko]] (the other shipped agent), [[ps-swarm]], [[ps-interrogate]], [[ps-arena]], [[ps-setup-pstack]] (model roles), [[ps-principle-guard-the-context-window]], [[ps-principle-never-block-on-the-human]], [[ps-playbook-feature]], [[_pstack]]
- Clusters: [[Cluster - Implementation]], [[Cluster - Routing]]
- Matt Pocock: [[mp-implement-spec]] (implementer sub-agents), [[mp-code-review]] (parallel sub-agents per axis), [[mp-research]] (background agent with a fresh context)
- Osmani: [[ao-ref-orchestration-patterns]] (depth at most 1, no router persona), [[ao-agent-code-reviewer]], [[ao-command-build]]
- mstack: [[mstack-ref-worker]], [[mstack-ref-orchestration]], [[mstack-always-on]], [[mstack-implement]], [[Dropped]]
