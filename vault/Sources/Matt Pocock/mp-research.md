---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: research
source_path: skills/engineering/research/SKILL.md
upstream_commit: 6f7f783
lines: 12
phase: ideation
invocation: model
tier: must
cluster: "[[Cluster - Research]]"
converges_into: ["[[mstack-source-check]]"]
tags: [skill, pack/mattpocock, phase/ideation, tier/must]
updated: 26/11/2026
---

# research

> Delegates reading to a background agent that investigates a question against primary sources and leaves one cited Markdown file in the repo.

## What it does

Keeps the user working while an agent reads. The output is input to planning ("research feeds the thinking rather than replacing it", `skills/engineering/ask-matt/SKILL.md:88`), not a decision.

## When it fires

Model-invoked: "Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated to a background agent." Also resolves `wayfinder:research` tickets.

## How it works

1. Spawn a background agent with a fresh context window.
2. It investigates **primary sources** (official docs, source code, specs, first-party APIs) and traces every claim to its owner.
3. It writes one Markdown file citing each claim.
4. It saves it where the repo keeps notes (or somewhere sensible) and says where.

## Notable ideas

- "Follow every claim back to the source that owns it." (`skills/engineering/research/SKILL.md:10`)
- Background by default: "so you keep working while it reads" (`skills/engineering/research/SKILL.md:6`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Extremely short; the value is in routing (AFK, feeds grilling) | No source-trust rubric or hierarchy |
| Primary-source rule | No conflicting-source handling, no output template, no date stamp |
| Cited file is a durable artefact | No prompt-injection caution for fetched pages |

## Convergence

**Decision:** MUST, as one half of [[mstack-source-check]].

**Why:** [[Cluster - Research]] picks Matt's background-agent, cited-file shape as the base mode. Osmani `source-driven-development` supplies the trigger moment (version-dependent API code written from memory) and the citing discipline.

**What goes where (into [[mstack-source-check]]):**

| Kept from Matt | Grafted from Osmani |
|---|---|
| Background agent, fresh context | DETECT step: identify stack and versions first |
| Primary sources only, trace each claim | Source hierarchy; write `UNVERIFIED:` when no source is found; "Confidence is not evidence" |
| One cited Markdown file, saved per repo convention | Fetched docs are untrusted data (also an [[mstack-always-on]] rule) |
| | Date-stamp and commit-pin claims (from Matt's `chief-of-staff` idea) |

**Placement rule:** doc citations go in the PR or commit (via [[mstack-commit-and-pr]]), not in code comments. pstack `how` / `why` stay as optional extras.

**Compliance note (InCorp_SG):** research that sends repo code or customer data to an external service is third-party sharing under PDPA and needs compliance review; no customer PII in research files (use placeholders).

**Pipeline role:** [[mstack-start]] offers "Research (background)" as an optional early checkbox when the task depends on an external API or framework version; [[mstack-wayfinder]] uses it for research tickets.

## Related

- Same pack: [[mp-wayfinder]] · [[mp-grill-with-docs]] · [[mp-ask-matt]] · [[mp-chief-of-staff]]
- Cluster: [[Cluster - Research]]
- Same job elsewhere: [[ao-source-driven-development]] · [[ps-how]] · [[ps-why]]
- Pack overview: [[_Matt Pocock]]
