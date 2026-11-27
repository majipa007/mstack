---
type: mstack-target
name: mstack-impact-check
aliases: [impact-check, blast-radius, mstack-blast-radius]
formerly: mstack-blast-radius
layer: L2
status: built
invocation: user-only
sources: ["[[ps-blast-radius]]"]
cluster: "[[Cluster - Code Review]]"
tags: [mstack, layer/L2, status/built, phase/review]
updated: 27/11/2026
---

# mstack-impact-check

> Find what a change breaks outside the diff, name "the one fact it's safe because of", and prove that fact by running real code.

*Formerly `blast-radius`. Origin: pstack's blast-radius.*

> [!success] Built 27/11/2026
> A close port of `pstack/skills/blast-radius/SKILL.md`, in `skills/impact-check/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

For small diffs you do not trust. Its evidence ladder is also quoted in the Correctness brief of [[mstack-review]] and is the best reusable evidence vocabulary in any pack.

## Typed as / offered when

- Typed: `/mstack:impact-check <change>` ("what could this break").
- Offered by [[mstack-start]] as an optional step after a fix to shared code.

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[ps-blast-radius]] | Evidence ladder; "the one fact it's safe because of" (`PS/skills/blast-radius/SKILL.md:34`); look where grep stops; cleared risks listed separately |

Ladder: "1. You said so. Worthless on its own." ... "5. You reproduced it in the running app." (`PS/skills/blast-radius/SKILL.md:19-27`).

## Steps sketch

1. Read the change, including what the diff does not spell out.
2. Name the one fact its safety depends on.
3. Look where grep stops: pinned library source, timing, wire formats, DB columns, other languages reading the same bytes, feature flags, three hops downstream.
4. Rate each risk by likelihood and cost; cite `file:line`; list cleared risks.
5. Prove the one fact with a script or test; paste the output and say which ladder rung was reached.

## Open questions

1. pstack escalates wide changes to an arena; mstack could escalate to [[mstack-stress-test]] instead.
2. Add a fixed output template (pstack has only headings)?

## Related

[[Cluster - Code Review]] · [[mstack-review]] · [[mstack-stress-test]] · [[mstack-principle-prove-it-works]] · [[mp-pr]]
