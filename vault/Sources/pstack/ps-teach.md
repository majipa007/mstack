---
type: source-skill
author: Lauren Tan
pack: pstack
name: teach
source_path: skills/teach/SKILL.md
upstream_commit: b1fbf4b
lines: 21
phase: learning-retro
invocation: user-only
tier: nice
cluster: "[[Cluster - Teach]]"
converges_into: ["[[mstack-source-check]]", "[[mstack-unslop]]"]
tags: [skill, pack/pstack, phase/learning-retro, tier/nice]
updated: 26/11/2026
---

# teach

> Make a person actually understand a change or subsystem by running `how` and `why` in parallel and weaving the results into one plain account.

## What it does

Explains what a thing is, how it works and why it is built that way, at the person's pace. It changes nothing in the code.

## When it fires

User-only: "teach me this", "help me really understand X", "explain this change or subsystem to me".

## How it works

1. Decide the few takeaways from why the person is asking and what they already know.
2. Read the code to get oriented, then run [[ps-how]] and [[ps-why]] in parallel; keep `why`'s hedges.
3. Start with a plain definition and its common name, then tie it to the case at hand.
4. Give the smallest complete answer first, then stop; add layers when asked.
5. Keep it a conversation: no quizzes, no pacing theatre, no "this is the tricky part".
6. Build diagrams incrementally: each redraws the last and adds one part.
7. Write through `unslop`.

## Notable ideas

- Hedges are data: "its hedges are findings, not style" (`skills/teach/SKILL.md:11`)
- Progressive diagrams: "to teach a flow from A to B to C, draw it three times." (`skills/teach/SKILL.md:17`)
- Anti-theatre: "No quizzes. No pacing theater." (`skills/teach/SKILL.md:16`)
- "Listing functions and constants is reference, not teaching." (`skills/teach/SKILL.md:15`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Incremental diagram build-up is a rare, concrete technique | Part of the method depends on an image-generation tool |
| Anti-slop style guide specific to explanations | Long style section overlaps `unslop` |
| Composes `how` and `why` instead of redoing them | User-only, so it depends on two other user-only skills |

## Convergence

**Decision: NICE. No dedicated mstack target; closest is a "teach" mode of [[mstack-source-check]], with its style rules in [[mstack-unslop]].**

Why: `00-SYNTHESIS.md` §5 row 13: Teach is "not a real overlap". Matt's `teach` is multi-session learning (dropped from core); pstack's `teach` explains code (NICE). Since how and why converge into [[mstack-source-check]] modes, teach becomes the mode that runs both and explains. Note Matt's invariant: a user-only skill cannot call another user-only one, so these must be modes of one skill, not three commands.

What goes where:

- Run mechanics + history in parallel, plain definition first, smallest complete answer, incremental diagrams → [[mstack-source-check]] `teach` mode.
- Explanation style bans (framing labels, pacing theatre, mirror sentences) → [[mstack-unslop]].
- Image-generation step → [[Dropped]] (not available by default; mermaid diagrams only).

## Related

- Same pack: [[ps-how]] · [[ps-why]] · [[ps-unslop]] · [[ps-bro]] · [[_pstack]]
- Cluster: [[Cluster - Teach]]
- Same job elsewhere: [[mp-teach]] (different job: multi-session learning) · [[mp-wait-what]] · [[ao-documentation-and-adrs]]
