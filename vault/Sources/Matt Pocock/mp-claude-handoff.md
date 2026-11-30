---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: claude-handoff
source_path: skills/in-progress/claude-handoff/SKILL.md
upstream_commit: 6f7f783
lines: 18
phase: shipping-ops
invocation: user-only
tier: drop
cluster: "[[Cluster - Handoff and Resume]]"
converges_into: ["[[mstack-handoff]]"]
tags: [skill, pack/mattpocock, phase/shipping-ops, tier/drop]
updated: 26/11/2026
---

# claude-handoff

> Like `handoff`, but immediately launches a background Claude Code agent seeded with the summary.

## What it does

Writes the handoff summary to the OS temp dir, then forks the work into a named background agent with `claude --bg`. Beta (`in-progress/`).

## When it fires

- User only. `argument-hint: "What will the next session be used for?"`

## How it works

1. Write a handoff summary to the temp dir (suggested skills, reference-not-copy, redact secrets).
2. Run `claude --bg --name "<descriptive name>" -- "$(cat <summary file>)"`.
3. Always pass `--name`; the user manages the job with `claude agents`.

## Notable ideas

- "Passing the file keeps the shell from running backticks or expanding `$` in the summary." (`skills/in-progress/claude-handoff/SKILL.md:8`)
- Redact "since the summary becomes the agent's prompt" (`:16`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Turns a handoff into a real parallel fork | Tied to one harness CLI flag |
| Shell-safety note | About 80% duplicate of `handoff` (confirmed in analysis/06) |

## Convergence

**Decision: DROP as a separate skill; MERGE into [[mstack-handoff]] as a `--bg` option** (synthesis §4.1, §5 row 14).

| Part | Goes into |
|---|---|
| Background launch command, mandatory `--name`, file-not-inline shell safety | [[mstack-handoff]] `--bg` branch |
| "The summary becomes the agent's prompt" redaction rule | [[mstack-handoff]]; [[mstack-always-on]] redaction line |

Org policy: the seeded prompt must use placeholders for customer PII.

## Related

- Same pack: [[mp-handoff]], [[mp-chief-of-staff]]
- Cluster: [[Cluster - Handoff and Resume]]
- Other packs: [[ps-playbook-session-pickup]], [[ps-playbook-pause-safely]], [[ao-context-engineering]]
- Pack overview: [[_Matt Pocock]]
