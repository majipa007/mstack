---
type: cluster
name: Prototype
cluster_no: 5
members: ["[[mp-prototype]]", "[[ps-playbook-prototype]]", "[[ps-principle-exhaust-the-design-space]]"]
base: "[[mp-prototype]]"
target: ["[[mstack-proof-of-concept]]"]
tags: [cluster, cluster/prototype, phase/design]
updated: 26/11/2026
---

# Cluster - Prototype

> Build a throwaway to settle a design question by observation instead of debate. Matt's two-branch skill is the base; pstack adds the decision-first gate and unrequested variants. Osmani has no prototype skill.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-prototype]] | 26 lines + `LOGIC.md` (67) + `UI.md` (112). Pick a branch: pure logic module, or UI variants on the real route via `?variant=` |
| pstack | [[ps-playbook-prototype]] | 14 lines. "No decision means no prototype"; scratch dir; variants behind one switcher; observation is the test |
| pstack | [[ps-principle-exhaust-the-design-space]] | 9 lines. Build 2-3 competing prototypes for novel decisions (rule lives in the description only) |

## Side-by-side procedure

| Element | [[mp-prototype]] | [[ps-playbook-prototype]] |
|---|---|---|
| Gate | "Pick a branch": logic vs UI | Scope the decision first; "No decision means no prototype. Route to Feature." |
| Location | Close to where it will be used | Isolated scratch dir, separate from production source |
| Variants | UI: several on one route via `?variant=` | Behind one switcher, each labelled; propose variants the user did not ask for |
| Evidence | "Surface the state" after every action or variant switch | Screenshot each variant, or log timing/output; "The observation is the test here" |
| After | Commit to a throwaway branch, keep as a primary source | Say plainly that it is throwaway; hand the decision to Feature |

Quotes:

- "Surface the state." (`skills/engineering/prototype/SKILL.md:25`, Matt)
- "No decision means no prototype. Route to Feature." (`skills/poteto-mode/playbooks/prototype.md:7`, pstack)

## Best base

[[mp-prototype]]: two concrete branches (logic, UI), a liftable pure logic module, and the rule that the throwaway branch is kept as a primary source for the spec and tickets.

## Grafts

| Element | Source | Lands in |
|---|---|---|
| Opening gate: name the decision the prototype exists to make; no decision, no prototype | [[ps-playbook-prototype]] | [[mstack-proof-of-concept]] step 0 |
| "Propose variations the user didn't ask for" | [[ps-playbook-prototype]] | [[mstack-proof-of-concept]] UI branch |
| Reply contract: variants, evidence, trade-offs, recommendation, path, "throwaway" stated plainly | [[ps-playbook-prototype]] | [[mstack-proof-of-concept]] close |
| 2-3 competing builds for novel decisions | [[ps-principle-exhaust-the-design-space]] | [[mstack-proof-of-concept]] variants rule (principle not ported separately) |

Location conflict, resolved by branch: UI variants live next to the target on the real route (Matt), because a UI variant needs the real route. Behavioural or timing probes may use a scratch dir (pstack).

## Rejected elements and why

- Scratch dir for every prototype (pstack): breaks UI variants that need real routing and data.
- A separate principle file for exhaust-the-design-space: its rule is only in the description; it fits as one line in [[mstack-proof-of-concept]]. See [[Dropped]].

## Converges into

- [[mstack-proof-of-concept]] (L1, model-invoked): fires on "sanity-check this state model", "explore what the UI should look like", or a fork that a run can settle.
- [[mstack-always-on]] line: "A fork you can settle by running something, prototype it instead of asking."
- A prototype-first route is an allowed alternative to spec-first (synthesis Q4).

Initiator role ([[mstack-start]]): supplies `- [ ] Prototype to decide <X>`. The initiator should only propose it when it can name the decision (the pstack gate), and pre-fill X. Draft default: off, proposed when grilling leaves a fork a run can settle.

## Open questions

1. Should a prototype commit to a throwaway branch (Matt) or never be committed (pstack)? Lean: throwaway branch, so the spec can cite it.
2. Does [[mstack-proof-of-concept]] need a separate `visual-parity` hand-off for UI migrations? See [[mstack-flow-visual-parity]].

## Related

[[Cluster - Architecture]] · [[Cluster - Grilling and Intent]] · [[Cluster - Spec]] · [[ps-arena]] · [[_Matt Pocock]] · [[_pstack]]
