---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: wait-what
source_path: skills/productivity/wait-what/SKILL.md
upstream_commit: 6f7f783
lines: 7
phase: writing
invocation: user-only
tier: nice
cluster: "[[Cluster - Writing]]"
converges_into: ["[[mstack-always-on]]"]
tags: [skill, pack/mattpocock, phase/writing, tier/nice]
updated: 26/11/2026
---

# wait-what

> The user's emergency brake: re-pitch the last confusing message with context, in Simplified Technical English and the repo glossary.

## What it does

One prompt that asks the agent to restate its last message so it lands: a little context, ASD-STE100 Simplified Technical English, and the ubiquitous language from `GLOSSARY.md`.

## When it fires

- User only. Fired the moment a message does not land.

## How it works

1. User types `/wait-what`.
2. Agent re-pitches with context, in ASD-STE100 style, using `GLOSSARY.md` (via `GLOSSARY-MAP.md` if the repo has several).

## Notable ideas

- "Re-pitch that: give me a little bit of context, talk in ASD-STE100 Simplified Technical English" (`skills/productivity/wait-what/SKILL.md:7`)
- Uses a real controlled-language standard as a **leading word**: one token recruits a whole style.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Tiny; zero context load | No fallback when `GLOSSARY.md` does not exist |
| Ties re-pitching to the shared domain vocabulary | Reactive only; does not prevent the confusing message |

## Convergence

**Decision: NICE. Becomes a steering handle in [[mstack-always-on]]**, not a separate skill. Synthesis §4.1 (NICE) and the 03 shard doc ("a tiny user command with a fallback").

| Part | Goes into |
|---|---|
| Handle "wait what" → re-pitch with context, plain technical English, glossary terms; fallback when no glossary: define each term on first use | [[mstack-always-on]] handle list |
| Glossary source | [[mstack-domain-model]] (`GLOSSARY.md` with `_Avoid_` lists) |
| Reader-load idea | [[mstack-principle-minimize-reader-load]] |

If the user prefers a literal slash command, it is a one-line L2 alias; lean is the handle only (no extra name to remember).

## Related

- Same pack: [[mp-domain-modeling]], [[mp-writing-for-agents]]
- Cluster: [[Cluster - Writing]]
- Other packs: [[ps-principle-minimize-reader-load]], [[ps-unslop]], [[ps-technical-writing]], [[ps-in-your-own-words]]
- Pack overview: [[_Matt Pocock]]
