---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: writing-fragments
source_path: skills/in-progress/writing-fragments/SKILL.md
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

# writing-fragments

> The **explore** phase of writing: grill the user for raw fragments and append them to one file, with no structure yet.

## What it does

A grilling session that mines heterogeneous fragments (sharp sentences, vignettes, half-thoughts, quotes, a leading word) into a single markdown file separated by `---`. Structuring is left to `writing-shape` or `writing-beats`. Beta (`in-progress/`).

## When it fires

- User only (`disable-model-invocation: true`).

## How it works

1. Ask once where to save; remember the path.
2. Capture fragments from the very first prompt.
3. On first write: one H1 working title, nothing else.
4. Append silently; mention additions in passing.
5. Re-read the file before every write; never overwrite; honour "cut the last one", "merge those two".

## Notable ideas

- "the leading word is the most valuable fragment to land. It is load-bearing" (`skills/in-progress/writing-fragments/SKILL.md:38`)
- "Before every write: re-read the file from disk." (`:75`)
- Explore and exploit split into separate skills: the "split by sequence" rule from `writing-for-agents` in practice.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Stops premature structuring | Writing-only; off-mission for a coding pack |
| Re-read-before-write preserves user edits | No end condition besides the user stopping |

## Convergence

**Decision: DROP** (synthesis §4.1). Listed in [[Dropped]]. Human-facing writing in mstack is [[mstack-humanize]] (PS base).

Reusable idea: "re-read from disk before every write and preserve user edits" applies to any file the user co-edits, including the [[mstack-start]] pipeline file the user ticks and edits.

## Related

- Same pack: [[mp-writing-shape]], [[mp-writing-beats]], [[mp-grilling]], [[mp-writing-for-agents]]
- Cluster: [[Cluster - Writing]]
- Other packs: [[ps-technical-writing]], [[ps-unslop]], [[ao-idea-refine]]
- Pack overview: [[_Matt Pocock]]
