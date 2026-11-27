---
type: mstack-target
name: mstack-stress-test
aliases: [stress-test, interrogate, mstack-interrogate]
formerly: mstack-interrogate
layer: L2
status: built
invocation: user-only
sources: ["[[ps-interrogate]]"]
cluster: "[[Cluster - Code Review]]"
tags: [mstack, layer/L2, status/built, phase/review]
updated: 27/11/2026
---

# mstack-stress-test

> Adversarial review where a finding survives only if a run proves it. N adversaries, each told to break the change, report Findings and a visible Dropped list. Report only, no fixes.

*Formerly `interrogate`. Origin: pstack's interrogate.*

> [!success] Built 27/11/2026
> A close port of `pstack/skills/interrogate/SKILL.md`, in `skills/stress-test/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

The deep, standalone version of the Correctness axis in [[mstack-review]]. Used when you want every runnable failure found, not a balanced review.

## Typed as / offered when

- Typed: `/mstack:stress-test [ref]` ("tear this apart").
- Offered by [[mstack-start]] for contested designs or risky diffs.

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[ps-interrogate]] | Scope = branch diff from merge base through the working tree; restate intent; N adversaries in worktrees; rerun each command; merge by root cause; keep every verified finding |

Core brief: "Break this change. Prove each finding with a run ... Leave out anything you did not run." (`PS/skills/interrogate/SKILL.md:19`).

## Steps sketch

1. Pin the scope; restate the intent in one line.
2. Spawn N adversaries (brief starts with [[mstack-ref-worker]]), each in its own worktree.
3. Each reports command, output, how it breaks the intent; style, naming and future risks are left out.
4. Rerun every claimed command; merge by root cause.
5. Report Intent, Findings, Dropped (count and reason per adversary). No findings is valid.

## Open questions

1. Multi-model adversaries are third-party sharing if non-Claude (**PDPA / compliance review**).
2. Default N (cost).
3. Keep as a separate command, or a `--deep` flag on [[mstack-review]]?

## Related

[[Cluster - Code Review]] · [[mstack-review]] · [[mstack-impact-check]] · [[mstack-compare-options]] · [[ao-doubt-driven-development]]
