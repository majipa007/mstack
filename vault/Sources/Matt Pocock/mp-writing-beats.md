---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: writing-beats
source_path: skills/in-progress/writing-beats/SKILL.md
upstream_commit: 6f7f783
lines: 67
phase: writing
invocation: user-only
tier: drop
cluster: "[[Cluster - Writing]]"
converges_into: ["[[Dropped]]"]
tags: [skill, pack/mattpocock, phase/writing, tier/drop]
updated: 26/11/2026
---

# writing-beats

> An alternative **exploit** phase: build an article as a choose-your-own-adventure walk of beats, each reachable only from grounded concepts.

## What it does

From a raw-material file, offers 2-3 candidate beats at each step, writes only the chosen beat, then offers the next reachable beats. Beta (`in-progress/`).

## When it fires

- User only (`disable-model-invocation: true`).

## How it works

1. Settle prerequisites (grounded concepts).
2. Offer 2-3 starting beats; say what each grounds; preview what each unlocks.
3. Write only the chosen beat.
4. Re-read the file; offer 2-3 reachable next beats.
5. Loop until the journey ends naturally, "not when the pile is empty".

## Notable ideas

- "If a "beat" needs five paragraphs and three subheadings, it's not a beat; it's two beats glued together." (`skills/in-progress/writing-beats/SKILL.md:50`)
- "A candidate beat is only reachable if everything it requires is already grounded" (`:36`)
- "Append one beat at a time. Never write ahead." (`:62`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Article as a graph walk: same frontier logic as `grilling` | Duplicates `writing-shape`'s Grounding text |
| Offers options with what each unlocks | Two exploit skills with overlapping purpose; design unsettled |

## Convergence

**Decision: DROP** (synthesis §4.1). Listed in [[Dropped]].

Reusable idea for the [[mstack-start]]: "offer 2-3 options and say what each unlocks" is a good shape when the initiator cannot classify a task confidently (for example, offer [[mstack-flow-bug-fix]] vs [[mstack-flow-feature]] and say which steps each brings).

## Related

- Same pack: [[mp-writing-shape]], [[mp-writing-fragments]], [[mp-grilling]]
- Cluster: [[Cluster - Writing]]
- Other packs: [[ps-technical-writing]], [[ps-unslop]], [[ao-documentation-and-adrs]]
- Pack overview: [[_Matt Pocock]]
