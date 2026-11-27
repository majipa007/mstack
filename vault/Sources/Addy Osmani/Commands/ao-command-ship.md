---
type: source-command
author: Addy Osmani
pack: osmani
name: /ship
source_path: .claude/commands/ship.md
upstream_commit: e997ac5
lines: 73
phase: shipping-ops
invocation: user-only
tier: must
cluster: "[[Cluster - Definition of Done]]"
converges_into: ["[[mstack-release-check]]", "[[mstack-ref-orchestration]]"]
tags: [skill, command, pack/osmani, phase/shipping-ops, tier/must]
updated: 26/11/2026
---

# /ship

> Pre-launch gate as a parallel fan-out: three specialist personas review the change at once, the main agent merges their reports, and the output is GO / NO-GO with a mandatory rollback plan.

## What it does

Invokes [[ao-shipping-and-launch]] and spawns [[ao-agent-code-reviewer]], [[ao-agent-security-auditor]] and [[ao-agent-test-engineer]] concurrently. The main session, not a persona, synthesises the verdict. It is the repo's only example of the endorsed "parallel fan-out with merge" pattern (Pattern 3, `references/orchestration-patterns.md:48-64`; see [[ao-ref-orchestration-patterns]]).

## When it fires

Only when the user types it (`disable-model-invocation: true`). Collides in name with Claude Code's built-in `ship` skill, so mstack cannot reuse the name.

## How it works

1. **Phase A, fan-out:** issue all three Agent calls in one assistant turn (sequential calls "defeat the purpose"). Other harnesses run the personas in sequence and treat outputs as parallel.
2. **Phase B, merge in the main context:** code quality, security (Critical/High → blocker), performance, accessibility (handled directly), infrastructure (env vars, migrations, monitoring, flags), documentation.
3. **Phase C, decision:** `## Ship Decision: GO | NO-GO` with Blockers, Recommended fixes, Acknowledged risks, **Rollback plan** (trigger conditions, procedure, recovery time objective), and the full specialist reports.
4. **Rules:** parallel only; personas never call each other; rollback plan mandatory before GO; any Critical → NO-GO by default unless the user accepts the risk.
5. **Skip the fan-out** only if ≤2 files, <50-line diff, and no auth, payments, data access or config/env.

## Notable ideas

- Rollback before GO: "The rollback plan is mandatory before any GO decision." (`.claude/commands/ship.md:71`)
- Default verdict under a Critical: "the default verdict is NO-GO unless the user explicitly accepts the risk" (`.claude/commands/ship.md:72`).
- Computed skip rule (`.claude/commands/ship.md:73`): a step that turns itself off by measurable criteria, not by feel.
- Persona override: user-level `.claude/agents/` definitions win over the plugin's, "by design" (`.claude/commands/ship.md:27`).

## Strengths / Weaknesses

- **Strengths:** the only ship/ops gate in any pack. Fresh-context reviewers in parallel; merge stays with the agent that holds the user's context. Clear, numeric skip criteria.
- **Weaknesses:** personas are thinner copies of the skills (the reviewer lacks the mutation probe). Team-scale defaults (canary windows, notifications) are heavy for a solo user. Security leg names OWASP but not Entra ID, Key Vault or PDPA. No Azure DevOps pipeline checks.

## Convergence

**Decision:** MUST, rebuilt as user-only [[mstack-release-check]] (renamed to avoid the built-in).

| Part | Goes to |
|---|---|
| Fan-out in one turn, merge in main, no persona-to-persona calls | [[mstack-release-check]]; doctrine in [[mstack-ref-orchestration]] |
| `code-reviewer` leg | [[mstack-review]] run as a fresh-context leaf |
| `security-auditor` leg | Built-in `security-review` ([[Delegated to Built-ins]]) + [[mstack-ref-security]] with the InCorp_SG overlay (Entra ID, managed identity, Key Vault, PDPA gate) |
| `test-engineer` leg | [[mstack-release-check]] coverage leg, using [[mstack-principle-test-behavior]] |
| GO / NO-GO template, mandatory rollback plan, Critical → NO-GO | [[mstack-release-check]] |
| Skip criteria (≤2 files, <50 lines, no sensitive areas) | [[mstack-release-check]] and [[mstack-start]] (default-off rule for the fan-out step) |
| Infra / docs merge checks | [[mstack-release-check]] with [[mstack-ref-definition-of-done]]; IaC and Azure DevOps → [[Gaps]] |

InCorp_SG flag: anything that deploys, touches production credentials, API keys or live firewall/network rules stays a human-reviewed pause in [[mstack-release-check]] even after GO.

**Initiator role:** "ship gate" is the last checkbox of [[mstack-flow-feature]]. The initiator pre-computes the skip rule from the diff and shows it, e.g. "fan-out: off (2 files, 31 lines, no sensitive paths)", so the user sees why a step is unticked.

## Related

- Same pack: [[ao-shipping-and-launch]] · [[ao-agent-code-reviewer]] · [[ao-agent-security-auditor]] · [[ao-agent-test-engineer]] · [[ao-ref-orchestration-patterns]] · [[ao-observability-and-instrumentation]] · [[ao-ci-cd-and-automation]] · [[ao-command-review]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Definition of Done]]
- Other packs: [[ps-playbook-shipping]] · [[ps-interrogate]] · [[ps-blast-radius]] · [[mp-code-review]] · [[mp-pr]]
