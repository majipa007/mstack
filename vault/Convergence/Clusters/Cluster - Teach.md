---
type: cluster
name: Teach
cluster_no: 13
members: ["[[mp-teach]]", "[[ps-teach]]", "[[ps-how]]", "[[ps-why]]"]
base: "none (not a real overlap)"
target: ["[[Dropped]]", "[[Gaps]]", "[[mstack-source-check]]"]
tags: [cluster, cluster/teach, phase/learning-retro]
updated: 26/11/2026
---

# Cluster - Teach

> Not a real overlap. Two skills share the name `teach` but do different jobs: Matt's builds a multi-session learning workspace, pstack's explains a change or subsystem now. Osmani has neither. Neither is in the mstack core.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-teach]] | 140 lines. Multi-session course: `MISSION.md`, learning records, HTML lessons, reusable quiz widgets |
| pstack | [[ps-teach]] | 21 lines. Plain explanation of a body of work, built on `how` + `why`; diagrams built up step by step |
| pstack | [[ps-how]] · [[ps-why]] | The two read-only skills that [[ps-teach]] runs underneath (see [[Cluster - Research]]) |

## Side by side

| Element | [[mp-teach]] | [[ps-teach]] |
|---|---|---|
| Goal | Learn a new skill or topic over many sessions | Understand this code or change today |
| Grounding | `MISSION.md`: why the user wants to learn it | The repo's code and its commit history |
| Format | HTML lessons, components in `./assets/`, quizzes | Conversation plus progressive diagrams |
| Quizzes | Yes, with equal-length answers | "No quizzes. No pacing theater." |
| State | Persistent workspace | None |

Quotes:

- "`MISSION.md`: A document capturing the _reason_ the user is interested in the topic." (`skills/productivity/teach/SKILL.md:14`, Matt)
- "No quizzes. No pacing theater." (`skills/teach/SKILL.md:16`, pstack)
- "to teach a flow from A to B to C, draw it three times." (`skills/teach/SKILL.md:17`, pstack)

## Best base

None. They contradict on quizzes only because they serve different goals. If either returns, rename to avoid the clash: `learn` (Matt's) and `explain` (pstack's).

## Grafts

| Element | Source | Lands in |
|---|---|---|
| Progressive diagrams ("draw it three times", one new part per redraw) | [[ps-teach]] | [[mstack-source-check]] `how` mode output; also useful in [[mstack-commit-and-pr]] visual summaries |
| Explanation = `how` (structure) + `why` (history) | [[ps-teach]] | [[mstack-source-check]] modes |

## Rejected

- [[mp-teach]]: a personal learning tool, not engineering workflow. [[Dropped]] from core per the synthesis (MP DROP list).
- [[ps-teach]] as a standalone command: NICE tier, but no mstack target yet. Parked in [[Gaps]] under G8 (understand before you change) as a candidate `/explain`.

## Converges into

- [[mp-teach]] → [[Dropped]].
- [[ps-teach]] → [[Gaps]] (candidate `/explain`); its diagram rule grafts into [[mstack-source-check]].

Initiator role ([[mstack-start]]): none by default. If `/explain` is built, the initiator could offer `- [ ] Explain the subsystem before changing it` for brownfield work in an unfamiliar area.

## Open questions

1. Is a brownfield "explain before change" step worth a command, or is the `how` mode of `source-check` enough?
2. Should the explain step be model-invoked (G8 asks for that) given its always-loaded cost?

## Related

[[Cluster - Research]] · [[Cluster - Handoff and Resume]] · [[_Matt Pocock]] · [[_pstack]] · [[_Addy Osmani]]
