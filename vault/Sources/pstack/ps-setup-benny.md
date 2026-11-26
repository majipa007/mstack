---
type: source-skill
author: Lauren Tan
pack: pstack
name: setup-benny
source_path: automations/benny/skills/setup-benny/SKILL.md
upstream_commit: b1fbf4b
lines: 265
phase: meta-routing
invocation: user-only
tier: drop
converges_into: ["[[Dropped]]"]
tags: [skill, pack/pstack, phase/meta-routing, tier/drop]
updated: 26/11/2026
---

# setup-benny

> Install and configure the dormant "Benny" automation pack (Slack issue triage + repro) into a target repo, then create its two Cursor Automations safely.

## What it does

Copies the benny pack into a target repository, enables pstack at project scope, collects about a dozen required choices (Slack, tracker, repo, routing, control adapter, model, budget), and drafts the two live automations through Cursor's built-in `/automate`. It ends with a thread-safety test before any traffic is enabled.

## When it fires

- `disable-model-invocation: true`, and it is not exposed as a slash skill at all. A human starts setup by pointing Cursor at `automations/benny/FOR_AGENTS.md`; the bootstrap then reads this file from `.cursor/automations/benny/skills/setup-benny/SKILL.md`.

## How it works

1. Copy the pack into the target repo, keeping destination-only files; enable pstack in project settings.
2. Verify in a fresh agent that shared skills (`why`, `tdd`, `unslop`, six principles) resolve at project scope.
3. Adapt the configuration; keep user config outside the pack.
4. Fill the required choices; check integration capabilities (Slack, tracker, repo).
5. Prepare the routing map (ping policy defaults to off).
6. Verify the control adapter (7-capability contract for driving the real app UI).
7. Create or update the two automations one at a time, only through `/automate`.
8. Run the thread-safety test; do not enable either automation until it passes.

## Notable ideas

- "Do not count a skill loaded from the current session or a user-scoped plugin." (`automations/benny/skills/setup-benny/SKILL.md:60`) - verify installs from a clean agent, not the one doing the install.
- "Do not enable either automation until the thread-safety test passes after the editor save." (`automations/benny/skills/setup-benny/SKILL.md:247`)
- User intent lives in a first-person `FOR_AGENTS.md`, which setup paraphrases into each automation prompt.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Fresh-agent verification of installed skills | Locked to Cursor Automations, `/automate` and Slack |
| Safety test gates go-live | About 12 required choices plus a user-built control adapter |
| Secret-free committed config preferred | Self-described work in progress; no Claude Code equivalent |

## Convergence

**Decision: DROP** (synthesis §4.2 "benny automations"; analysis/03 §5). Listed in [[Dropped]] as "Cursor-only benny automation".

- "Verify the install from a fresh agent, not the current session" is a candidate check for [[mstack-setup]] (not yet recorded in that note; idea only, no graft).
- Ops automation (issue intake, production incidents) is the open authoring gap G1 in [[Gaps]].
- InCorp_SG flag: any reuse that wires Slack tokens, tracker API keys or automation credentials needs human review before execution; Slack reports may carry customer PII, so PDPA retention and third-party sharing need compliance review.

## Related

- pstack: [[ps-triage-issue-reports]], [[ps-reproduce-and-fix-issues]], [[ps-setup-pstack]], [[_pstack]]
- Matt Pocock: [[mp-wizard]] (human-only setup steps), [[mp-setup-matt-pocock-skills]]
- Addy Osmani: [[ao-ci-cd-and-automation]]
- Cluster: [[Cluster - Routing]]
- mstack: [[Dropped]], [[mstack-setup]], [[Gaps]]
