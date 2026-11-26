---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: ask-matt
source_path: skills/engineering/ask-matt/SKILL.md
upstream_commit: 6f7f783
lines: 97
phase: meta-routing
invocation: router
tier: must
cluster: "[[Cluster - Routing]]"
converges_into: ["[[mstack-start]]", "[[mstack-handoff]]"]
tags: [skill, pack/mattpocock, phase/meta-routing, tier/must]
updated: 26/11/2026
---

# ask-matt

> A user-only map of the whole pack: one main flow (idea to ship), three on-ramps, and a phase-boundary decision tree for managing context between steps.

## What it does

Tells the user which skill or flow fits their situation. It is a router, but it does not run anything: it describes the path and leaves the user to type the next command. Supporting file `PHASE-BOUNDARIES.md` (55 lines) adds an ordered tree for what to do with the context window between phases.

## When it fires

User-only (`disable-model-invocation: true`; `allow_implicit_invocation: false` in `agents/openai.yaml`). It never fires on its own, which is the weakness mstack has to fix.

## How it works

1. Guard first: read the target skill's `SKILL.md` before describing it or recommending a skip (added in v1.3.2 to stop misdescription).
2. **Main flow:** `/grill-with-docs` → optional prototype detour (bridged by `/handoff` both ways) → branch "multi-session build?":
   - yes: `/to-spec` → `/to-tickets` → `/implement` per ticket (with `/clear` between) or `/implement-spec` for the whole graph
   - no: `/implement` in the same window
   - then `/tdd` → `/code-review` → `/pr` → `/retro`
3. **On-ramps** that merge onto the main flow: `/triage` (issues you did not create), `/diagnosing-bugs` (something broken), `/wayfinder` (huge, foggy effort).
4. **Codebase health:** `/improve-codebase-architecture` when there is spare time.
5. **Vocabulary underneath:** `/domain-modeling`, `/codebase-design`.
6. **Context hygiene:** keep grill, spec and tickets in one unbroken window; each `/implement` starts fresh.
7. **Phase boundaries** (first yes wins): Continue → `/clear` → `/handoff` → subagent → `/compact`.

## Notable ideas

- "Before stating what a skill does or recommending a step be skipped, read that skill's SKILL.md" (`skills/engineering/ask-matt/SKILL.md:11`)
- "Keep steps 1–3 in **one unbroken context window** (don't compact or clear until after `/to-tickets`)" (`skills/engineering/ask-matt/SKILL.md:38`)
- "Every move except **Continue** turns a **primary source** into a **secondary source**" (`skills/engineering/ask-matt/PHASE-BOUNDARIES.md:44`)
- `/compact` "is the **default, not the first reach**" (`skills/engineering/ask-matt/PHASE-BOUNDARIES.md:40`)
- Triage is only for issues "**you didn't create**" (`skills/engineering/ask-matt/SKILL.md:48`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Names a small number of paths (main flow + on-ramps), not a list of skills | User-only: never fires when the user forgets it exists |
| Treats context-window management as a first-class decision | Hand-maintained prose; drifts as skills change ("a router that lies") |
| Branch points are explicit questions ("can you settle it in conversation?", "multi-session build?") | Static: one main flow for every task type; no per-task pipeline the user can edit |
| Zero always-loaded cost | User-only skills are hidden from the model's skill list, so the router can report them missing (`docs/engineering/ask-matt.md:57`) |

## Convergence

**Decision:** MUST, as the base for the router. It becomes the core of [[mstack-start]], with the context-boundary part split to [[mstack-handoff]].

**Why:** It is the only router of the three built around *flows with branch questions*, which is exactly the shape the initiator needs. pstack's `poteto-mode` is a trigger map and Osmani's `using-agent-skills` is a decision tree plus core behaviours; neither has on-ramps or a context-boundary tree.

**What goes where:**

| Part of ask-matt | mstack target | Change |
|---|---|---|
| Main flow + branch questions | [[mstack-start]] and [[mstack-flow-feature]] | Branches become classification questions the initiator answers first ("can every question be settled in conversation?" → add prototype step; "multi-session?" → add spec + tickets steps). The result is shown as an editable checkbox pipeline, not prose |
| On-ramps (triage, diagnose, wayfinder) | [[mstack-start]] task types → [[mstack-flow-bug-fix]], [[mstack-wayfinder]] | Each on-ramp becomes a task type with its own default pipeline |
| Codebase-health loop | [[mstack-start]] task type "architecture upkeep" | Routes to [[mstack-domain-model]] deepening survey |
| "Read the SKILL.md first" guard | [[mstack-start]] | Kept verbatim in spirit; initiator reads a static `FLOWS.md` manifest, never the model's skill list |
| Context hygiene (steps 1-3 in one window) | [[mstack-start]] | Pipeline marks which steps must share a window |
| Phase-boundary tree | [[mstack-start]] (offered at each step boundary) + [[mstack-handoff]] (the `/handoff` branch) | Tree kept as is |
| Matt-specific names (`ask-matt`, `/setup-matt-pocock-skills`) | [[Dropped]] | Replaced by `/mstack` and [[mstack-setup]] |

**Graft from others:** pstack `poteto-help` "answer and hand back a prompt without running"; Osmani core behaviours go to [[mstack-always-on]], not the router. Never two routers.

## Related

- Same pack: [[mp-grill-with-docs]] · [[mp-to-spec]] · [[mp-to-tickets]] · [[mp-triage]] · [[mp-wayfinder]] · [[mp-improve-codebase-architecture]] · [[mp-domain-modeling]] · [[mp-codebase-design]] · [[mp-prototype]] · [[mp-research]] · [[mp-handoff]] · [[mp-setup-matt-pocock-skills]]
- Cluster: [[Cluster - Routing]] · [[Cluster - Handoff and Resume]]
- Same job elsewhere: [[ps-poteto-mode]] · [[ps-poteto-help]] · [[ao-using-agent-skills]]
- Pack overview: [[_Matt Pocock]]
