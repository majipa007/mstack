---
type: source-skill
author: Lauren Tan
pack: pstack
name: show-me-your-work
source_path: skills/show-me-your-work/SKILL.md
upstream_commit: b1fbf4b
lines: 82
phase: shipping-ops
invocation: user-only
tier: nice
cluster: "[[Cluster - Handoff and Resume]]"
converges_into: ["[[mstack-flow-autonomous-run]]", "[[mstack-flow-hillclimb]]", "[[mstack-ref-orchestration]]"]
tags: [skill, pack/pstack, phase/shipping-ops, tier/nice]
updated: 26/11/2026
---

# show-me-your-work

> An append-only TSV decision log for long or unattended runs, audited against the transcript and reviewed by a second model before hand-back.

## What it does

Keeps one canonical decision trail (`ts phase decision why evidence result`) so a human who stepped away can trust the result. Ships `scripts/log.sh` (spreadsheet-safe appender) and a one-line header template.

## When it fires

- `disable-model-invocation: true`. `/show-me-your-work`, or the router: "Long or unattended work → **show-me-your-work**." (`skills/poteto-mode/SKILL.md:29`)
- Opened by playbooks `autonomous-run` (`:10`), `autopilot-full` (`:12`) and `hillclimb` (`:9`); `pause-safely` (`:8`) points at an existing trail instead of duplicating it.

## How it works

1. Start `decisions.tsv` (or `.audit/<task-slug>.tsv` for parallel efforts) from the header template; keep it out of git by default.
2. Log decision points only: fork chosen, unit verified, pivot or revert with trigger, blocker, gate fixed. One row per loop iteration.
3. Evidence is a pointer (SHA, PR, `file:line`, artefact path), never prose.
4. Multi-run handoff: a new run's first row has phase `start` and names the `ts` range it did not write.
5. Append-only: a wrong call gets a superseding row.
6. End-of-run audit against this run's own transcript only; add superseding rows, never edit.
7. Cross-model review by a subagent on another vendor's model; reply ends with an "Attention" section led by `reviewed by <model>`.

## Notable ideas

- "Evidence is a pointer, not prose." (`skills/show-me-your-work/SKILL.md:13`)
- "Correct the log, not the story." (`skills/show-me-your-work/SKILL.md:63`)
- Scoped transcript reading: "Don't glob across `~/.cursor/projects/*/`. That reads unrelated private chats." (`skills/show-me-your-work/SKILL.md:57`)
- `log.sh` quotes cells starting `= + - @` so attacker-controlled evidence cannot become spreadsheet formulas (`skills/show-me-your-work/scripts/log.sh:26-39`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Transcript-audited, append-only provenance; nothing similar in the other packs | Overhead only pays off on long runs |
| CSV-injection-safe logging | Cursor-specific transcript paths and cross-vendor subagent model |
| "Attention" section gives the returning human a short risk list | Cross-vendor review sends code to a third party (PDPA flag) |

## Convergence

**Decision: NICE, fold into the long-run flows, not a standalone skill.**

- Into [[mstack-flow-autonomous-run]]: the TSV format, evidence-as-pointer, append-only and `start`-row rules, and the end-of-run transcript audit. The initiator ticks "keep a decision log" by default only when it classifies a task as long or unattended.
- Into [[mstack-flow-hillclimb]]: one row per attempt (keep or revert) as the hillclimb ledger, merged with Osmani's keep/revert ledger.
- Into [[mstack-ref-orchestration]]: the "Attention" section, but the reviewer is a **fresh-context Claude subagent**. Cross-vendor review is third-party sharing and needs org policy PDPA / compliance review before it is enabled (synthesis Q9).
- Transcript reading stays workspace-scoped with customer PII redacted ([Customer Name], [NRIC]).
- Not kept: Cursor `agent-transcripts/` paths, bash-only helper (rewrite as `log_decision.sh` if needed).

## Related

- pstack: [[ps-playbook-autonomous-run]], [[ps-playbook-autopilot-full]], [[ps-playbook-hillclimb]], [[ps-ketchup]], [[ps-principle-encode-lessons-in-structure]], [[ps-poteto-mode]]
- Cluster: [[Cluster - Handoff and Resume]]
- Matt Pocock: [[mp-handoff]], [[mp-chief-of-staff]] (dated, commit-pinned claims)
- Addy Osmani: [[ao-command-build]] (`/build auto` contract), [[ao-context-engineering]], [[ao-ref-orchestration-patterns]]
- mstack: [[mstack-flow-autonomous-run]], [[mstack-flow-hillclimb]], [[mstack-ref-orchestration]], [[mstack-handoff]]
