---
type: source-skill
author: Lauren Tan
pack: pstack
name: triage-issue-reports
source_path: automations/benny/skills/triage-issue-reports/SKILL.md
upstream_commit: b1fbf4b
lines: 240
phase: spec-planning
invocation: user-only
tier: drop
converges_into: ["[[Dropped]]"]
tags: [skill, pack/pstack, phase/spec-planning, tier/drop]
updated: 26/11/2026
---

# triage-issue-reports

> Benny's triage automation: classify one Slack issue report, dedupe it against the tracker, create a ticket only for a clear new bug, and post exactly one verdict.

## What it does

Reads one Slack report in full (including attachments), traces a likely cause before routing, classifies it (bug, performance, feature request, question/feedback, reroute), dedupes against the tracker, and posts one thread-only verdict ending in a machine-readable marker (`[benny:bug]`, `[benny:performance]`, `[benny:other]`). It never reproduces or fixes.

## When it fires

- `disable-model-invocation: true`. Read only by the configured Benny triage automation in Cursor; never a slash skill.

## How it works

1. Freeze source coordinates (channel, thread root).
2. Read the whole report and its attachments.
3. Trace the cause before routing.
4. Classify; when bug versus feature is unclear, do not file.
5. Apply the configured routing map.
6. Use the issue-tracker adapter contract.
7. Dedupe into one of four outcomes.
8. Pass a seven-condition create gate before writing a ticket.
9. Post one verdict with a marker; if the post fails after a ticket was created, run the compensation action and verify it.
10. Watch one follow-up window.

## Notable ideas

- "Prefer no ticket over a guessed or duplicate ticket." (`automations/benny/skills/triage-issue-reports/SKILL.md:26`)
- Coordinator-only side effects: child prompts must forbid every Slack write (`automations/benny/skills/triage-issue-reports/SKILL.md:23`).
- Compensating actions: cancel a created ticket if the handoff fails, and verify the cancellation (`automations/benny/skills/triage-issue-reports/SKILL.md:138`).
- A marker protocol between automations replaces free-text matching.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Fail-closed everywhere (missing config means no post, no ticket) | Slack + Cursor Automations only |
| Trace cause before routing; dedupe before create | Heavy config; work in progress |
| Compensation for partial failure | Inbound reports are external, untrusted and may contain customer PII |

## Convergence

**Decision: DROP** (synthesis §4.2). Listed in [[Dropped]].

- The triage shape (classify, dedupe, ask one focused question when unclear) is already covered by [[mp-triage]] feeding [[mstack-task-list]].
- The classify-first step is the same move [[mstack-start]] makes for every task (bug vs feature vs perf decides the flow); no text is grafted.
- Fail-closed gates and compensating actions are kept as ideas for any future ops automation in [[Gaps]].
- InCorp_SG flag: ingesting Slack reports into a tracker is third-party data sharing; use [Customer Name] style placeholders and route any retention or cross-border transfer through PDPA compliance review.

## Related

- pstack: [[ps-setup-benny]], [[ps-reproduce-and-fix-issues]], [[_pstack]]
- Matt Pocock: [[mp-triage]], [[mp-to-tickets]]
- Addy Osmani: [[ao-planning-and-task-breakdown]]
- Cluster: [[Cluster - Tickets]]
- mstack: [[Dropped]], [[mstack-task-list]], [[mstack-start]]
