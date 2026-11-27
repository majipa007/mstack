---
type: source-skill
author: Lauren Tan
pack: pstack
name: recall
source_path: skills/recall/SKILL.md
upstream_commit: b1fbf4b
lines: 35
phase: learning-retro
invocation: user-only
tier: nice
cluster: "[[Cluster - Handoff and Resume]]"
converges_into: ["[[mstack-catch-up]]"]
tags: [skill, pack/pstack, phase/learning-retro, tier/nice]
updated: 26/11/2026
---

# recall

> Rebuild the user's recent working context from their own chat transcripts plus the shared record (git, tracker, chat, error tracking), then hand back a tight brief.

## What it does

Answers "where did I leave off on X" with a capsule, per-thread status tags, recurring problems and one next move. Verified against live `git` and `gh`.

## When it fires

User-only: "recall my work on X", "catch me up", "where did I leave off", before starting or resuming work.

## How it works

1. Classify and route: one specific chat → Session pickup playbook; habits → `automate-me`; a full capsule already given → skip mining.
2. Lock scope: default last 7 days, active workspace only, topic if named. State it back.
3. Fan out cheap subagents over transcripts, ordered by real mtime, each returning one fixed schema per chat.
4. In parallel, one investigator per shared source (source control, issue tracker, chat and issue channels, long-form docs, error tracking). Default whenever a feature, file or bug is named; skipped only for pure activity recall. Null results are findings.
5. Verify surfaced PRs, branches and tickets with `git` and `gh`.
6. Write the brief: Capsule (≤5 bullets), Threads (one status tag each), Problems (≤5), Next move.

## Notable ideas

- Two records: "Your own chat history holds what you did and decided. The shared record holds everything that happened around the same code" (`skills/recall/SKILL.md:13`)
- Scope honesty: "Never quietly turn 'all' into 'recent N'." (`skills/recall/SKILL.md:18`)
- Privacy guard: "Never read another project's transcripts without being asked" (`skills/recall/SKILL.md:18`)
- Status tags: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, `[planned, not started]` (`skills/recall/SKILL.md:29`)
- "Null results are findings." (`skills/recall/SKILL.md:20`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Two-record model catches the bug tail that lives outside chats | Transcript paths are Cursor-specific |
| Status tags force a clear state per thread | Needs MCP access to trackers for the sweep |
| Verifies claims against live git | Reads chat history that may hold customer personal data |
| Workspace scope by default | Costly fan-out for a "where was I" question |

## Convergence

**Decision: NICE. Keep as user-only [[mstack-catch-up]]. PDPA-flagged.**

Why: `00-SYNTHESIS.md` §8.4 lists `/recall (PS; PDPA-flagged, workspace-scoped, redact PII)` under Learn, and Q16 asks whether to keep transcript mining at all.

What goes into [[mstack-catch-up]]:

- Classify-then-route, scope lock, two-record model, status tags, live verification, output contract.
- Transcript path → Claude Code `~/.claude/projects/<slug>/<session>.jsonl`.
- Shared record: the local markdown tracker (plan file and repo issue files) as the tracker source, plus `git` and `gh`; external trackers only through the optional adapters chosen in [[mstack-setup]].
- **PDPA / compliance review:** transcripts may contain customer personal data. Keep mining workspace-scoped, redact customer PII as placeholders ([Customer Name], [NRIC]), never send transcript content to a non-Claude model, and do not retain extracted briefs beyond the session without review.
- Initiator: a "resume" task type starts with recall or the session-pickup step of [[mstack-handoff]], shown as a checkbox the user can drop.

## Related

- Same pack: [[ps-playbook-session-pickup]] · [[ps-ketchup]] · [[ps-automate-me]] · [[ps-reflect]] · [[_pstack]]
- Cluster: [[Cluster - Handoff and Resume]]
- Same job elsewhere: [[mp-handoff]] · [[mp-claude-handoff]] · [[mp-chief-of-staff]] · [[ao-context-engineering]]
