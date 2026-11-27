---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: wayfinder
source_path: skills/engineering/wayfinder/SKILL.md
upstream_commit: 6f7f783
lines: 128
phase: spec-planning
invocation: user-only
tier: nice
cluster: "[[Cluster - Tickets]]"
converges_into: ["[[mstack-decision-map]]"]
tags: [skill, pack/mattpocock, phase/spec-planning, tier/nice]
updated: 26/11/2026
---

# wayfinder

> Plans an effort too big for one session as a shared map of **decision tickets** on the tracker, resolved one per session until the way to a named destination is clear; then hands off to `/to-spec`.

## What it does

Plans *decisions*, not deliverables. The map is one issue (`wayfinder:map`) with Destination, Notes, Decisions so far (an index), Not yet specified (the fog) and Out of scope. Tickets are child issues whose body is only `## Question`, typed by label: `research` (AFK), `prototype` (HITL), `grilling` (HITL, default), `task` (either).

## When it fires

User-only. Two modes: **Chart the map** (given a loose idea) and **Work through the map** (given a map URL or number). The router reserves it for huge, foggy efforts, "never a well-scoped feature".

## How it works

**Chart mode**
1. Grill to name the destination (grilling + domain-modeling).
2. Grill breadth-first to map the frontier. No fog → no map; stop and ask.
3. Create the map.
4. Create specifiable tickets, then wire blocking edges in a second pass.
5. Fire parallel research subagents onto throwaway `research/<name>` branches.
6. Stop.

**Work mode**
1. Load the map at low resolution.
2. Pick a frontier ticket; **claim** it by assignment before any work.
3. Resolve it by its type label.
4. Post a resolution comment, close it, add a line to Decisions so far.
5. Graduate fog into new tickets; rule mis-scoped tickets out of scope.

Rule: never resolve more than one ticket per session, except research tickets.

## Notable ideas

- "The pull to just do the work is usually the signal you've reached the edge of the map" (`skills/engineering/wayfinder/SKILL.md:13`)
- Fog test: "whether you can state the question precisely now, _not_ whether you can answer it now" (`skills/engineering/wayfinder/SKILL.md:88`)
- "a grilling agent that answers its own questions has broken this" (`skills/engineering/wayfinder/SKILL.md:75`)
- The map "is an **index**, not a store" (`skills/engineering/wayfinder/SKILL.md:23`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Most original skill in the shard: decision planning | Cognitively heavy; needs native blocking and sub-issues to shine |
| Crisp fog vs out-of-scope distinction | Overkill for most work; one ticket per session is slow solo |
| Supports concurrent sessions via claim-by-assignment | No end-of-map checklist before handing to `/to-spec` |
| Domain-agnostic | Tracker setup dependency |

## Convergence

**Decision:** NICE. Kept as optional user-only [[mstack-decision-map]].

**Why:** No other pack plans decisions across sessions (closest: Osmani planning, pstack multi-phase-plan). Rarely needed, but nothing replaces it when it is.

**What goes where:**

| Part | Target |
|---|---|
| Destination, fog vs out of scope, decision tickets, typed HITL/AFK tickets, one decision per session | [[mstack-decision-map]] |
| Map + tickets storage | Local markdown (map file plus `issues/NN-slug.md` tickets that name it as parent); tracker adapters optional via [[mstack-setup]] |
| Research tickets | Resolved via [[mstack-check-docs]] in background mode |
| Prototype / grilling tickets | [[mstack-proof-of-concept]] · [[mstack-deep-dive]] + [[mstack-glossary]] |
| "Huge, foggy effort" detection | [[mstack-start]] task type; it proposes wayfinder only when breadth-first grilling surfaces fog |
| Hand-off when the map clears | Add an end-of-map checklist (gap noted in [[Gaps]]), then [[mstack-requirements]] |
| Claim-by-assignment concurrency, native-blocking requirement | Optional; drop unless parallel sessions are actually used |

## Related

- Same pack: [[mp-grill-with-docs]] · [[mp-to-spec]] · [[mp-to-tickets]] · [[mp-research]] · [[mp-prototype]] · [[mp-ask-matt]]
- Cluster: [[Cluster - Tickets]] · [[Cluster - Spec]]
- Same job elsewhere: [[ps-playbook-multi-phase-plan]] · [[ao-planning-and-task-breakdown]] · [[ps-figure-it-out]]
- Pack overview: [[_Matt Pocock]]
