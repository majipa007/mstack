---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-never-block-on-the-human
source_path: skills/principle-never-block-on-the-human/SKILL.md
upstream_commit: b1fbf4b
lines: 15
phase: principle
invocation: by-reference
tier: nice
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[mstack-always-on]]", "[[mstack-ref-worker]]", "[[mstack-flow-autonomous-run]]"]
tags: [skill, principle, pack/pstack, phase/principle, tier/nice]
updated: 26/11/2026
---

# principle-never-block-on-the-human

> The human supervises asynchronously: on reversible work, proceed and present; confirm only irreversible actions.

## What it does

Stops agents stalling on "should I do X?" for reversible choices, which wastes the human's time and halts unattended runs.

## When it fires

Never from its description (`disable-model-invocation: true`). Delegation group of the index in `skills/poteto-mode/SKILL.md:68`. Trigger: tempted to ask "should I do X?" on reversible work. Reinforced by poteto-mode's Autonomy section and `skills/poteto-mode/worker.md`.

## How it works

1. Proceed, then present: do X, explain why.
2. Self-heal: log a problem you notice and fix it next round.
3. Irreversible actions (force-push, deleting production data, external messages) still require confirmation.
4. Reversible actions (code, notes, splitting tasks) proceed without blocking.
5. Product direction comes from the human; execution does not block.

## Notable ideas

- "Since code changes are reversible and reviewable, a wrong decision usually costs less than blocking." (`skills/principle-never-block-on-the-human/SKILL.md:9`)
- "Product direction comes from the human. Execution should not block." (`skills/principle-never-block-on-the-human/SKILL.md:15`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Clean reversible vs irreversible split with the escalation line stated | Directly opposes Matt `grilling` and Osmani `interview-me`, which ask on purpose |
| Enables overnight and parallel runs | Irreversible list too narrow for InCorp_SG (no credentials, API keys, firewall rules, PDPA items) |

## Convergence

**Decision:** keep, but **scoped to execution** and widened (`00-SYNTHESIS.md` §5 "ask vs proceed"; `research/pstack/03-principles.md` "Drop or rewrite" item 2). No principle file.

What goes where:
- **Rule, phase-scoped** → [[mstack-always-on]] L0 line: "Reversible work: proceed and report. Always pause for irreversible actions: force-push, deploy, data deletion, external messages, and (InCorp_SG) production credentials, API keys, live firewall/network rules, personal-data retention, cross-border transfer or third-party sharing (PDPA)."
- **Subagent contract** → [[mstack-ref-worker]], without pstack's "never ask" during planning.
- **Overnight mode** → [[mstack-flow-autonomous-run]], with Osmani's "stop at what `git revert` can't undo".
- Planning steps ([[mstack-deep-dive]], [[mstack-requirements]], [[mstack-task-list]]) are explicitly exempt: they ask.

Pipeline role ([[mstack-start]]): the initiator itself asks once (the checkbox plan), which is planning; after confirmation the execution steps proceed under this rule and pause only on the InCorp_SG list.

## Related

- Same pack: [[ps-principle-guard-the-context-window]] · [[ps-playbook-autonomous-run]] · [[ps-agent-poteto-agent]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Implementation]]
- Same job elsewhere (opposing, for planning): [[mp-grilling]] · [[mp-grill-me]] · [[ao-interview-me]]; consistent: [[mp-wizard]] · [[ao-command-build]]
- mstack: [[mstack-always-on]] · [[mstack-ref-worker]] · [[mstack-flow-autonomous-run]] · [[mstack-start]]
