---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Prototype
source_path: skills/poteto-mode/playbooks/prototype.md
upstream_commit: b1fbf4b
lines: 14
phase: design
invocation: by-reference
tier: must
cluster: "[[Cluster - Prototype]]"
converges_into: ["[[mstack-proof-of-concept]]"]
tags: [skill, playbook, pack/pstack, phase/design, tier/must]
updated: 26/11/2026
---

# Prototype

> You own the decision, not the code: name the decision first, build throwaway variants behind one switcher, observe, recommend, hand the direction to Feature.

## What it does

The one playbook where polish and the verification bar invert: speed over quality, the rigour is in choosing the design cheaply. Covers visual decisions and empirical forks (behaviour, timing, approach).

## When it fires

Read by path from `/poteto-mode`, and by the non-negotiable "A fork you could settle by running something → prototype it ... instead of asking" (`skills/poteto-mode/SKILL.md:21`).

## How it works

1. Scope the decision (layout, interaction, density, behaviour, timing). No decision means no prototype: route to Feature.
2. Gather references (prior art, moodboard) when the space is open; let the user pick directions. Skip when set.
3. Build throwaway in an isolated scratch dir: lightest stack for visuals, smallest script for behaviour. No framework, tests or abstractions.
4. Compare variants behind one switcher, each labelled.
5. Verify by observation: screenshots per variant, or logged timing/output.
6. Present alternatives, tradeoffs, recommendation; hand the chosen direction to Feature (or `architect`).

## Notable ideas

- "No decision means no prototype. Route to Feature." (`skills/poteto-mode/playbooks/prototype.md:7`)
- "Propose variations the user didn't ask for, throw an approach away and try another." (`prototype.md:5`)
- "The observation is the test here, not an assertion." (`prototype.md:11`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Decision-first gate stops aimless prototypes | Scratch dir means UI variants lack real data and layout (Matt: "A throwaway route on its own is a vacuum") |
| Variant switcher makes comparison cheap | No guidance for keeping a liftable logic module |
| Covers empirical forks, not just UI | Moodboard step assumes web search |

## Convergence

**Decision: MUST as a graft into [[mstack-proof-of-concept]]** (Matt `prototype` is the base, synthesis cluster 5).

- Graft: "No decision means no prototype" gate, variant switcher, "observation is the test", unrequested variations.
- Keep Matt's rules over pstack's where they differ: UI variants on the real route; behavioural probes may use a scratch dir; keep the pure logic module liftable.
- The non-negotiable "settle by running, don't ask" goes into [[mstack-always-on]].

## As an mstack flow

Initiator route: **design question / spike**. Cues: "which is better", "not sure how this should feel", "would X be fast enough", any fork settleable by running. Usually inserted as an optional step inside [[mstack-flow-feature]] rather than a flow of its own.

- [x] Name the decision the prototype exists to make (none → route to feature) → [[mstack-proof-of-concept]]
- [ ] Gather prior art / references when the space is open → [[mstack-check-docs]]
- [x] Build throwaway variants (UI on the real route, logic as a pure module) → [[mstack-proof-of-concept]]
- [x] Put variants behind one labelled switcher → [[mstack-proof-of-concept]]
- [x] Observe: screenshots or logged timing/output → [[mstack-principle-prove-it-works]]
- [x] Recommend with tradeoffs; say plainly it is throwaway → [[mstack-proof-of-concept]]
- [ ] Record the decision as an ADR → [[mstack-glossary]]
- [ ] Hand the chosen direction to the feature flow → [[mstack-flow-feature]]

## Related

- Siblings: [[ps-playbook-feature]] · [[ps-playbook-multi-phase-plan]] · [[_pstack]]
- pstack skills: [[ps-principle-exhaust-the-design-space]] · [[ps-arena]] · [[ps-architect]]
- Cluster: [[Cluster - Prototype]]
- Other packs: [[mp-prototype]] · [[ao-idea-refine]] · [[ao-frontend-ui-engineering]]
