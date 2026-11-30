---
type: mstack-target
name: mstack-proof-of-concept
aliases: [proof-of-concept, prototype, mstack-prototype]
formerly: mstack-prototype
layer: L1
status: built
invocation: user-only
sources: ["[[mp-prototype]]", "[[ps-playbook-prototype]]", "[[ps-principle-exhaust-the-design-space]]", "[[ps-principle-experience-first]]"]
cluster: "[[Cluster - Prototype]]"
tags: [mstack, layer/L1, status/built, phase/design]
updated: 27/11/2026
---

> [!note] User-only since 30/11/2026
> Only `start` and `help` are model-invoked, so mstack never takes a request from another skill pack. Run it as `/mstack:proof-of-concept` or as a `start` step.

# mstack-proof-of-concept

> Throwaway code that settles one named decision: a pure logic module you can lift later, or several structurally different UI variants on the real route behind a switcher.

*Formerly `prototype`. Origin: Matt Pocock's prototype, pstack's playbook prototype, pstack's principle exhaust-the-design-space, pstack's principle experience-first.*

> [!success] Built 27/11/2026
> A close port of `mattpocock_skills/skills/engineering/prototype/SKILL.md`, `mattpocock_skills/skills/engineering/prototype/UI.md`, `mattpocock_skills/skills/engineering/prototype/LOGIC.md`, in `skills/proof-of-concept/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

The L0 rule "a fork you can settle by running something → prototype it instead of asking" needs a procedure. This is it. The [[mstack-start]] inserts it before implement when a feature has a design fork.

## Fires on / stays quiet on

| Fires on | Stays quiet on |
|---|---|
| "sanity-check this state model", "does this logic feel right" | Production feature work |
| "what should this UI look like", "show me a few options" | A decision already made |
| A grilling question that an experiment could answer | A question only the user's preference can settle |

**Draft description:** "Build a throwaway prototype that answers one design question. Use when a state model, logic or UI choice could be settled by running something, even when the answer looks obvious and asking seems faster. The skill names the decision first and shows evidence per variant, never ships the prototype as production code."

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-prototype]] | Pick a branch (logic vs UI); liftable logic module; UI variants on one route via `?variant=`; surface state after every action; keep as a primary source |
| Graft | [[ps-playbook-prototype]] | Opening gate: "No decision means no prototype." Variants behind one switcher; propose a variation the user didn't ask for; "throwaway" said plainly |
| Graft | [[ps-principle-exhaust-the-design-space]] | Build 2-3 competing prototypes, not one |
| Graft | [[ps-principle-experience-first]] | Start from what the user sees (closest target) |

## Steps sketch

1. Name the decision the prototype exists to make. No decision → route back to the feature flow.
2. Pick the branch: logic or UI.
3. Logic: a pure module with no I/O, close to where it will be used (a scratch dir is fine for timing or behaviour probes). Print the state after each action.
4. UI: 2-3 structurally different variants on the real route, behind one switcher. Add one the user didn't ask for.
5. Observe: screenshot each variant or dump state. The observation is the test.
6. Recommend one, say "throwaway", commit to a throwaway branch so it stays a primary source.
7. Feed the decision back into [[mstack-deep-dive]] or [[mstack-requirements]].

## Open questions

1. Location: Matt (next to the target) vs pstack (scratch dir). Lean: by branch, UI on the real route, logic probes in scratch.
2. Does the throwaway branch get pushed, or stay local?
3. When does a prototype graduate to [[mstack-compare-options]] (several full attempts)?

## Related

[[Cluster - Prototype]] · [[mstack-compare-options]] · [[mstack-deep-dive]] · [[mstack-flow-feature]] · [[mstack-flow-visual-parity]] · [[ps-sharpen]]
