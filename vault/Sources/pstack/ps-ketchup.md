---
type: source-skill
author: Lauren Tan
pack: pstack
name: ketchup
source_path: skills/ketchup/SKILL.md
upstream_commit: b1fbf4b
lines: 43
phase: writing
invocation: user-only
tier: nice
cluster: "[[Cluster - Handoff and Resume]]"
converges_into: ["[[mstack-handoff]]", "[[mstack-flow-autonomous-run]]", "[[mstack-flow-multi-phase-plan]]", "[[mstack-start]]"]
tags: [skill, pack/pstack, phase/writing, tier/nice]
updated: 26/11/2026
---

# ketchup

> Catch the user up on everything since their last message, in plain words and small visuals, and list every decision waiting on them with enough context to decide from the reply alone.

## What it does

A precise spec for the "I was away, what do I need to decide?" moment. Read-only turn. The reply leads with what waits on the user, then a short story, then action items each with a pick, evidence and risk.

## When it fires

- `disable-model-invocation: true`. `/ketchup`.
- `autopilot-full` playbook's reply contract: "catch the operator up per the **ketchup** skill" (`skills/poteto-mode/playbooks/autopilot-full.md:25`).

## How it works

1. Window = since the user's last own message (notifications and subagent results are not theirs).
2. Read-only: gather own work, subagent reports, others' messages, live PR/CI/agent state; verify each number.
3. Action item = a call only the user can take (choice, approval, irreversible step, missing access). Never invent one.
4. Opening sentence names what waits on the user, or says nothing does.
5. Pictures first (screenshots, videos, Mermaid), then one bullet per thing asked for with status, ≤3 "changes what you know" lines, one line of work left.
6. Action items: the call, your pick, what it changes for users, evidence, risk (even when low). Options get gain and cost each.
7. Word budget about 100 words of story and about 30 words per item; never cut items to fit.

## Notable ideas

- "Work you can still do yourself is not an action item. Never make up a call to fill the reply." (`skills/ketchup/SKILL.md:17`)
- "Never cut items or shrink them to stay under a word count" (`skills/ketchup/SKILL.md:23`)
- "A Markdown table is not a visual" (`skills/ketchup/SKILL.md:37`)
- "never draw or generate a picture of a screen you did not capture." (`skills/ketchup/SKILL.md:43`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Separates "what happened" from "what you must decide" | Depends on `/bro` and `/visualize` (outside the shard) |
| Every action item carries a pick, evidence and risk | Rules are dense; an agent may miss some |
| Fits a user who steps away and returns to decide | Visual rules assume a chat surface that renders images |

## Convergence

**Decision: NICE. Becomes the human-facing hand-back format, not a separate command.**

- Into [[mstack-handoff]]: a `--me` (catch-me-up) mode alongside the agent-to-agent handoff: window since last user message, opening sentence naming what waits, action items with pick / evidence / risk, "never invent a call".
- Into [[mstack-flow-autonomous-run]] and [[mstack-flow-multi-phase-plan]]: the **Reply:** contract uses the ketchup shape.
- Into [[mstack-start]]: when a pipeline finishes or pauses, the initiator's summary lists unticked / blocked steps as ketchup-style action items (call, pick, risk), so the next checkbox round starts from them.
- Not kept: `/bro` voice dependency, `/visualize` dependency, Cursor-specific rendering assumptions.

## Related

- pstack: [[ps-ketchup-video]], [[ps-bro]], [[ps-show-me-your-work]], [[ps-playbook-autopilot-full]], [[ps-playbook-session-pickup]], [[ps-playbook-pause-safely]]
- Cluster: [[Cluster - Handoff and Resume]]
- Matt Pocock: [[mp-handoff]], [[mp-wait-what]], [[mp-chief-of-staff]]
- Addy Osmani: [[ao-context-engineering]]
- mstack: [[mstack-handoff]], [[mstack-flow-autonomous-run]], [[mstack-flow-multi-phase-plan]], [[mstack-start]]
