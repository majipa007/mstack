---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: to-questionnaire
source_path: skills/productivity/to-questionnaire/SKILL.md
upstream_commit: 6f7f783
lines: 54
phase: spec-planning
invocation: user-only
tier: nice
cluster: "[[Cluster - Grilling and Intent]]"
converges_into: ["[[mstack-deep-dive]]"]
tags: [skill, pack/mattpocock, phase/spec-planning, tier/nice]
updated: 26/11/2026
---

# to-questionnaire

> Turn a decision the user cannot make alone into a Markdown questionnaire for the one person who can.

## What it does

Reverses grilling. When the knowledge sits with a third party (stakeholder, client, ops owner), it interviews the user only about the *send* and writes a structured, async-friendly questionnaire for the recipient.

## When it fires

- User only (`disable-model-invocation: true`).

## How it works

1. **Who is it going to?** Role, expertise, relationship, in one exchange. Done when the recipient and their knowledge gap are known.
2. **What do you need back?** The decisions or facts the user needs, in one exchange. Done when there is a concrete list.
3. **Write it** to `to-questionnaire-<slug>.md` from the template: Purpose, From/To, Context, How to answer, themed `##` sections, one-idea questions with answer stubs, "Anything else?". Done when every item from step 2 has a question.

## Notable ideas

- "**Grill the send, not the subject.**" (`skills/productivity/to-questionnaire/SKILL.md:9`)
- "Order questions most-important-first, since async means you may only get one pass" (`:20`)
- "Partial answers and "I don't know" are useful" (`:36`)
- Each step ends on a "Done when" line.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Fills the "I can't answer this; someone else can" gap other packs leave | No step to merge answers back into a spec or ADR |
| Checkable "Done when" per step | Single recipient only |
| Async-aware ordering and answer stubs | |

## Convergence

**Decision: NICE. No dedicated mstack target; closest is [[mstack-deep-dive]]** (as a branch). Synthesis §4.1 lists it NICE; the 03 shard doc calls it the "stakeholder" branch of planning.

| Part | Goes into |
|---|---|
| "Grill the send, not the subject" branch: when a frontier question is a decision the user lacks the knowledge for, offer to write a questionnaire instead of guessing | [[mstack-deep-dive]] (one paragraph + template as a disclosed reference file) |
| Optional pipeline step "Stakeholder questionnaire" | [[mstack-start]] can offer it as an unticked step in [[mstack-flow-feature]] when the grilling round surfaces an external dependency |
| Missing merge-back step | New: [[mstack-requirements]] reads a returned questionnaire as input. Logged in [[Gaps]] |

InCorp_SG note: a questionnaire sent outside the organisation may carry project or customer data. Use placeholders for customer PII and flag third-party sharing for PDPA review.

## Related

- Same pack: [[mp-grilling]], [[mp-to-spec]], [[mp-grill-with-docs]]
- Cluster: [[Cluster - Grilling and Intent]]
- Other packs: [[ao-interview-me]], [[ao-spec-driven-development]], [[ps-sharpen]]
- Pack overview: [[_Matt Pocock]]
