---
type: source-skill
author: Addy Osmani
pack: osmani
name: ci-cd-and-automation
source_path: skills/ci-cd-and-automation/SKILL.md
upstream_commit: e997ac5
lines: 395
phase: shipping-ops
invocation: model
tier: drop
converges_into: ["[[mstack-release-check]]", "[[Dropped]]"]
tags: [skill, pack/osmani, phase/shipping-ops, tier/drop]
updated: 26/11/2026
---

# ci-cd-and-automation

> A GitHub Actions primer that makes CI the enforcement point for every other skill: gate pipeline, templates, deployment strategies, CI-failure feedback loop.

## What it does

Sets up or modifies build and deployment pipelines with quality gates, preview deployments, feature flags, staged rollout and a manual rollback workflow. Also covers environment/secrets layout, Dependabot, a Build Cop role and CI speed-ups.

## When it fires

Model-invoked: "Use when setting up or modifying build and deployment pipelines." (`skills/ci-cd-and-automation/SKILL.md:3`). The body adds debugging CI failures.

## How it works

1. **Gate pipeline**: lint → types → unit → build → integration → E2E → audit → bundle size; no gate skipped.
2. **GitHub Actions templates**: basic, Postgres service, Playwright with artefact on failure.
3. **Feed CI failures back to the agent** with a paste-the-error prompt and a failure-type → action map.
4. **Deployment**: previews, feature flags, staged rollout, `workflow_dispatch` rollback.
5. **Hygiene**: environments and secrets, Dependabot/Renovate, branch protection, optimisation tree for pipelines over 10 minutes.

## Notable ideas

- "**No gate can be skipped.** If lint fails, fix lint — don't disable the rule." (`skills/ci-cd-and-automation/SKILL.md:54`)
- Rollback workflow passes input through env and does not "interpolate it into the script (shell injection)" (`:271`).
- "CI should never have production secrets." (`:286`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| A few sharp rules: no skipped gates, no prod secrets in CI, env-passed workflow inputs | GitHub Actions and npm only; no Azure DevOps Pipelines, no IaC |
| CI-failure feedback loop to the agent | Loop is manual copy-paste; no `gh run view --log-failed` automation |
| | Rollout percentages (1/10/100%, `:216`) contradict [[ao-shipping-and-launch]] (5/25/50/100%) |
| | `npm audit --audit-level=high` (`:97`) contradicts the security skill's reachability triage |
| | No SHA-pinned actions, OIDC to cloud or least-privilege `permissions:` |

## Convergence

**Decision: DROP as a skill; fold its few good rules into [[mstack-release-check]] as a reference.** Low uniqueness; the base model writes competent GitHub Actions.

| Part | Goes into |
|---|---|
| No skipped gates; fix the code, not the test | [[mstack-release-check]] + reinforces [[mstack-quality-bar]] (bar-lowering moves) |
| No production secrets in CI; env-passed inputs | [[mstack-ref-security]] CI section |
| Feed CI failures back to the agent (automate with `gh run view --log-failed`) | [[mstack-release-check]] post-push loop |
| Templates, Build Cop, Dependabot YAML, rollout percentages | [[Dropped]] |
| Azure DevOps Pipelines, Bicep/Terraform, OIDC / workload identity federation, pinned actions | [[Gaps]] (G2, new authoring; prefer IaC per org policy) |

Any change to live pipelines, service connections or CI secrets touches production credentials: human review before execution.

**Initiator step:** none on its own. [[mstack-start]] surfaces "watch CI and feed failures back" as a checkbox inside [[mstack-release-check]].

## Related

- Same pack: [[ao-shipping-and-launch]] · [[ao-git-workflow-and-versioning]] · [[ao-security-and-hardening]] · [[ao-observability-and-instrumentation]] · [[ao-command-ship]] · [[_Addy Osmani]]
- Cluster: none (closest: [[Cluster - PR and Commit]])
- Other packs, same job: [[ps-playbook-shipping]] · [[ps-playbook-babysit]] · [[mp-setup-pre-commit]] · [[mp-wizard]]
