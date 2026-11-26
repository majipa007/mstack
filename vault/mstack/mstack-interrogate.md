---
type: mstack-target
name: mstack-interrogate
layer: L2
status: draft
invocation: user-only
sources: ["[[ps-interrogate]]"]
cluster: "[[Cluster - Code Review]]"
tags: [mstack, layer/L2, status/draft, phase/review]
updated: 26/11/2026
---

# mstack-interrogate

> Adversarial review where a finding survives only if a run proves it. N adversaries, each told to break the change, report Findings and a visible Dropped list. Report only, no fixes.

## Purpose

The deep, standalone version of the Correctness axis in [[mstack-review-diff]]. Used when you want every runnable failure found, not a balanced review.

## Typed as / offered when

- Typed: `/mstack:interrogate [ref]` ("tear this apart").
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
3. Keep as a separate command, or a `--deep` flag on [[mstack-review-diff]]?

## Related

[[Cluster - Code Review]] · [[mstack-review-diff]] · [[mstack-blast-radius]] · [[mstack-arena]] · [[ao-doubt-driven-development]]
