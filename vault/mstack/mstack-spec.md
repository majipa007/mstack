---
type: mstack-target
name: mstack-spec
layer: L2
status: draft
invocation: user-only
sources: ["[[mp-to-spec]]", "[[ao-spec-driven-development]]", "[[ao-command-spec]]"]
cluster: "[[Cluster - Spec]]"
tags: [mstack, layer/L2, status/draft, phase/spec-planning]
updated: 26/11/2026
---

# mstack-spec

> Synthesise the agreed intent into a durable spec without re-interviewing: assumptions stated, test seams agreed, Always / Ask first / Never boundaries, success criteria as numbers, and deferred scope parked, not lost.

## Purpose

Turns a grilled conversation into the contract that [[mstack-tickets]], [[mstack-implement]] and the Spec axis of [[mstack-review-diff]] all read. "Do NOT interview the user; just synthesize what you already know." (`MP/skills/engineering/to-spec/SKILL.md:7`).

## Typed as / offered when

- Typed: `/mstack:spec` after grilling, or `/mstack:spec change <name>` for a shipped spec.
- Offered by [[mstack-start]] for L features; skipped for S and most M.

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-to-spec]] | Synthesis, not interview; Problem / Solution / user stories / Implementation and Testing Decisions / Out of Scope; test seams ("the ideal number is one"); no file paths or snippets |
| Graft | [[ao-spec-driven-development]] | Assumptions block; Always / Ask first / Never; "Out of Scope (Deferred)" (`:276`); success criteria as numbers ("faster" → "LCP < 2.5s"); delta specs with version label; capability map only for bundled asks |
| Merge | [[ao-command-spec]] | New vs change routing; never overwrite a shipped spec |
| Rejected | [[ao-spec-driven-development]] | Commands / Structure / Code Style sections (belong in CLAUDE.md); per-phase human gates |

## Steps sketch

1. Bundled ask? Draw a short capability map first and split.
2. Write the Assumptions block (stated, not asked: grilling already ran).
3. Draft sections; use glossary terms; no file paths.
4. Boundaries: seed **Ask first** with production credentials, API keys, live firewall/network rules, personal-data retention, cross-border transfer and third-party sharing (PDPA, InCorp_SG).
5. Success criteria as measurable numbers (feeds gap G6, spec → telemetry).
6. Sketch test seams and check them with the user once ([[mstack-tdd]] then skips seam confirmation).
7. Save to one known path; post-ship changes become `SPEC-<change>.md` delta specs.
8. One approval for spec plus tickets, then hand over to [[mstack-tickets]].

## Open questions

1. Spec location: `.scratch/<feature>/spec.md` (Matt), `SPEC.md` (Osmani), or linked from the plan file?
2. Does the PDPA "Ask first" seed trigger a compliance-review step in [[mstack-ship]] automatically?
3. Keep Matt's "publish to tracker as `ready-for-agent`" step?

## Related

[[Cluster - Spec]] · [[mstack-grilling]] · [[mstack-grill-docs]] · [[mstack-tickets]] · [[mstack-flow-multi-phase-plan]] · [[ps-figure-it-out]]
