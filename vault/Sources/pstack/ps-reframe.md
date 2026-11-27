---
type: source-skill
author: Lauren Tan
pack: pstack
name: reframe
source_path: skills/reframe/SKILL.md
upstream_commit: b1fbf4b
lines: 16
phase: ideation
invocation: user-only
tier: nice
cluster: "[[Cluster - Grilling and Intent]]"
converges_into: ["[[mstack-improve-prompt]]", "[[mstack-glossary]]"]
tags: [skill, pack/pstack, phase/ideation, tier/nice]
updated: 26/11/2026
---

# reframe

> Teach the expert vocabulary for what the user is building, borrow terms from neighbouring fields, then rewrite their description with the new words.

## What it does

Turns a vague description into one written in the field's own terms, so the user can ask an agent for the right thing. Every cited source must be opened and confirmed.

## When it fires

User-only: `/reframe`.

## How it works

1. Start from the user's own files, code and description, not a summary.
2. If the description could name several problems, list two or three, each with its naming term and the sign that tells it apart. Pick the most likely and say why.
3. Give 8-12 terms ranked by how much each would change what gets built: plain meaning, the part of the description it names, one real project or paper with a link, what it lets them ask an agent for.
4. Pick 2-3 neighbouring fields: what carries over, where the analogy breaks, which terms come back.
5. Name what they did not mention but should care about.
6. Rewrite the description with the new words.

## Notable ideas

- Ranking by impact: terms "ranked by how much each would change what gets built" (`skills/reframe/SKILL.md:11`)
- Analogies with explicit break points: "say what carries over, where the analogy breaks" (`skills/reframe/SKILL.md:12`)
- Citation check: "Open every link and confirm it uses the term that way. Cut any citation you can't confirm." (`skills/reframe/SKILL.md:16`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Vocabulary as leverage for prompting agents | Needs web access |
| Cross-field analogies with stated limits | Output can be long |
| Verified citations, "No padding" | Vocabulary is per session; nothing persists (no glossary) |
| Disambiguates the problem before teaching | Overlaps glossary work in Matt's domain-modeling |

## Convergence

**Decision: NICE. No dedicated mstack target; closest home is a "reframe" mode of [[mstack-improve-prompt]], with terms persisted through [[mstack-glossary]].**

Why: the synthesis does not tier reframe directly. `analysis/03` notes reframe "teaches vocabulary per session but does not persist it", while Matt's glossary is the shared vocabulary other skills read. Both sharpen and reframe are user-only "improve the ask before work" tools, so one command with two modes keeps the slash menu small.

What goes where:

- Problem disambiguation, ranked terms, neighbouring fields with break points, citation check → [[mstack-improve-prompt]] `reframe` mode (user-only, optional).
- Terms the user adopts → written to `GLOSSARY.md` via [[mstack-glossary]] so later skills reuse them.
- Initiator: offered as an optional first step in ideation-heavy flows (for example a new feature in an unfamiliar domain), unchecked by default.

## Related

- Same pack: [[ps-sharpen]] · [[ps-in-your-own-words]] · [[ps-teach]] · [[_pstack]]
- Cluster: [[Cluster - Grilling and Intent]]
- Same job elsewhere: [[mp-domain-modeling]] · [[mp-grilling]] · [[ao-idea-refine]] · [[ao-interview-me]]
