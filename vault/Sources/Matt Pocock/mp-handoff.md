---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: handoff
source_path: skills/productivity/handoff/SKILL.md
upstream_commit: 6f7f783
lines: 16
phase: shipping-ops
invocation: user-only
tier: nice
cluster: "[[Cluster - Handoff and Resume]]"
converges_into: ["[[mstack-handoff]]"]
tags: [skill, pack/mattpocock, phase/shipping-ops, tier/nice]
updated: 26/11/2026
---

# handoff

> Compress the current conversation into a markdown file in the OS temp dir so a fresh agent can continue the work.

## What it does

Writes a handoff document for the next session or agent. It points at existing artefacts instead of copying them and names the skills the next agent should call.

## When it fires

- User only. `argument-hint: "What will the next session be used for?"`
- `ask-matt` limits it to "a **new harness**, a **new directory**, a **colleague**, or forking a side task **mid-phase**" (`skills/engineering/ask-matt/SKILL.md:75`).

## How it works

1. Summarise the conversation for a fresh agent.
2. Save to `$TMPDIR` (else `/tmp`, `%TEMP%` on Windows), not the workspace.
3. Add a "suggested skills" section.
4. Reference specs, plans, ADRs, issues, commits and diffs by path or URL; do not copy them.
5. Redact secrets and PII.
6. Tailor the document to the argument, if given.

## Notable ideas

- "Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for." (`skills/productivity/handoff/SKILL.md:10`)
- "Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs)." (`:12`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Passes routing (suggested skills), not only state | No template or completion criterion |
| Reference-not-copy keeps it short | Temp-dir file can be lost |
| Keeps the repo clean | No check that a fresh agent can actually resume |

## Convergence

**Decision: NICE. Base of [[mstack-handoff]] (L2, user-only).** Synthesis §5 row 14.

| Part | Goes into |
|---|---|
| Temp-dir save, suggested-skills section, reference-not-copy, redact secrets/PII, argument tailoring | [[mstack-handoff]] body |
| `claude-handoff` background launch | [[mstack-handoff]] `--bg` option (see [[mp-claude-handoff]]) |
| Grafts: AO restartable-boundary 5 items as required sections; PS `wip:` commit from pause-safely; PS session-pickup re-verify rule | [[mstack-handoff]], [[mstack-flow-pause-safely]] |
| Phase-boundary tree (continue → clear → handoff → subagent → compact) | [[mstack-start]] (router role) |
| New for mstack | A **pipeline state** section: the [[mstack-start]] pipeline with ticked/unticked steps and the current step, so the next session resumes the same flow. Org policy: redact customer PII with placeholders ([Customer Name], [NRIC]) |

## Related

- Same pack: [[mp-claude-handoff]], [[mp-ask-matt]], [[mp-chief-of-staff]]
- Cluster: [[Cluster - Handoff and Resume]]
- Other packs: [[ps-playbook-session-pickup]], [[ps-playbook-pause-safely]], [[ao-context-engineering]]
- Pack overview: [[_Matt Pocock]]
