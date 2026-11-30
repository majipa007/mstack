---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: to-spec
source_path: skills/engineering/to-spec/SKILL.md
upstream_commit: 6f7f783
lines: 75
phase: spec-planning
invocation: user-only
tier: must
cluster: "[[Cluster - Spec]]"
converges_into: ["[[mstack-requirements]]"]
tags: [skill, pack/mattpocock, phase/spec-planning, tier/must]
updated: 26/11/2026
---

# to-spec

> Turns the current conversation and codebase understanding into a PRD-style spec, with planned test seams, and publishes it to the tracker as `ready-for-agent`. No interview.

## What it does

Synthesises what has already been discussed (usually after `/grill-with-docs`) into a fixed-template spec. Its one interactive step is confirming the test seams.

## When it fires

User-only. Description: "no interview, just synthesis of what you've already discussed." Needs a configured tracker, otherwise it tells the user to run `/setup-matt-pocock-skills`.

## How it works

1. Explore the repo; use glossary vocabulary; respect ADRs.
2. Sketch the **test seams**: prefer existing seams, use the highest one, aim for one. Confirm with the user.
3. Fill the template and publish with label `ready-for-agent`:
   - Problem Statement · Solution · User Stories (long, numbered) · Implementation Decisions · Testing Decisions (incl. prior art) · Out of Scope · Further Notes

## Notable ideas

- "Do NOT interview the user; just synthesize what you already know." (`skills/engineering/to-spec/SKILL.md:7`)
- "Use the highest seam possible... the ideal number is one." (`skills/engineering/to-spec/SKILL.md:15`)
- No file paths or code snippets, except a prototype snippet that "encodes a decision more precisely than prose can" (`skills/engineering/to-spec/SKILL.md:55-57`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Clean split from grilling: synthesis only | "A LONG, numbered list" of user stories bloats specs |
| Test-seam planning inside the spec ties planning to design and TDD | No spec-level acceptance criteria (pushed down to tickets) |
| Prototype-snippet exception is a precise escape hatch | No non-functional, rollout, security or boundaries section |
| Bans paths that go stale | Hard dependency on a configured tracker |

## Convergence

**Decision:** MUST, as the base of [[mstack-requirements]].

**Why:** Best base in [[Cluster - Spec]]: synthesis-not-interview, seam planning and the prototype exception have no equal in the other packs. Osmani supplies the missing rigour.

**What goes where (into [[mstack-requirements]]):**

| Kept from to-spec | Grafted from others |
|---|---|
| No-interview synthesis step | Osmani assumptions block |
| Test-seam sketch + one confirmation | Osmani **Always / Ask first / Never** boundaries; seed "Ask first" with org-policy items: production credentials, API keys, live firewall/network rules, PDPA data (retention, cross-border transfer, third-party sharing) |
| Problem / Solution / Implementation / Testing Decisions / Out of Scope | Osmani "Out of Scope (Deferred)", delta specs for post-ship changes, success-criteria reframing ("faster" → a measurable target) |
| No-paths rule + prototype-snippet exception | Spec-level acceptance criteria |
| | Replace "LONG" user-story list with concise stories |

**Rejected:** Osmani's Commands / Project Structure / Code Style spec sections (they belong in CLAUDE.md). The hard `/setup-matt-pocock-skills` dependency becomes [[mstack-setup]] with a local markdown default (`.scratch/<feature>/`); external trackers are optional adapters.

**Pipeline role:** [[mstack-start]] adds a "Spec" checkbox to [[mstack-flow-feature]] when the task is multi-session; the step must run in the same window as grilling.

## Related

- Same pack: [[mp-grill-with-docs]] · [[mp-to-tickets]] · [[mp-wayfinder]] · [[mp-prototype]] · [[mp-codebase-design]] · [[mp-implement-spec]] · [[mp-ask-matt]]
- Cluster: [[Cluster - Spec]]
- Same job elsewhere: [[ao-spec-driven-development]] · [[ao-command-spec]] · [[ao-constraint-driven-development]] · [[ps-playbook-feature]]
- Pack overview: [[_Matt Pocock]]
