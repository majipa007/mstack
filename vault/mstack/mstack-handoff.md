---
type: mstack-target
name: mstack-handoff
layer: L2
status: built
invocation: user-only
sources: ["[[mp-handoff]]", "[[mp-claude-handoff]]", "[[ao-context-engineering]]", "[[ps-playbook-pause-safely]]", "[[ps-playbook-session-pickup]]"]
cluster: "[[Cluster - Handoff and Resume]]"
tags: [mstack, layer/L2, status/built, phase/learning-retro]
updated: 26/11/2026
---

# mstack-handoff

> [!success] Built 27/11/2026
> A close port of `skills/productivity/handoff/SKILL.md`, in `skills/handoff/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

> Write a handoff a cold-start agent can resume from (scope and decisions, task status, tree state, exact verification commands and results, open questions), and on resume re-verify instead of trusting the summary.

## Purpose

Context moves between sessions with the least loss. Matt's rule: `/compact` is "the **default, not the first reach**" (`MP/skills/engineering/ask-matt/PHASE-BOUNDARIES.md:40`). The phase-boundary tree (continue → `/clear` → handoff → subagent → `/compact`) lives in the [[mstack-start]]; this skill is the write and read halves.

## Typed as / offered when

- Typed: `/mstack:handoff` (write), `/mstack:handoff --bg` (background writer), `/mstack:handoff resume <file>` (read).
- Offered by [[mstack-start]] at phase boundaries, and by [[mstack-flow-pause-safely]].

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-handoff]] | Reference, don't duplicate; "suggested skills" section; redact; OS temp dir |
| Merge | [[mp-claude-handoff]] | Becomes the `--bg` option |
| Graft | [[ao-context-engineering]] | Five required sections of a restartable boundary; "Re-run verification when its recorded baseline is missing, the code has moved, or the next task depends on it" |
| Graft | [[ps-playbook-pause-safely]] | Finish or back out of the atomic step; `wip:` commit |
| Graft | [[ps-playbook-session-pickup]] | Resume side: read the trail, diff done vs pending, verify inherited claims on the real artefact |

## Steps sketch

1. Write: stop at a safe boundary; `wip:` commit if mid-step.
2. Sections: scope and decisions; task status (link the plan file and ticket files); files and tree state; exact verification commands and outcomes; open questions; suggested next skill or pipeline step.
3. Redact secrets and customer PII. Save outside the workspace unless asked.
4. Resume: read the handoff, skip re-investigation, but re-run verification when the baseline is missing or the code moved. Do not infer approval from a previous conversation.

## Open questions

1. Where handoffs live: OS temp (Matt), repo `.scratch/`, or next to the plan file?
2. Separate `resume` command or a mode (lean: mode)?
3. Durable cross-session memory (G3) is still unsolved here.

## Related

[[Cluster - Handoff and Resume]] · [[mstack-flow-pause-safely]] · [[mstack-catch-up]] · [[mstack-start]] · [[mp-ask-matt]] · [[mp-chief-of-staff]]
