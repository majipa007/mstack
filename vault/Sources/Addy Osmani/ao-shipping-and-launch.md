---
type: source-skill
author: Addy Osmani
pack: osmani
name: shipping-and-launch
source_path: skills/shipping-and-launch/SKILL.md
upstream_commit: e997ac5
lines: 336
phase: shipping-ops
invocation: model
tier: nice
converges_into: ["[[mstack-release-check]]"]
tags: [skill, pack/osmani, phase/shipping-ops, tier/nice]
updated: 26/11/2026
---

# shipping-and-launch

> Safe, observable, reversible launches: pre-launch checklist, feature-flag lifecycle, staged rollout with numeric thresholds, error-budget gate and a rollback plan.

## What it does

Prepares production launches. Pulls in four shared checklists (security, performance, accessibility, definition of done). It is the skill `/ship` loads before fanning out to personas.

## When it fires

Model-invoked: "Use when preparing to deploy to production, or when asking what needs to be in place before shipping." (`skills/shipping-and-launch/SKILL.md:3`). Also reached through user-only `/ship` ([[ao-command-ship]]).

## How it works

1. **Pre-launch checklist** across code quality, security, performance, accessibility, infrastructure and docs.
2. **Feature flags**: off → team → 5% → 25/50/100% → clean up within 2 weeks; owner and expiry per flag; no nesting; test both states in CI.
3. **Staged rollout** with advance / hold / roll back thresholds per stage.
4. **Monitor** the first hour; confirm the rollback mechanism works.
5. **Error-budget gate** decides whether to ship at all.
6. **Rollback plan** with trigger conditions, steps, database considerations and time-to-rollback.

`/ship` adds: parallel fan-out to [[ao-agent-code-reviewer]], [[ao-agent-security-auditor]] and [[ao-agent-test-engineer]], merge in the main context, GO/NO-GO, a rollback plan mandatory before any GO, and a skip heuristic (≤2 files, <50 lines, no auth/payments/data/config).

## Notable ideas

- Numeric thresholds: "Error rate | Within 10% of baseline | 10-100% above baseline | >2x baseline" (`skills/shipping-and-launch/SKILL.md:148`)
- "P95 latency | Within 20% of baseline | 20-50% above baseline | >50% above baseline" (`:149`)
- Error budget: "Budget remaining > 20%  →  Ship normally; monitor closely" (`:249`); exhausted means freeze feature work.
- "Confirm rollback mechanism works (dry run if possible)" (`:241`)
- Skip heuristic: "Skip the fan-out only if all of the following are true: the change touches 2 files or fewer, the diff is under 50 lines" (`.claude/commands/ship.md:73`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Release mechanics no other pack has: numeric go/hold/rollback, error-budget gate | Assumes a team and real traffic (24-48 h canary, "team notified") |
| Rollback plan required before GO | No lightweight path inside the skill; only `/ship` has the skip heuristic |
| Skip heuristic routes trivial changes away from costly fan-out | Drift: "WCAG 2.1 AA" (`:55`) vs 2.2 in the a11y skill |
| | ErrorBoundary snippet sends `userId` to error tracking (`:203`), at odds with no-PII telemetry |

## Convergence

**Decision: NICE, base of [[mstack-release-check]]** (user-only; name avoids the built-in `ship`).

| Part | Goes into |
|---|---|
| GO/NO-GO merge, rollback plan before GO, Critical = NO-GO | [[mstack-release-check]] core contract |
| Skip heuristic (≤2 files, <50 lines, no auth/payments/data/config) | [[mstack-release-check]] + used by [[mstack-start]] to size the flow |
| Rollout thresholds, error-budget gate | [[mstack-release-check]] "full" mode reference |
| First-hour checks, rollback dry run | [[mstack-release-check]] post-deploy steps |
| Pre-launch checklist | Replaced by [[mstack-ref-definition-of-done]] + [[mstack-ref-security]] + observability Pre-Launch Gate |
| Fan-out personas | [[mstack-release-check]] leaf reviewers; security pass delegated to built-in `security-review` ([[Delegated to Built-ins]]) |
| 24-48 h canaries, team notifications as defaults | [[Dropped]]; add a "solo / lightweight" mode instead |

Deploys are irreversible actions under [[mstack-always-on]]: always pause. Anything touching production credentials or live network rules goes to human review. Replace the `userId` example with a placeholder such as `[Customer ID]`.

**Initiator step:** [[mstack-start]] appends [[mstack-release-check]] as the last step of [[mstack-flow-feature]]; the skip heuristic decides whether the fan-out sub-step is pre-ticked or shown unticked.

## Related

- Same pack: [[ao-command-ship]] · [[ao-ci-cd-and-automation]] · [[ao-observability-and-instrumentation]] · [[ao-ref-definition-of-done]] · [[ao-ref-observability-checklist]] · [[ao-security-and-hardening]] · [[ao-git-workflow-and-versioning]] · [[_Addy Osmani]]
- Cluster: none (closest: [[Cluster - Definition of Done]])
- Other packs, same job: [[ps-playbook-shipping]] · [[ps-playbook-opening-a-pr]] · [[ps-playbook-babysit]] · [[mp-pr]]
