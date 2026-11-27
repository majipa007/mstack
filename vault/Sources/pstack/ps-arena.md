---
type: source-skill
author: Lauren Tan
pack: pstack
name: arena
source_path: skills/arena/SKILL.md
upstream_commit: b1fbf4b
lines: 48
phase: design
invocation: user-only
tier: must
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[mstack-compare-options]]", "[[mstack-glossary]]"]
tags: [skill, pack/pstack, phase/design, tier/must]
updated: 26/11/2026
---

# arena

> N candidates attempt the same brief, a judge from another vendor scores them, you pick a base and graft the best parts of the losers into it by hand.

## What it does

Settles a design fork by building it several times instead of arguing about it. Produces one synthesized artifact plus a note on the base, each graft and what was rejected.

## When it fires

User-only: `/arena`, "arena this", "throw it in the arena". Routed by [[ps-poteto-mode]] for bakeoffs, by the Feature playbook when several shapes are valid, and by [[ps-architect]] for large or contested designs.

## How it works

1. Frame: state the artifact; derive a 3-6 point rubric hidden from candidates; pick runners; give each its own worktree.
2. Fan out: spawn all candidates in one message with the same task, shared grounding and a request for a rationale naming rejected alternatives.
3. Cross-judge: one read-only judge from a different vendor scores each candidate per rubric criterion and recommends a base.
4. Pick: read every candidate end to end, score per criterion, compare with the judge.
5. Graft: port one or two things per loser into the base, by hand.
6. Verify the result like any other output; if it fails, re-frame or re-graft.

## Notable ideas

- "Every candidate gets the same prompt, so the prompt is the contract." (`skills/arena/SKILL.md:13`)
- Maintainability as the base rule: "Pick the base a future maintainer can extend most easily without breaking invariants." (`skills/arena/SKILL.md:34`)
- "Fold each graft in by hand ... so the result stays coherent under one mental model. Don't paste mechanically." (`skills/arena/SKILL.md:38`)
- Divergence is a framing bug: "If they wildly diverge, Phase A was under-specified. Reframe and re-run rather than averaging the divergence." (`skills/arena/SKILL.md:40`)
- Self-preference control: "The judge is never from the parent's vendor" (`skills/arena/SKILL.md:28`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Base plus graft instead of majority vote or "propose a hybrid" | Three or more full attempts: expensive |
| Rubric scored per criterion, not on feel | Cross-vendor judge collapses to Claude-only in Claude Code |
| Convergence across candidates treated as signal | Model slug lookup is Cursor-specific |
| Verification failure loops back to frame or graft | Sending code to a non-Claude judge is third-party sharing (PDPA) |

## Convergence

**Decision: MUST, as user-only [[mstack-compare-options]]. Its base-plus-graft rule also grafts into the architecture reference of [[mstack-glossary]].**

Why: `00-SYNTHESIS.md` §4.2 calls it the best "settle a design fork by building" mechanism. §5 row 4: Architecture base is MP `codebase-design`, with PS arena base+graft replacing Matt's "propose a hybrid". `analysis/03`: design-it-twice is the cheap default, arena is for high-stakes forks.

What goes where:

- Whole phase structure, hidden rubric, base-pick rule, hand grafting, divergence → re-frame → [[mstack-compare-options]].
- "Base + graft, never average; divergence means the frame was wrong" → [[mstack-glossary]] design reference (replaces "propose a hybrid").
- Cross-vendor judge → "different model or fresh context" judge in Claude Code. Any non-Claude judge is **third-party sharing: PDPA / compliance review** (`00-SYNTHESIS.md` Q9).
- [[mstack-flow-feature]] offers an arena step when several shapes are valid; the initiator shows it as an optional checkbox with a cost note.

## Related

- Same pack: [[ps-architect]] · [[ps-swarm]] · [[ps-interrogate]] · [[ps-principle-exhaust-the-design-space]] · [[ps-principle-redesign-from-first-principles]] · [[ps-playbook-feature]] · [[_pstack]]
- Cluster: [[Cluster - Architecture]]
- Same job elsewhere: [[mp-codebase-design]] (design it twice) · [[mp-improve-codebase-architecture]] · [[ao-api-and-interface-design]]
