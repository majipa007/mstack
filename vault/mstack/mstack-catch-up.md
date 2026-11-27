---
type: mstack-target
name: mstack-catch-up
aliases: [catch-up, recall, mstack-recall]
formerly: mstack-recall
layer: L2
status: built
invocation: user-only
sources: ["[[ps-recall]]"]
cluster: "[[Cluster - Handoff and Resume]]"
tags: [mstack, layer/L2, status/built, phase/learning-retro, pdpa-flag]
updated: 27/11/2026
---

# mstack-catch-up

> Rebuild your recent working context from session history plus the shared record (git, tracker), verified against live state, and return a short brief: capsule, threads with one status tag each, problems, next move.

*Formerly `recall`. Origin: pstack's recall.*

> [!success] Built 27/11/2026
> A close port of `pstack/skills/recall/SKILL.md`, in `skills/catch-up/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

**PDPA flag:** this reads chat transcripts, which may contain customer personal data. Needs compliance review before adoption (synthesis Q16).

## Purpose

"Where did I leave off?" for someone who works across many sessions. Two records: your own history and the shared record.

## Typed as / offered when

- Typed: `/mstack:catch-up [topic] [--days N]`.
- Offered by [[mstack-start]] when a new chat starts with "continue" or "where was I".

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[ps-recall]] | Lock scope (default 7 days, active workspace only; "Never quietly turn 'all' into 'recent N'"); fan out cheap readers; one investigator per shared source; "Null results are findings."; verify against live `git`; status tags (`[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, `[planned, not started]`) |

## Steps sketch

1. Classify: one chat → [[mstack-handoff]] resume instead.
2. Lock scope and say it.
3. Read transcripts for this workspace only; never another project's without being asked.
4. In parallel, sweep git, the plan file and the local markdown ticket files (or the optional tracker adapter).
5. Verify every claim against live state.
6. Reply: Capsule (≤5 bullets), Threads (one status tag each), Problems (≤5), Next move. Redact customer PII.

## Open questions

1. Keep at all (Q16)? Alternative: rely on the plan file, ticket files and handoff files only, no transcript reading.
2. Claude Code transcript paths differ from Cursor's; needs an adapter.
3. Retention: recall output must not be stored anywhere durable without review.

## Related

[[Cluster - Handoff and Resume]] · [[mstack-handoff]] · [[mstack-lessons]] · [[mstack-start]] · [[ps-automate-me]]
