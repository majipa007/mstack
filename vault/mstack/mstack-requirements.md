---
type: mstack-target
name: mstack-requirements
aliases: [requirements, spec, mstack-spec]
formerly: mstack-spec
layer: L2
status: built
invocation: user-only
sources: ["[[mp-to-spec]]", "[[ao-spec-driven-development]]", "[[ao-command-spec]]"]
cluster: "[[Cluster - Spec]]"
tags: [mstack, layer/L2, status/built, phase/spec-planning]
updated: 27/11/2026
---

# mstack-requirements

> Synthesise the agreed intent into a durable spec without re-interviewing: assumptions stated, test seams agreed, Always / Ask first / Never boundaries, success criteria as numbers, and deferred scope parked, not lost.

*Formerly `spec`. Origin: Matt Pocock's to-spec, Addy Osmani's spec-driven-development, Addy Osmani's command-spec.*

> [!success] Built 27/11/2026
> A close port of `skills/engineering/to-spec/SKILL.md`, in `skills/requirements/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

Turns a grilled conversation into the contract that [[mstack-task-list]], [[mstack-build]] and the Spec axis of [[mstack-review]] all read. "Do NOT interview the user; just synthesize what you already know." (`MP/skills/engineering/to-spec/SKILL.md:7`).

## Typed as / offered when

- Typed: `/mstack:requirements` after grilling, or `/mstack:requirements change <name>` for a shipped spec.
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
6. Sketch test seams and check them with the user once ([[mstack-test-first]] then skips seam confirmation).
7. Save to one known path; post-ship changes become `SPEC-<change>.md` delta specs.
8. One approval for spec plus tickets, then hand over to [[mstack-task-list]].

## Open questions

1. Spec location: `.scratch/<feature>/spec.md` (Matt), `SPEC.md` (Osmani), or linked from the plan file?
2. Does the PDPA "Ask first" seed trigger a compliance-review step in [[mstack-release-check]] automatically?
3. Keep Matt's "publish to tracker as `ready-for-agent`" step?

## Related

[[Cluster - Spec]] · [[mstack-deep-dive]] · [[mstack-grill-docs]] · [[mstack-task-list]] · [[mstack-flow-multi-phase-plan]] · [[ps-figure-it-out]]
