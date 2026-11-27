---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: grill-with-docs
source_path: skills/engineering/grill-with-docs/SKILL.md
upstream_commit: 6f7f783
lines: 7
phase: ideation
invocation: user-only
tier: must
cluster: "[[Cluster - Grilling and Intent]]"
converges_into: ["[[mstack-grill-docs]]"]
tags: [skill, pack/mattpocock, phase/ideation, tier/must]
updated: 26/11/2026
---

# grill-with-docs

> A one-line wrapper that runs the `grilling` interview and the `domain-modeling` discipline together, so the interview leaves a glossary and ADRs behind.

## What it does

Sharpens a plan or design by relentless interview and records resolved terms in `GLOSSARY.md` and hard decisions as ADRs while it goes. All behaviour comes from two other skills; the body adds nothing else.

## When it fires

User-only (`disable-model-invocation: true`). The router makes it step 1 of the main flow "whenever you are **working in a working directory**" (`skills/engineering/ask-matt/SKILL.md:19`). Without a repo, use `grill-me` instead.

## How it works

1. Call the Skill tool for `grilling`: model the problem as a design tree, ask the whole **frontier** per round, each question with a recommended answer; facts come from the agent, decisions from the user; no action until shared understanding is confirmed.
2. Call the Skill tool for `domain-modeling`: challenge terms against the glossary, update `GLOSSARY.md` inline, offer an ADR only when the three-part gate passes.

## Notable ideas

- The whole body: "Call the Skill tool twice, for "grilling" and "domain-modeling"." (`skills/engineering/grill-with-docs/SKILL.md:7`)
- **Composition by reference**: one source of truth per concept, no duplicated grilling text in the pack.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Zero duplication; tiny and cheap | Empty shell on a harness that cannot call nested skills |
| Stateful: decisions survive the session as glossary and ADRs | No stopping budget; "relentless" can over-interview small tasks |
| Frontier rounds are faster than one question per turn | No summary artefact; relies on `/to-spec` following in the same window |

## Convergence

**Decision:** MUST. Becomes [[mstack-grill-docs]], the same alias shape: call [[mstack-deep-dive]] and [[mstack-glossary]].

**Why:** Keep Matt's alias pattern (one model-invoked primitive, thin user wrappers). The grilling improvements land in [[mstack-deep-dive]], so the alias inherits them for free.

**What goes where:**

| Part | Target |
|---|---|
| Two-skill composition | [[mstack-grill-docs]] (body stays one or two lines) |
| Stop budget / "when grilling is overkill" | [[mstack-deep-dive]] (graft Osmani `interview-me` stop test and fake-yes list) |
| Summary artefact gap | [[mstack-deep-dive]] exit step: restate block with mandatory Out-of-scope line (Osmani), which [[mstack-requirements]] reads |
| Placement in a pipeline | [[mstack-start]] proposes it as the first checkbox of [[mstack-flow-feature]] when a repo is present |

## Related

- Same pack: [[mp-grilling]] · [[mp-grill-me]] · [[mp-domain-modeling]] · [[mp-to-spec]] · [[mp-ask-matt]] · [[mp-triage]] · [[mp-wayfinder]]
- Cluster: [[Cluster - Grilling and Intent]]
- Same job elsewhere: [[ao-interview-me]] · [[ao-idea-refine]] · [[ps-sharpen]] · [[ps-reframe]] · [[ps-in-your-own-words]]
- Pack overview: [[_Matt Pocock]]
