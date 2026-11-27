---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Session pickup
source_path: skills/poteto-mode/playbooks/session-pickup.md
upstream_commit: b1fbf4b
lines: 11
phase: learning-retro
invocation: by-reference
tier: nice
cluster: "[[Cluster - Handoff and Resume]]"
converges_into: ["[[mstack-catch-up]]"]
tags: [skill, playbook, pack/pstack, phase/learning-retro, tier/nice]
updated: 26/11/2026
---

# Session pickup

> Read the prior agent's trail, reconstruct state, diff done vs pending, route the rest to the right playbook, then verify inherited claims on the real artefact.

## What it does

Resumes another session's work without redoing it. Ends once the remaining work is routed; the routed playbook owns the rest.

## When it fires

Read by path when `/poteto-mode` matches the task to "Session pickup" in its playbook list (`skills/poteto-mode/SKILL.md:110`): resuming a prior agent's work from a local transcript, a cloud-agent URL, or a pushed branch (`session-pickup.md:5`).

## How it works

1. Locate the trail (workspace transcript, cloud-agent URL, pushed branch). Read metadata and last messages, then scan back for decisions. Parse long transcripts in a subagent. Never glob across other workspaces.
2. Reconstruct state: branch, worktree, what landed (`git log`, `git diff`), todos, decisions. The trail is authoritative.
3. Diff done vs pending; name the resume point; do not redo completed work.
4. Route the remainder to a playbook and choose: continue, ship, ratify or override, or postmortem.
5. Verify inherited claims against the goal on the real artefact; a passing self-report is not proof.

## Notable ideas

- "Read the prior trail, don't redo it." (`skills/poteto-mode/playbooks/session-pickup.md:3`)
- "Resist the bias to re-derive it." (`session-pickup.md:6`)
- "A passing prior self-report is not the proof." (`session-pickup.md:9`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Re-routes into a playbook rather than ad-hoc continuation | Steps 3 and 5 pull in different directions (don't re-run vs re-verify); analysis/02 calls it tension, not contradiction |
| Workspace boundary guard on transcripts | Cursor transcript paths |
| Explicit verdict choices (continue, ship, ratify, postmortem) | Reads chat transcripts that may hold customer personal data |

## Convergence

**Decision: NICE. The "resume (read)" half of synthesis cluster 14. Closest draft target is [[mstack-catch-up]]** (no separate `resume` target in the draft list).

- Steps 1-3 and 5 → [[mstack-catch-up]] in a "single session" mode; Osmani's re-verify-when-baseline-missing rule replaces "do not re-run".
- Step 4 (route the remainder) → [[mstack-start]], which re-plans the remaining steps as a checkbox flow.
- Write side lives in [[mstack-handoff]] / [[mstack-flow-pause-safely]].
- **PDPA flag:** transcript reading is scoped to the current workspace, PII redacted with placeholders (synthesis Q16). Needs compliance review if transcripts hold customer data.

## As an mstack flow

Initiator route: **resume prior work**. Cues: "pick up", "continue from yesterday", a handoff note path, a branch name. After step 4 the initiator proposes the matching flow for what is left.

- [x] Locate the trail (handoff note, plan file, branch, current-workspace transcript) → [[mstack-catch-up]]
- [x] Reconstruct state: branch, landed commits, unticked plan steps, decisions → [[mstack-catch-up]]
- [x] Diff done vs pending; name the resume point → [[mstack-catch-up]]
- [x] Re-verify inherited claims on the real artefact → [[mstack-principle-prove-it-works]]
- [x] Propose the remaining steps as a new checkbox flow → [[mstack-start]]
- [ ] Cross-session sweep (git, tracker) for wider context → [[mstack-catch-up]]
- [ ] Postmortem a failed run instead of continuing → [[mstack-lessons]]

## Related

- Siblings: [[ps-playbook-pause-safely]] · [[ps-playbook-autonomous-run]] · [[ps-playbook-investigation]] · [[_pstack]]
- pstack skills: [[ps-recall]] · [[ps-show-me-your-work]] · [[ps-ketchup]] · [[ps-principle-guard-the-context-window]]
- Cluster: [[Cluster - Handoff and Resume]]
- Other packs: [[mp-handoff]] · [[mp-claude-handoff]] · [[ao-context-engineering]]
