---
type: mstack-target
name: mstack-quality-bar
aliases: [quality-bar, constraints, mstack-constraints]
formerly: mstack-constraints
layer: L2
status: built
invocation: user-only
sources: ["[[ao-constraint-driven-development]]", "[[ao-command-constraints]]"]
cluster: "[[Cluster - Definition of Done]]"
tags: [mstack, layer/L2, status/built, phase/spec-planning]
updated: 27/11/2026
---

# mstack-quality-bar

> Write the project's quality bar down as `CONSTRAINTS.md`, a number and a command per dimension, and guard the bar itself: tightening is silent, loosening is loud.

*Formerly `constraints`. Origin: Addy Osmani's constraint-driven-development, Addy Osmani's command-constraints.*

> [!success] Built 27/11/2026
> A close port of `skills/constraint-driven-development/SKILL.md`, `skills/constraint-driven-development/scripts/quality-gate.mjs`, `skills/constraint-driven-development/references/floor-guard.md`, in `skills/quality-bar/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

The only systematic defence against agent reward hacking in any pack: "Agents don't craft clever loopholes. They hit a red check and take the cheapest road to green." (`AO/skills/constraint-driven-development/SKILL.md:213`). Its five bar-lowering moves are also checked on the Standards axis of [[mstack-review]].

## Typed as / offered when

- Typed: `/mstack:quality-bar` (setup), `/mstack:quality-bar check`, `guard`, `ratchet`.
- Offered by [[mstack-start]] before [[mstack-flow-autonomous-run]] or any long unattended loop, and by [[mstack-setup]] for a new repo.

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[ao-constraint-driven-development]] | Detect before asking; four questions with defaults; Floor / Enforced / Measured / Exceptions; checks placed by cost; five bar-lowering moves; ratchets; external > project > suite circularity ranking |
| Merge | [[ao-command-constraints]] | Sub-commands `check`, `guard`, `ratchet` |

## Steps sketch

1. Detect the stack, test runner, linters, coverage and CI from the repo; report in two lines.
2. Ask at most four questions, each with a default ("I don't know" is a complete answer).
3. Write `CONSTRAINTS.md`. Every number has a stated reason and a command; exceptions have an owner and expiry date.
4. Wire checks by cost: edit loop (seconds), task end (<90s), CI.
5. Prove each gate with a known violation, a clean control and a scanner error (exit 2 is never read as pass).
6. Guard: on every diff, flag a moved threshold, an easier test, a silenced checker, unfinished work, a new exception.
7. Ratchet dimensions without a target: record today's value, refuse to get worse.

## Open questions

1. JS/TS-heavy toolchain: add .NET, Python, PowerShell and Bicep equivalents (G2, G9)?
2. Installing tools changes the repo and possibly CI: confirm per tool.
3. One `CONSTRAINTS.md` line in CLAUDE.md: global or per repo?

## Related

[[Cluster - Definition of Done]] · [[Cluster - Retro]] · [[mstack-review]] · [[mstack-lessons]] · [[mstack-release-check]] · [[mstack-ref-definition-of-done]] · [[ps-correct]]
