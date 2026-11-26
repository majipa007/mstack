---
type: source-skill
author: Lauren Tan
pack: pstack
name: swarm
source_path: skills/swarm/SKILL.md
upstream_commit: b1fbf4b
lines: 41
phase: testing-verification
invocation: user-only
tier: nice
converges_into: ["[[mstack-swarm]]"]
tags: [skill, pack/pstack, phase/testing-verification, tier/nice]
updated: 26/11/2026
---

# swarm

> Fan out N parallel workers over slices or a race, drain them, and return one consolidated report.

## What it does

Runs parallel coverage (each worker checks a slice), races (N workers on identical briefs) or a mix. Used directly, by `poteto-mode` ("Fan-out → **swarm**") and by the Autopilot-full playbook for its one-time verification swarm.

## When it fires

User-only: `/swarm`, "swarm this". Routed by [[ps-poteto-mode]].

## How it works

1. Open a todo list with four phases: Frame, Fan out, Aggregate, Report.
2. Frame: state the done predicate and the report to return. Choose slices, race or mixed. For a race, declare `first pass`, `rank all` or `best-of` before spawning.
3. Pick the worker model from the `swarm workers` rule line. Give each worker its own writable output; briefs that verify or measure commits name exact SHAs, and measurement briefs also name the method.
4. Fan out: spawn all N in one message, background, cloud by default. Each brief stands alone. Reports use `PASS`, `ISSUES` or `BLOCKED` with evidence.
5. Aggregate: drop any result missing its SHAs and method, respawn once, then record a gap.
6. Report: one in-chat table, issue one-liners, gaps and dropouts, the race rule used.

## Notable ideas

- Selection rule before spawning: "declare `first pass`, `rank all`, or `best-of` before spawning." (`skills/swarm/SKILL.md:21`)
- Report every proven defect: "A worker that can prove a defect reports `ISSUES` and lists every issue it can prove, not only the first." (`skills/swarm/SKILL.md:31`)
- Missing evidence is not a pass: "After a second miss, record a gap. A gap does not count as a pass." (`skills/swarm/SKILL.md:37`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Race rule declared up front prevents post-hoc picking | Thin on how to partition work well |
| Gap is never a pass | Assumes cloud isolation (`environment: "cloud"`) |
| Fixed verdict vocabulary | Reads model slugs from the Cursor rule file |
| Short (41 lines) | Costly; easy to over-fan |

## Convergence

**Decision: NICE. Keep as user-only [[mstack-swarm]].**

Why: `00-SYNTHESIS.md` §4.2 lists swarm as NICE (strong but costly). It stays user-only because fan-out spends real tokens (§8.4 lists it as "`/swarm` (PS, costly fan-out)"; `pstack/01-workflow-thinking-skills.md` recommends "user-only triggers for costly fan-out").

What goes into [[mstack-swarm]]:

- Four-phase shape, race rule declared before spawn, `PASS / ISSUES / BLOCKED`, "a gap does not count as a pass", one consolidated report.
- Cloud isolation becomes Claude Code `isolation: "worktree"`; model slug lookup becomes the "pick effort by job" line in [[mstack-ref-orchestration]].
- Every worker brief starts with the [[mstack-ref-worker]] line.
- The initiator may add a swarm step to a flow (for example parallel verification in [[mstack-flow-autonomous-run]]), but the user confirms it in the checklist because of cost.

## Related

- Same pack: [[ps-arena]] · [[ps-interrogate]] · [[ps-poteto-mode]] · [[ps-principle-separate-before-serializing-shared-state]] · [[ps-playbook-autopilot-full]] · [[_pstack]]
- Same job elsewhere: [[mp-implement-spec]] (parallel workers per ticket) · [[ao-ref-orchestration-patterns]] · [[ao-command-ship]] (parallel persona fan-out)
