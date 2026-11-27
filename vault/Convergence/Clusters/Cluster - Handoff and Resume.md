---
type: cluster
name: Handoff and Resume
cluster_no: 14
members: ["[[mp-handoff]]", "[[mp-claude-handoff]]", "[[mp-ask-matt]]", "[[ao-context-engineering]]", "[[ps-playbook-pause-safely]]", "[[ps-playbook-session-pickup]]", "[[ps-recall]]", "[[ps-principle-guard-the-context-window]]"]
base: "[[mp-handoff]]"
target: ["[[mstack-handoff]]", "[[mstack-flow-pause-safely]]", "[[mstack-catch-up]]", "[[mstack-start]]"]
tags: [cluster, cluster/handoff-and-resume, phase/learning-retro]
updated: 26/11/2026
---

# Cluster - Handoff and Resume

> Leave work so a cold agent can pick it up, and pick it up without redoing or blindly trusting it. Matt's `handoff` is the base for writing; Osmani's five restart items become required sections; pstack supplies the `wip:` commit and the pickup procedure. Matt's phase-boundary tree moves into the initiator.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-handoff]] | 16 lines. Portable Markdown in the OS temp dir; "suggested skills" section; reference artefacts, don't copy; redact |
| Matt Pocock | [[mp-claude-handoff]] | 18 lines, in-progress. Same, then launch `claude --bg --name ...` |
| Matt Pocock | [[mp-ask-matt]] | Its `PHASE-BOUNDARIES.md`: five ordered options at a boundary (continue, clear, handoff, subagent, compact) |
| Addy Osmani | [[ao-context-engineering]] | 353 lines. Restartable session boundary: persist five items, re-verify on resume |
| pstack | [[ps-playbook-pause-safely]] | 10 lines. Stop at a safe boundary, `wip:` commit, resume note off-context |
| pstack | [[ps-playbook-session-pickup]] | 11 lines. Read the prior trail, find the resume point, re-check the outcome on the real artefact |
| pstack | [[ps-recall]] | 35 lines. Mine recent transcripts plus shared record into a status capsule with thread tags |
| pstack | [[ps-principle-guard-the-context-window]] | Route bulk to subagents, keep summaries in the main thread |

## Side by side

| Element | [[mp-handoff]] | [[ao-context-engineering]] | [[ps-playbook-pause-safely]] | [[ps-playbook-session-pickup]] / [[ps-recall]] |
|---|---|---|---|---|
| When | Only new harness, new directory, colleague, mid-phase fork; `/compact` is the default | "at a completed task boundary, not at an arbitrary token count" | Explicit only; never on "keep going" | Resume |
| Contents | Suggested skills; pointers not copies; redaction | Scope/decisions, task status, files + tree state, exact verification commands and outcomes, open questions | Intent, progress, verified state, next steps, key files, gotchas | Capsule, status-tagged threads, problems, next move |
| Durability | File in temp dir | Spec/plan files | `wip:` commit + `/tmp/<slug>-resume.md` | Reads git log, diff, todos |
| Resume trust | n/a | Re-run verification when baseline missing, code moved, or next task depends on it | n/a | Don't redo the repro (step 3) but re-check the outcome (step 5) |

Quotes:

- "Do not duplicate content already captured in other artifacts ... Reference them by path or URL instead." (`skills/productivity/handoff/SKILL.md:12`, Matt)
- "Re-run verification when its recorded baseline is missing, the code has moved, or the next task depends on it." (`skills/context-engineering/SKILL.md:135`, Osmani)
- "Commit uncommitted edits as one clear `wip:` commit on the current branch so nothing is lost." (`skills/poteto-mode/playbooks/pause-safely.md:7`, pstack)
- "A passing prior self-report is not the proof." (`skills/poteto-mode/playbooks/session-pickup.md:9`, pstack)

## Best base

[[mp-handoff]]: shortest, portable, already redacts, already points at artefacts instead of copying them. Resume is the same command's read side, built from [[ps-playbook-session-pickup]] with Osmani's re-verify rule.

## Grafts

| Element | Source | Lands in |
|---|---|---|
| Five required sections: scope/decisions, task status, files + tree state, exact verification commands and outcomes, open questions | [[ao-context-engineering]] | [[mstack-handoff]] template |
| `wip:` commit before writing the note; "take no irreversible action to pause" | [[ps-playbook-pause-safely]] | [[mstack-handoff]] + [[mstack-flow-pause-safely]] |
| `--bg` option: write, then launch a named background session | [[mp-claude-handoff]] | [[mstack-handoff]] |
| Resume: reconstruct state from git, name the resume point, re-check outcome on the real artefact | [[ps-playbook-session-pickup]] | [[mstack-handoff]] resume mode |
| Conditional re-verify (replaces pstack's flat "do not re-run") and "do not infer approval from a previous conversation" | [[ao-context-engineering]] | [[mstack-handoff]] resume mode |
| Status tags (`[merged #N]`, `[in flight <branch>]`, `[planned, not started]`) and "Null results are findings" | [[ps-recall]] | [[mstack-catch-up]] |
| Phase-boundary tree (continue → clear → handoff → subagent → compact) | [[mp-ask-matt]] | [[mstack-start]] (asked at each flow checkpoint) |
| Bulk to subagents, summaries in main thread | [[ps-principle-guard-the-context-window]] | [[mstack-ref-orchestration]] |

## Rejected

- pstack's flat "do not re-run the prior repro" on resume: Osmani's conditional rule states the line more clearly.
- Cursor transcript paths in [[ps-recall]] and [[ps-playbook-session-pickup]]: Claude Code stores sessions differently. Keep the output contract and the privacy rule, rewrite the locator.
- A separate `/resume` command: one more command to remember. Folded into `/handoff` as its read side (open question below).

## Converges into

- [[mstack-handoff]] (L2): write side + resume side + `--bg`.
- [[mstack-flow-pause-safely]] (L3 flow): the explicit-pause recipe the initiator can append to any flow.
- [[mstack-catch-up]] (L2): **PDPA flag.** It reads chat history that may hold customer personal data. Keep it workspace-scoped, redact PII with placeholders ([Customer Name], [NRIC]), and get compliance review before any transcript content leaves the machine.
- [[mstack-start]]: owns the phase-boundary decision.

Initiator role ([[mstack-start]]): every confirmed pipeline gets checkpoint rows such as `- [ ] Boundary: continue / clear / handoff / subagent / compact`, and the plan itself (the ticked checklist, stored in the markdown plan file, draft `.mstack/plan.md`) is what a resumed session reads first. That makes the checklist the durable resume artefact G7 asks for.

## Open questions

1. One `/handoff` with a resume mode, or a separate `/resume`? 02 proposes two; the synthesis lists only `/handoff`. Lean: one command.
2. Should handoff files live in the OS temp dir (Matt) or in the repo, next to the plan file or under `.scratch/` (durable, survives reboot)?
3. Keep `/recall` at all (synthesis Q16)? It needs PDPA review either way.

## Related

[[Cluster - Routing]] · [[Cluster - Retro]] · [[Cluster - Implementation]] · [[_Matt Pocock]] · [[_pstack]] · [[_Addy Osmani]]
