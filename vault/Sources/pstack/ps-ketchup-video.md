---
type: source-skill
author: Lauren Tan
pack: pstack
name: ketchup-video
source_path: skills/ketchup-video/SKILL.md
upstream_commit: b1fbf4b
lines: 29
phase: writing
invocation: user-only
tier: drop
cluster: "[[Cluster - Handoff and Resume]]"
converges_into: ["[[Dropped]]"]
tags: [skill, pack/pstack, phase/writing, tier/drop]
updated: 26/11/2026
---

# ketchup-video

> `/ketchup` delivered as a short silent subtitled slide video, with the waiting calls as text underneath.

## What it does

Follows [[ps-ketchup]] but replaces its summary and visuals with a rendered mp4: at most 10 slides built on one evolving picture, one subtitle line per slide, then the action items as text.

## When it fires

- `disable-model-invocation: true`. `/ketchup-video` only.

## How it works

1. Write the one sentence the user should leave with and one line per slide; drop slides that change nothing.
2. Build ≤10 slides on one picture that evolves; same colour means the same thing on every slide.
3. One subtitle of about ten words per slide, in a fixed strip below the slide.
4. Render a silent landscape video from the slides (never a screen recording), with subtitles burned in.
5. Hold each slide at least one second per three new words.
6. Check the render: one frame per slide at chat size, and measure holds by frame matching.
7. If render fails, say so in one line and give only the calls.

## Notable ideas

- "Writing and rendering the video, outside the repo, is the one exception to its read-only rule." (`skills/ketchup-video/SKILL.md:9`)
- "Measure each hold by matching the file's frames to the slide, not with a still-frame detector" (`skills/ketchup-video/SKILL.md:29`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Self-verifies its own render | No tooling specified |
| Strong slide-design rules (one picture, one point) | Expensive for the value |
| | Novelty for most users; chat surface must play video |

## Convergence

**Decision: DROP** (synthesis §4.2). Listed in [[Dropped]]: cost far above value.

- Nothing grafted. The idea "verify a generated artefact by measuring it, not by trusting the generator" is already covered by [[mstack-principle-prove-it-works]].
- If ever wanted, it would be an optional render mode of [[mstack-handoff]] `--me`, not a skill.

## Related

- pstack: [[ps-ketchup]], [[ps-bro]]
- Cluster: [[Cluster - Handoff and Resume]]
- Matt Pocock: [[mp-handoff]]
- Addy Osmani: no equivalent
- mstack: [[Dropped]], [[mstack-handoff]]
