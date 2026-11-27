---
type: mstack-target
layer: L3
kind: flow
status: retired
name: flow-pause-safely
planned_path: flows/pause-safely.md
instantiated_by: "[[mstack-start]]"
built_from: ["[[ps-playbook-pause-safely]]", "[[ps-playbook-session-pickup]]", "[[mp-handoff]]", "[[mp-claude-handoff]]", "[[ao-context-engineering]]"]
cluster: "[[Cluster - Handoff and Resume]]"
tags: [mstack, layer/L3, kind/flow, status/retired]
updated: 26/11/2026
---

# flow: pause-safely

> [!warning] Retired 27/11/2026
> Preset flows were replaced by dynamic pipelines: [[mstack-start]] builds each task's steps from its step menu. Kept as reference for the disciplines those steps carry.

> **You own a clean stop.** Leave a checkpoint a cold-start agent can resume from, without taking any irreversible action to get there.

Legend: `- [x]` default-on · `- [ ]` optional · **(locked)** cannot be unticked. Each step: what → skill · **gate:** exit condition.

## When the initiator picks it

**Explicit only:** "pause", "stop here", "I need to go", "wrap up for today", or the context window is near its limit. On "keep going", "going to bed, keep going" or "don't stop", do **not** pause. This flow can interrupt any other flow; the interrupted flow's checklist state goes into the resume note.

## Steps

- [x] 1. Stop at a safe boundary: finish the current atomic step or back out of it; start nothing new; cancel nested subagents → (this flow) · **gate:** no step half-applied
- [x] 2. **(locked)** Take no irreversible action to pause: no new PR, no push unless one is already out, no deploy → [[mstack-always-on]] · **gate:** nothing left the machine
- [x] 3. Make the work durable: one `wip:` commit on the current branch; if the tree is broken, say so in the commit body → [[mstack-commit]] · **gate:** `git status` clean
- [ ] 3b. Alternative when the repo workflow forbids agent commits: leave the tree intact and record "uncommitted" in the note (Osmani's rule) · **gate:** state recorded
- [x] 4. Write the resume note off-context with Osmani's five restartable-boundary items: accepted scope and decisions; task status and next task; files changed and tree state; exact verification commands and outcomes; open questions, risks, approvals still needed → [[mstack-handoff]] · **gate:** all five present; points at existing trails instead of copying them
- [x] 5. **(locked)** Redact secrets and customer PII in the note ([Customer Name], [NRIC]) → [[mstack-always-on]] · **gate:** note scanned
- [x] 6. Plan file: tick finished steps and add a one-line status, marked `blocked` if waiting on a human → [[mstack-start]] · **gate:** plan file reflects reality
- [ ] 7. Continue in the background in a new named session → [[mstack-handoff]] (`--bg` option) · **gate:** session name reported

**Resume side** (next session, run by [[mstack-handoff]]): read the note, `git status` and `git log`; diff done vs pending; route the rest to the matching flow; re-verify inherited claims on the real artefact ([[mstack-principle-prove-it-works]]). Do not redo completed work, and do not infer approval the durable artefact does not record.

## Reply contract

Where you are in the flow; what is on disk vs only in context (paths, no diff dumps); commits made and whether the tree is clean; the first action on resume. A pause, not a final report.

## Built from

- [[ps-playbook-pause-safely]] (base): "Take no irreversible action to pause." (`skills/poteto-mode/playbooks/pause-safely.md:6`); `wip:` commit; resume note.
- [[ao-context-engineering]]: five restartable-boundary items (`skills/context-engineering/SKILL.md:123-131`) and "commit only when authorized" (step 3b).
- [[ps-playbook-session-pickup]]: resume side, re-verify rule. [[mp-handoff]], [[mp-claude-handoff]] (`--bg`).

## Open

Tension: pstack commits `wip:` by default; Osmani commits only when the user or repo workflow authorizes it. Draft default is pstack's (a local commit is reversible), with 3b as the switch.

## Related

[[mstack-flow-autonomous-run]] · [[mstack-ref-idempotency]] · [[Cluster - Handoff and Resume]]
