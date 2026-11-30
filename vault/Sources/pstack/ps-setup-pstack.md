---
type: source-skill
author: Lauren Tan
pack: pstack
name: setup-pstack
source_path: skills/setup-pstack/SKILL.md
upstream_commit: b1fbf4b
lines: 80
phase: meta-routing
invocation: model
tier: drop
converges_into: ["[[mstack-setup]]", "[[Dropped]]"]
tags: [skill, pack/pstack, phase/meta-routing, tier/drop]
updated: 26/11/2026
---

# setup-pstack

> Picks a model and reasoning budget per role, writes an always-applied Cursor rule, then offers to generate verification skills.

## What it does

Writes `~/.cursor/rules/pstack-models.mdc`, one line per role (feature, bug-fix, perf-issue, hillclimb, judgment and prose, arena runners, arena cross-judge pool, swarm workers, interrogate reviewers). Every fan-out skill reads its role line from this file.

## When it fires

The only model-invocable skill in pstack (no `disable-model-invocation`). Fires on "/setup-pstack", "configure pstack models", "pstack budget".

## How it works

1. Detect real model slugs available to subagents. Never write an unconfirmed slug.
2. Load the existing rule; drop retired roles; migrate old defaults by the `# defaults: N` version line.
3. Ask a budget (`large`, `medium`, `small`) and shift each role's effort along `xhigh > high > medium > low`; confirm per role.
4. Validate every slug.
5. Overwrite the whole file.
6. Tell the user it applies to new chats.
7. Offer once to generate a project verification skill (`/create-verification-skill`).
8. Offer once to generate a formal verification skill.

## Notable ideas

- Never invent config values: "Never write a real slug you have not confirmed is available." (`skills/setup-pstack/SKILL.md:14`)
- Idempotent writes: "Overwrite the whole file so re-runs stay idempotent." (`skills/setup-pstack/SKILL.md:48`)
- Schema versioning for a user config file via a `# defaults: 3` line, with explicit migration rules (`skills/setup-pstack/SKILL.md:22-28`).
- Offer, don't push: "On no, move on without pushing." (`skills/setup-pstack/SKILL.md:76`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Model choice as config, not prose | Most of the 80 lines are slug migration trivia that rots each model release |
| Versioned config with migration rules | Only useful with multi-vendor fan-out; Claude Code collapses panels to Claude models |
| Idempotent full-file overwrite | Writes an always-applied rule (harness config) |
| Offers a verification skill at setup time | Cursor paths and `AskQuestion` UI |

## Convergence

**Decision: DROP the skill. Graft three small ideas into [[mstack-setup]].**

Why: `00-SYNTHESIS.md` §4.2 drops "`setup-pstack` model slugs" because vendor slugs churn and Claude Code exposes only Claude families. A one-line "pick effort by job" rule in [[mstack-ref-orchestration]] replaces the role table.

What goes where:

- Idempotent whole-file write plus a `# mstack-version: N` marker line → [[mstack-setup]] (it writes the L0 block, tracker pointer, glossary path and verify command).
- Steps 7-8 "offer once to generate a verification skill" → [[mstack-setup]] (offers a `verify-<app>` skill, per `00-SYNTHESIS.md` §8.4).
- Model role table, budget ladder, Gemini/Fable migration rules → [[Dropped]].
- Note for org policy: [[mstack-setup]] writes to `~/.claude/CLAUDE.md` or settings, which changes harness config. Human review required before it runs.

## Related

- Same pack: [[ps-poteto-mode]] · [[ps-poteto-help]] · [[ps-create-verification-skill]] · [[ps-create-formal-verification-skill]] · [[ps-arena]] · [[ps-swarm]] · [[_pstack]]
- Same job elsewhere: [[mp-setup-matt-pocock-skills]]
