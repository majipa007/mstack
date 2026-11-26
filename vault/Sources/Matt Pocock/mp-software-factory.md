---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: software-factory
source_path: skills/in-progress/software-factory/SKILL.md
upstream_commit: 6f7f783
lines: 98
phase: design
invocation: user-only
tier: drop
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[Dropped]]", "[[mstack-flow-autonomous-run]]", "[[mstack-constraints]]", "[[mstack-start]]"]
tags: [skill, pack/mattpocock, phase/design, tier/drop]
updated: 26/11/2026
---

# software-factory

> A canonical vocabulary and design method for a system of agents that turns tickets, PRs and schedules into merged code.

## What it does

A glossary (with `_Avoid_` aliases) plus a design method for unattended agent pipelines. Supporting files (418 lines): `EXAMPLE-TASKS.md` and four dated vendor surveys (`TICKET-TRACKERS.md`, `GIT-HOSTS.md`, `RUNNERS.md`, `OBSERVABILITY-PLATFORMS.md`). Beta (`in-progress/`). README: "Call it alongside a grilling session."

## When it fires

- User only (`disable-model-invocation: true`).

## How it works

1. Use the canonical terms: **Task**, **Trigger**, **Run** (never waits for a human), **Runner** (disposable), **Ticket tracker**, **Ticket source**, **Git host**, **Orchestrator**, **Observability platform**.
2. Start from the user's problem, using `EXAMPLE-TASKS.md` (explore, implement, review, rework, decompose, ratchet, fix, architecture, retro).
3. **Start slow**: three brakes (automated checks, automated review, human review); add one throttled trigger at a time.
4. **Fill every slot** with a product, using the surveys only to get oriented.
5. **Question every task**: trigger, reads/writes, what it triggers next, where a human re-enters, what stops double work.
6. Done when every slot is filled and every question is answered.

## Notable ideas

- "Every trigger is an accelerator. Accelerators without brakes make a slop cannon." (`skills/in-progress/software-factory/SKILL.md:56`)
- "A run never waits for a human: it ends" (`:19`)
- Ratchet: "One small PR a day keeps human review cheap, and the check only ever gets stricter." (`EXAMPLE-TASKS.md:51`)
- "A failure in a fix run's own work triggers nothing, so fixes never chain." (`EXAMPLE-TASKS.md:66`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Only skill here about unattended agents at scale | Large (~516 lines); vocabulary, not a procedure |
| Brakes model, ratchet, "fixes never chain", loop caps | Surveys will age |
| Dated-survey format with "what goes stale fastest" | Security only as a research question; Azure DevOps / Entra path thin |

## Convergence

**Decision: DROP the skill and the bundled surveys** (synthesis §4.1). Listed in [[Dropped]]. Keep the method.

| Part | Goes into |
|---|---|
| Brakes model, one throttled trigger at a time, cap every loop before a human, "fixes never chain" | [[mstack-flow-autonomous-run]] |
| Ratchet task (take one file off the exception list per PR) | [[mstack-constraints]] (pairs with AO ratchets) |
| "Question every task" (trigger, reads/writes, next, human re-entry, dedupe) | [[mstack-start]]: a check each proposed pipeline step should pass (what starts it, what it produces, what follows, where the user re-enters) |
| Dated-survey format for vendor references | mstack reference-writing convention ([[mstack-writing-for-agents]]) |

**InCorp_SG: needs human review before execution.** A factory design touches CI secrets and production credentials. IaC and Azure DevOps coverage is gap G2 in [[Gaps]].

## Related

- Same pack: [[mp-loop-me]], [[mp-implement-spec]], [[mp-triage]], [[mp-chief-of-staff]]
- Cluster: [[Cluster - Implementation]]
- Other packs: [[ao-command-build]], [[ao-constraint-driven-development]], [[ao-ci-cd-and-automation]], [[ps-playbook-autonomous-run]], [[ps-playbook-autopilot-full]], [[ps-automate-me]]
- Pack overview: [[_Matt Pocock]]
