---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: teach
source_path: skills/productivity/teach/SKILL.md
upstream_commit: 6f7f783
lines: 140
phase: learning-retro
invocation: user-only
tier: drop
cluster: "[[Cluster - Teach]]"
converges_into: ["[[Dropped]]", "[[mstack-domain-model]]"]
tags: [skill, pack/mattpocock, phase/learning-retro, tier/drop]
updated: 26/11/2026
---

# teach

> Teach the user a topic over several sessions, using the current directory as a stateful teaching workspace of HTML lessons and records.

## What it does

Runs a multi-session course. State lives on disk: `MISSION.md`, `RESOURCES.md`, `learning-records/`, `lessons/*.html`, `reference/*.html`, `assets/`, `NOTES.md`. Four format files (`MISSION-FORMAT.md`, `RESOURCES-FORMAT.md`, `LEARNING-RECORD-FORMAT.md`, `GLOSSARY-FORMAT.md`, 144 lines total) define each artefact.

## When it fires

- User only. `argument-hint: "What would you like to learn about?"`

## How it works

1. Ground everything in `MISSION.md`; if missing, interview the user about why they want to learn.
2. Fill `RESOURCES.md` with high-trust sources before teaching.
3. Find the zone of proximal development from `learning-records/` (numbered, ADR-style).
4. Write one short, self-contained HTML lesson tied to the mission, with citations, a primary source and a feedback loop (quiz or real-world steps).
5. Build reusable components in `assets/` (shared stylesheet first) and compressed reference sheets.
6. Record preferences in `NOTES.md`; send questions that need wisdom to communities.

## Notable ideas

- "Never trust your parametric knowledge." (`skills/productivity/teach/SKILL.md:30`)
- "For skill acquisition, difficulty is the tool." (`:103`)
- "Coverage is not learning. Wait for evidence." (`skills/productivity/teach/LEARNING-RECORD-FORMAT.md:40`)
- "Add a term only when the user understands it." (`skills/productivity/teach/GLOSSARY-FORMAT.md:29`)
- Quiz hygiene: equal-length answers, vary the correct position (`SKILL.md:110`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Full pedagogy (knowledge / skills / wisdom), named learning science | Not a coding skill; off-mission for mstack |
| On-disk state with a format file per artefact | HTML lessons are slow to produce |
| Supersession history for learning records | `GLOSSARY.md` has a format file but is missing from the workspace list |
| | Spacing is named but not scheduled |

## Convergence

**Decision: DROP from core** (synthesis §4.1, §5 row 13: "MP `teach` = multi-session learning (drop from core)"). Listed in [[Dropped]].

| Part | Goes into |
|---|---|
| Glossary format with `_Avoid_:` aliases and "add a term only when understood" | [[mstack-domain-model]] glossary rules (MP `domain-modeling` already uses the same pattern) |
| Learning records as numbered, superseding records | Idea only; informs ADR supersession in [[mstack-domain-model]] |
| Everything else (lessons, assets, communities) | [[Dropped]] |

Note: PS `teach` (explain this code) is a different job and is tracked separately in [[ps-teach]].

## Related

- Same pack: [[mp-domain-modeling]], [[mp-research]], [[mp-loop-me]]
- Cluster: [[Cluster - Teach]]
- Other packs: [[ps-teach]], [[ps-how]], [[ps-why]]
- Pack overview: [[_Matt Pocock]]
