---
type: cluster
name: Spec
cluster_no: 2
members: ["[[mp-to-spec]]", "[[ao-spec-driven-development]]", "[[ao-command-spec]]", "[[ps-figure-it-out]]", "[[ps-playbook-multi-phase-plan]]"]
base: "[[mp-to-spec]]"
target: ["[[mstack-requirements]]"]
tags: [cluster, cluster/spec, phase/spec-planning]
updated: 26/11/2026
---

# Cluster - Spec

> Turn an agreed intent into a durable spec. Matt's "synthesize, do not re-interview" spec is the base; Osmani adds assumptions, boundaries, deferred scope and delta specs. pstack has no spec skill by design.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-to-spec]] | 75 lines. Synthesize from the conversation (no interview), agree test seams, publish to the tracker as `ready-for-agent` |
| Addy Osmani | [[ao-spec-driven-development]] | 307 lines. Phase 0 capability map, then SPECIFY → PLAN → TASKS → IMPLEMENT with a human gate per phase |
| Addy Osmani | [[ao-command-spec]] | 22-line slash command that invokes the skill above |
| pstack | [[ps-figure-it-out]] | Adjacent: Phase A of an auditable playbook for large work; not a spec |
| pstack | [[ps-playbook-multi-phase-plan]] | Adjacent: a plan file of PRs with unit/live/perf boxes (see [[Cluster - Tickets]]) |

pstack's position: "the best spec is code" (`README.md:271`, pstack).

## Side-by-side procedure

| Element | [[mp-to-spec]] | [[ao-spec-driven-development]] |
|---|---|---|
| Interview? | "Do NOT interview the user; just synthesize" | Phase 1 asks clarifying questions until concrete |
| Assumptions | Not explicit | `ASSUMPTIONS I'M MAKING:` block, "Correct me now or I'll proceed" |
| Testing | Sketch test seams, "Use the highest seam possible", check with the user | Testing Strategy section (framework, location, coverage) |
| Sections | Problem, Solution, user stories, Implementation Decisions, Testing Decisions, Out of Scope | Objective, Commands, Structure, Code Style, Testing, Boundaries, Success Criteria, Out of Scope (Deferred), Open Questions |
| Staleness | No file paths or code snippets (prototype snippets excepted) | Includes Commands and Project Structure |
| After writing | Publish to tracker with `ready-for-agent` | "STOP YOUR TURN IMMEDIATELY" for approval |
| Change over time | None | Version label (`— V1`), delta specs `SPEC-<change>.md` with `Status:` |
| Scope check | None | Phase 0 capability map, only when one ask bundles several capabilities |

Quotes:

- "Do NOT interview the user; just synthesize what you already know." (`skills/engineering/to-spec/SKILL.md:7`, Matt)
- "Park it under Out of Scope (Deferred) — captured without expanding the current cycle." (`skills/spec-driven-development/SKILL.md:276`, Osmani)

## Best base

[[mp-to-spec]]. The split "grilling interviews, spec synthesizes" is cleaner than a spec skill that re-interviews. The test-seam step is unique and feeds [[mstack-test-first]] directly (seams agreed here skip the seam confirmation in TDD).

## Grafts

| Element | Source | Lands in |
|---|---|---|
| Assumptions block at the top of the spec (stated, not a question round; grilling already ran) | [[ao-spec-driven-development]] | [[mstack-requirements]] template |
| Three-tier Boundaries: Always / Ask first / Never. Seed "Ask first" with production credentials, API keys, live firewall/network rules, personal-data retention, cross-border transfer, third-party sharing (PDPA) | [[ao-spec-driven-development]] + InCorp_SG policy | [[mstack-requirements]] template |
| "Out of Scope (Deferred)" wording so ideas are parked, not lost | [[ao-spec-driven-development]] | [[mstack-requirements]] template |
| Delta specs and version label for post-ship changes | [[ao-spec-driven-development]] | [[mstack-requirements]] "change a shipped spec" mode |
| Reframe instructions as success criteria ("faster" becomes "LCP < 2.5s") | [[ao-spec-driven-development]] | [[mstack-requirements]] Success Criteria section |
| Phase 0 capability map, only when the ask bundles several capabilities | [[ao-spec-driven-development]] | [[mstack-requirements]] optional first step; feeds [[mstack-flow-multi-phase-plan]] |

## Rejected elements and why

- Commands / Project Structure / Code Style sections ([[ao-spec-driven-development]]): they restate the environment, which belongs in CLAUDE.md. Matt calls such content a cache "earning its load only when the lookup is expensive" (`skills/productivity/writing-for-agents/SKILL.md`, Pruning).
- Per-phase human gate SPECIFY → PLAN → TASKS → IMPLEMENT: one approval of spec plus tickets is enough. The initiator's checklist confirmation already gives the user a gate up front.
- Re-interviewing inside the spec step: grilling owns that ([[Cluster - Grilling and Intent]]).
- File paths in the spec: go stale (Matt), and the spec is durable.
- pstack's "no planning" stance as a default: kept as an allowed route (prototype-first, see [[Cluster - Prototype]]), not the default for multi-ticket work.

## Converges into

- [[mstack-requirements]] (L2, user-only): Matt base + Osmani grafts.
- Boundary seeds also feed [[mstack-always-on]] (the InCorp_SG pause list) and [[mstack-ref-security]].
- Gap: success criteria are never checked against production telemetry after ship. Logged in [[Gaps]] (G6).

Initiator role ([[mstack-start]]): supplies the `- [ ] Write spec` step. Draft default: on for [[mstack-flow-feature]] when more than one or two files change; off for [[mstack-flow-bug-fix]]; the delta-spec mode is proposed when a spec for the area already exists.

## Open questions

1. Q4 in the synthesis: how much planning ceremony? Lean: keep the chain but skip the spec for 1-2 obvious files, and allow prototype-first.
2. Where do specs live: `docs/specs/` or `.scratch/<feature>/`? (Q7 settled the task target as local markdown; the spec path is still open.)
3. Should the spec stop the turn for approval (Osmani) or publish and continue (Matt)? Lean: the initiator's checklist already asked; stop only when the spec changed a ticked assumption.

## Related

[[Cluster - Grilling and Intent]] · [[Cluster - Tickets]] · [[Cluster - TDD]] · [[Cluster - Prototype]] · [[_Matt Pocock]] · [[_Addy Osmani]] · [[_pstack]]
