---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: prototype
source_path: skills/engineering/prototype/SKILL.md
upstream_commit: 6f7f783
lines: 26
phase: design
invocation: model
tier: must
cluster: "[[Cluster - Prototype]]"
converges_into: ["[[mstack-proof-of-concept]]"]
tags: [skill, pack/mattpocock, phase/design, tier/must]
updated: 26/11/2026
---

# prototype

> Throwaway code that answers one design question, in one of two shapes: a pure logic module inside a shareable HTML shell, or several structurally different UI variants on a real route.

## What it does

Settles a design question by building, not debating. Supporting files: `LOGIC.md` (67 lines) for state models and business logic; `UI.md` (112 lines) for "what should this look like".

## When it fires

Model-invoked: "Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like." Also the detour in step 2 of the main flow and the `wayfinder:prototype` ticket type.

## How it works

1. **Pick a branch** (logic vs UI). If ambiguous and the user is away, default from the surrounding code and state the assumption at the top.
2. Shared rules: throwaway and clearly named; placed next to where it will be used; one command to run; no persistence; no polish; surface the full state after every action or variant switch.
3. **Logic branch:** state the question visibly; isolate the logic as a pure module (reducer, state machine, pure functions) with no DOM; wrap it in one dependency-free HTML file with free-play buttons and tabbed walkthroughs (happy path, tricky edge, illegal attempt).
4. **UI branch:** default 3 variants, max 5, structurally different; prefer mounting them on an existing route via `?variant=`; floating switcher with arrow keys, gated off in production.
5. **Capture:** fold the decision into real code; commit the prototype to a throwaway branch as a primary source, linked from the issue.

## Notable ideas

- "A prototype is **throwaway code that answers a question**. The question decides the shape." (`skills/engineering/prototype/SKILL.md:8`)
- "The page around it is throwaway; this module isn't." (`skills/engineering/prototype/LOGIC.md:24`)
- "A throwaway route on its own is a vacuum: every variant looks fine in isolation." (`skills/engineering/prototype/UI.md:16`)
- "Three slightly-tweaked card grids isn't a UI prototype, it's wallpaper." (`skills/engineering/prototype/UI.md:54`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Two concrete, opinionated artefact shapes | UI branch assumes a routed JS web app; nothing for CLI, mobile or APIs |
| Pure logic module lifts straight into production | No time-box |
| Prototypes kept as primary sources on branches | Throwaway-branch capture assumes git discipline |
| Logic demos usable by non-developers | No explicit "is there a decision at all?" gate |

## Convergence

**Decision:** MUST. Base of the L1 skill [[mstack-proof-of-concept]].

**Why:** The only standalone prototype skill in the three packs; pstack has a prototype playbook, Osmani none.

**What goes where (into [[mstack-proof-of-concept]]):**

| Kept from Matt | Grafted from pstack |
|---|---|
| Logic vs UI branch pick | Opening gate: scope the decision first; "No decision means no prototype" → route to feature work |
| Shared rules + surface-the-state | "Propose variations the user didn't ask for" |
| Pure-module-in-throwaway-shell (LOGIC) | Screenshot each variant as evidence |
| `?variant=` on the real route (UI) | Scratch dir allowed for behavioural/timing probes (location conflict resolved by branch) |
| Capture to throwaway branch | |

**Additions:** a time-box line; a non-web fallback (CLI or API probe) noted as a gap in [[Gaps]].

**Pipeline role:** [[mstack-start]] inserts an optional "Prototype" checkbox in [[mstack-flow-feature]] when grilling leaves a question that needs a runnable answer; [[mstack-flow-visual-parity]] reuses the UI variant switcher.

## Related

- Same pack: [[mp-grill-with-docs]] · [[mp-wayfinder]] · [[mp-to-spec]] · [[mp-handoff]] · [[mp-codebase-design]] · [[mp-ask-matt]]
- Cluster: [[Cluster - Prototype]]
- Same job elsewhere: [[ps-playbook-prototype]] · [[ps-principle-exhaust-the-design-space]] · [[ps-arena]] · [[ps-statechart]] · [[ao-frontend-ui-engineering]]
- Pack overview: [[_Matt Pocock]]
