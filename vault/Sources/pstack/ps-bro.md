---
type: source-skill
author: Lauren Tan
pack: pstack
name: bro
source_path: skills/bro/SKILL.md
upstream_commit: b1fbf4b
lines: 7
phase: writing
invocation: user-only
tier: drop
cluster: "[[Cluster - Writing]]"
converges_into: ["[[Dropped]]"]
tags: [skill, pack/pstack, phase/writing, tier/drop]
updated: 26/11/2026
---

# bro

> Restate the last reply in plain words, without jargon.

## What it does

A one-line escape hatch for when the agent's reply got too dense.

## When it fires

User-only: `/bro`.

## How it works

1. Restate the last message more simply and concisely, like one human talking to another.

## Notable ideas

- The whole skill: "Stop using jargon and speak coherently. State it more simply and concisely, like one human talking to another." (`skills/bro/SKILL.md:7`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Cheap, memorable name | A macro, not a skill |
| Useful steering handle | A good always-on reply style removes most of the need |

## Convergence

**Decision: DROP as a skill. The need is covered by reply-style rules.**

Why: `00-SYNTHESIS.md` §4.2 drops `bro` ("Cursor-only, vendor churn or trivial"). `analysis/03` notes Matt's `wait-what` covers plain restatement better.

What goes where:

- Skill itself → [[Dropped]].
- Plain, short replies with evidence labels → [[mstack-always-on]] reply line.
- "Say it plainly" as a typed steering handle → listed in the [[mstack-start]] cheat sheet (no skill needed).
- Prose style rules → [[mstack-humanize]].

## Related

- Same pack: [[ps-unslop]] · [[ps-ketchup]] · [[ps-teach]] · [[ps-in-your-own-words]] · [[_pstack]]
- Cluster: [[Cluster - Writing]]
- Same job elsewhere: [[mp-wait-what]] · [[ao-documentation-and-adrs]]
