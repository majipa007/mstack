---
type: mstack-target
name: mstack-decision-map
aliases: [decision-map, wayfinder, mstack-wayfinder]
formerly: mstack-wayfinder
layer: L2
status: built
invocation: user-only
sources: ["[[mp-wayfinder]]"]
cluster: "[[Cluster - Tickets]]"
tags: [mstack, layer/L2, status/built, phase/spec-planning]
updated: 27/11/2026
---

# mstack-decision-map

> For an effort too big and foggy for one session: chart a map of decision tickets toward a named destination, resolve one per session, then hand off to [[mstack-requirements]].

*Formerly `wayfinder`. Origin: Matt Pocock's wayfinder.*

> [!success] Built 27/11/2026
> A close port of `mattpocock_skills/skills/engineering/wayfinder/SKILL.md`, in `skills/decision-map/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

Plans decisions, not deliverables. "Plan, don't do ... The pull to just do the work is usually the signal you've reached the edge of the map" (`MP/skills/engineering/wayfinder/SKILL.md:13`). Optional; most work never needs it.

## Typed as / offered when

- Typed: `/mstack:decision-map <loose idea>` (chart mode) or `/mstack:decision-map <map>` (work mode).
- Offered by [[mstack-start]] for XL / foggy features where you cannot yet state the destination.

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-wayfinder]] | Map issue (Destination / Notes / Decisions so far / Not yet specified / Out of scope); typed decision tickets (research, prototype, grilling, task); claim before work; fog-of-war test; one ticket per session |

## Steps sketch

1. Chart: grill to name the destination; grill breadth-first to map the frontier. No fog → no map needed, go to [[mstack-requirements]].
2. Create the map and decision tickets; wire blocking edges in a second pass.
3. Fire research tickets as background subagents ([[mstack-check-docs]]).
4. Work: load the map, claim one frontier ticket, resolve it by type ([[mstack-deep-dive]], [[mstack-proof-of-concept]], research).
5. Post the resolution, close it, add a line to Decisions so far; graduate fog into new tickets.
6. "**never resolve more than one ticket per session**" except research.
7. When the route is clear, hand off to [[mstack-requirements]].

## Open questions

1. Tracker with blocking and sub-issues. Decided 26/11/2026: mstack is skills-only, no gotodo; default is local markdown, trackers are optional adapters. Blocking and parent links live in the `.scratch/` markdown (frontmatter or "Blocked by" lines).
2. One ticket per session is slow solo. Relax for a single operator?
3. Add an end-of-map checklist before handing off (Matt has none)?

## Related

[[Cluster - Tickets]] · [[Cluster - Spec]] · [[mstack-requirements]] · [[mstack-task-list]] · [[mstack-figure-it-out]] · [[mstack-start]]
