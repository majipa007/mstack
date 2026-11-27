---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: writing-shape
source_path: skills/in-progress/writing-shape/SKILL.md
upstream_commit: 6f7f783
lines: 79
phase: writing
invocation: user-only
tier: drop
cluster: "[[Cluster - Writing]]"
converges_into: ["[[Dropped]]"]
tags: [skill, pack/mattpocock, phase/writing, tier/drop]
updated: 26/11/2026
---

# writing-shape

> The **exploit** phase of writing: shape a fixed pile of raw material into an article, block by block, arguing the format of each block.

## What it does

Reads a raw-material file (read-only) and grows a separate article file one agreed block at a time, keeping track of which concepts are **grounded**. Beta (`in-progress/`).

## When it fires

- User only (`disable-model-invocation: true`).

## How it works

1. Read the whole pile.
2. Settle prerequisites: concepts the reader already has.
3. Offer 2-3 openings with different theses; the user picks or composes.
4. Grow block by block: "what does the reader need to hear next?", leaning only on grounded concepts; argue the format of each block.
5. Append each agreed block immediately; re-read before every write.
6. Loop until the user says it is done.

## Notable ideas

- "Every **concept** has to be **grounded** before a block can lean on it" (`skills/in-progress/writing-shape/SKILL.md:30`)
- "If I cut this, what breaks?" (`:48`)
- Gap naming: "Give me one now or we cut this section." (`:57`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Grounding applies dependency order to prose (grilling inverted) | Near-duplicate Grounding text with `writing-beats` |
| Explicit format trade-offs (prose vs list, table if a shape repeats 3+ times) | Writing-only |

## Convergence

**Decision: DROP** (synthesis §4.1). Listed in [[Dropped]]. The 03 shard doc suggested merging the three writing skills into one explore/exploit skill; synthesis overrides that with DROP.

Reusable idea: the Grounding rule (no block leans on an unintroduced concept) is a candidate line for [[mstack-principle-minimize-reader-load]] and for [[mstack-humanize]].

## Related

- Same pack: [[mp-writing-fragments]], [[mp-writing-beats]], [[mp-grilling]]
- Cluster: [[Cluster - Writing]]
- Other packs: [[ps-technical-writing]], [[ps-unslop]], [[ps-principle-minimize-reader-load]], [[ao-documentation-and-adrs]]
- Pack overview: [[_Matt Pocock]]
