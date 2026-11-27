---
type: mstack-target
name: mstack-compare-options
aliases: [compare-options, arena, mstack-arena]
formerly: mstack-arena
layer: L2
status: built
invocation: user-only
sources: ["[[ps-arena]]"]
cluster: "[[Cluster - Architecture]]"
tags: [mstack, layer/L2, status/built, phase/design]
updated: 27/11/2026
---

# mstack-compare-options

> Settle a design fork by building it several times: N candidates get the same brief, a hidden rubric scores them, pick a base, and graft one or two parts from each loser by hand.

*Formerly `arena`. Origin: pstack's arena.*

> [!success] Built 27/11/2026
> A close port of `pstack/skills/arena/SKILL.md`, in `skills/compare-options/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

The best "settle it by building" mechanism in any pack. It replaces Matt's looser "propose a hybrid" step in design-it-twice. Costly, so user-only.

## Typed as / offered when

- Typed: `/mstack:compare-options <brief>`.
- Offered by [[mstack-start]] when a feature has several valid shapes, or [[mstack-glossary]] flags a large contested design.

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[ps-arena]] | Frame, Fan out, Judge, Pick, Graft, Verify; "the prompt is the contract"; hidden 3-6 point rubric; each candidate names the alternatives it rejected; pick "the base a future maintainer can extend most easily"; graft by hand |

Key line: "If they wildly diverge, Phase A was under-specified. Reframe and re-run rather than averaging the divergence." (`PS/skills/arena/SKILL.md:40`).

## Steps sketch

1. Frame the brief and a hidden rubric (3-6 criteria).
2. Spawn N candidates in parallel worktrees, same prompt, each brief starting with [[mstack-ref-worker]].
3. Judge against the rubric, criterion by criterion.
4. Wild divergence → reframe and re-run.
5. Pick the base; port one or two things per loser by hand, so one mental model holds.
6. Verify the result (L0 prove it works).

## Open questions

1. In Claude Code the cross-vendor judge collapses to Claude only (`PS/docs/harness/claude-code.md`). Worth it with same-model candidates?
2. Using a non-Claude judge sends code to a third party: **PDPA / compliance review** (Q9).
3. N and cost cap.

## Related

[[Cluster - Architecture]] · [[Cluster - Prototype]] · [[mstack-proof-of-concept]] · [[mstack-glossary]] · [[mstack-herd]] · [[mstack-stress-test]] · [[mp-codebase-design]] · [[ps-architect]]
