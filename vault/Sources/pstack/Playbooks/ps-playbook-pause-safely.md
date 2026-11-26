---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Pause safely
source_path: skills/poteto-mode/playbooks/pause-safely.md
upstream_commit: b1fbf4b
lines: 10
phase: meta-routing
invocation: by-reference
tier: nice
cluster: "[[Cluster - Handoff and Resume]]"
converges_into: ["[[mstack-flow-pause-safely]]", "[[mstack-handoff]]"]
tags: [skill, playbook, pack/pstack, phase/meta-routing, tier/nice]
updated: 26/11/2026
---

# Pause safely

> Stop at a safe boundary, take no irreversible action, commit a `wip:` checkpoint, and write a resume note a cold-start agent can pick up.

## What it does

A clean stop mid-task. Explicit only: "keep going" or "don't stop" means do not pause.

## When it fires

Read by path from `/poteto-mode` when the user asks to stop, or for a compaction trigger.

## How it works

1. Stop at a safe boundary: finish or back out of the current atomic step, start nothing new, cancel nested subagents.
2. No irreversible action to pause: no new PR or push.
3. Make work durable: one clear `wip:` commit on the current branch; note a broken tree in one line.
4. Write the resume note off-context (intent, progress, what is verified, state, next steps, key files, gotchas), or point at an existing decision trail.

Reply: loop position, disk vs head, commits and tree state, first action on resume. "This is a pause, not a final report."

## Notable ideas

- "Leave a checkpoint a cold-start agent can resume from." (`skills/poteto-mode/playbooks/pause-safely.md:3`)
- "Take no irreversible action to pause." (`pause-safely.md:6`)
- Reply names "what's on disk versus still in your head" (`pause-safely.md:10`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| `wip:` commit makes the pause lossless | Resume note path (`/tmp/<slug>-resume.md`) is not durable across reboots |
| Disk vs head distinction is a sharp reply rule | Overlaps Matt `handoff` almost entirely on the note contents |
| Explicit-only guard stops accidental pauses | |

## Convergence

**Decision: NICE, L3 flow [[mstack-flow-pause-safely]]; `wip:` step grafted into [[mstack-handoff]].**

- Matt `handoff` is the base for the note; Osmani's five restartable-boundary items become required sections (cluster 14 in the synthesis).
- pstack adds: safe-boundary stop, no-irreversible-action rule, `wip:` commit, disk-vs-head reply.
- Resume note goes in the repo (`.scratch/` or next to the plan file), not `/tmp`. Notes must not contain customer PII; use placeholders ([Customer Name], [NRIC]).

## As an mstack flow

Initiator route: **pause / hand off**. Cues: "stop here", "pause", "I need to go", context near compaction. Never proposed on "keep going".

- [x] Finish or back out of the current atomic step; cancel subagents → [[mstack-flow-pause-safely]]
- [x] No push, PR or other irreversible action → [[mstack-always-on]]
- [x] One `wip:` commit on the current branch (note if tree is broken) → [[mstack-commit-and-pr]]
- [x] Write the resume note (intent, progress, verified, state, next, files, gotchas) → [[mstack-handoff]]
- [ ] Update the plan file: mark the paused step and point to the resume note → [[mstack-handoff]]
- [ ] Background handoff to a fresh agent → [[mstack-handoff]]
- [x] Reply: loop position, disk vs head, first action on resume → [[mstack-flow-pause-safely]]

## Related

- Siblings: [[ps-playbook-session-pickup]] · [[ps-playbook-autonomous-run]] · [[_pstack]]
- pstack skills: [[ps-show-me-your-work]] · [[ps-recall]] · [[ps-principle-guard-the-context-window]]
- Cluster: [[Cluster - Handoff and Resume]]
- Other packs: [[mp-handoff]] · [[mp-claude-handoff]] · [[ao-context-engineering]]
