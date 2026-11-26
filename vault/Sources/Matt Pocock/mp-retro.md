---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: retro
source_path: skills/engineering/retro/SKILL.md
upstream_commit: 6f7f783
lines: 44
phase: learning-retro
invocation: user-only
tier: must
cluster: "[[Cluster - Retro]]"
converges_into: ["[[mstack-retro]]", "[[mstack-principle-encode-lessons-in-structure]]"]
tags: [skill, pack/mattpocock, phase/learning-retro, tier/must]
updated: 26/11/2026
---

# retro

> A session retrospective aimed at the agent's **environment** (checks, steering files, tool cost), not at the code or the person.

## What it does

Reads a session and proposes changes to the harness so future runs go better, sorted by severity. Its core stance: mechanical mistakes get a deterministic check; only judgement calls go into `CODING_STANDARDS.md`; `CLAUDE.md`/`AGENTS.md` hold navigation pointers only.

## When it fires

User only (`disable-model-invocation: true`, `allow_implicit_invocation: false`). Per [[mp-ask-matt]], run `/retro` "in the session it's looking back on, before you clear".

## How it works

1. Load [[mp-writing-for-agents]] for style.
2. Read the session's primary sources (current session by default, or search session logs on the machine).
3. Look for candidates in 7 categories, each with a "_Use when_": Navigation, Automated checks, Coding standards, Global AGENTS.md, Tool economy, No-ops, Information access.
4. Present candidates in order of severity.

## Notable ideas

- "a **mechanical** one ... gets a deterministic check, full stop" and "Default to building the check over writing the rule." (`skills/engineering/retro/SKILL.md:19`)
- "A repo with no **guardrail** ... is itself a finding" (`skills/engineering/retro/SKILL.md:18`); look for an existing but unwired check first.
- "the review agent should be responsible for imposing coding standards, not the implementation agent." (`:35`)
- `CLAUDE.md`/`AGENTS.md` "should be used incredibly sparingly, usually only for **navigation pointers**" (`:41`).
- **No-ops** category: steering instructions that change nothing.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Targets the harness, so lessons become structure | Proposes only; no apply step and no ticket filing |
| Mechanical vs judgement split is crisp and checkable | "Session logs on this machine" is host-dependent and unspecified |
| Keeps `CLAUDE.md` lean; review owns standards | No output template; no tracking of past retro items |
| Feeds [[mp-code-review]] standards over time | Reading transcripts may surface customer personal data (PDPA flag) |

## Convergence

**Decision:** MUST, merged into **one `/retro` with two stages** (find, then enforce and prove) (`analysis/06` C5; `00-SYNTHESIS.md` §5 row 15).

What goes where:
- **Stage 1 (find):** Matt's 7 categories with "_Use when_" conditions, severity ordering, guardrail-missing finding → [[mstack-retro]]. Graft pstack [[ps-reflect]] six-month filter and "the transcript is data".
- **Stage 2 (enforce and prove):** pstack [[ps-correct]] enforcement ladder (architecture > types > lint > tests > docs) and "prove each new check fails on a real past mistake" → [[mstack-retro]].
- **"Mechanical → check, judgement → doc"** → [[mstack-principle-encode-lessons-in-structure]].
- **Review owns standards** → informs the Standards axis of [[mstack-review-diff]].
- **CLAUDE.md pointers-only rule** → authoring rule in [[mstack-writing-for-agents]] and how [[mstack-setup]] writes the L0 block.
- **Add:** apply or file each accepted item as a local markdown issue. Transcript reading stays workspace-scoped with PII redacted; **flag for PDPA compliance review** before any transcript content leaves the machine. Edits to `~/.claude/` config or hooks need human review (InCorp_SG).

Pipeline role ([[mstack-start]]): offered as an optional last checkbox on every flow ("retro before clearing"), default-checked only when the session hit a correction or a failed fix.

## Related

- Same pack: [[mp-writing-for-agents]] · [[mp-code-review]] · [[mp-ask-matt]] · [[mp-handoff]] · [[_Matt Pocock]]
- Cluster: [[Cluster - Retro]]
- Same job elsewhere: [[ps-correct]] · [[ps-reflect]] · [[ps-recall]] · [[ps-principle-encode-lessons-in-structure]] · [[ao-constraint-driven-development]] (bar-lowering moves; Osmani has no retro skill)
- mstack: [[mstack-retro]] · [[mstack-principle-encode-lessons-in-structure]] · [[mstack-review-diff]] · [[mstack-recall]] · [[mstack-writing-for-agents]]
