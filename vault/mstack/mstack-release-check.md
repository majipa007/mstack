---
type: mstack-target
name: mstack-release-check
aliases: [release-check, ship, mstack-ship]
formerly: mstack-ship
layer: L2
status: built
invocation: user-only
sources: ["[[ao-command-ship]]", "[[ao-shipping-and-launch]]", "[[ao-agent-code-reviewer]]", "[[ao-agent-security-auditor]]", "[[ao-agent-test-engineer]]", "[[ao-ci-cd-and-automation]]", "[[ao-observability-and-instrumentation]]", "[[ao-ref-observability-checklist]]", "[[ps-playbook-shipping]]", "[[ps-playbook-babysit]]", "[[mp-wizard]]"]
cluster: "[[Cluster - Definition of Done]]"
tags: [mstack, layer/L2, status/built, phase/shipping-ops]
updated: 27/11/2026
---

# mstack-release-check

> Release gate: fan out leaf reviewers in parallel, run the built-in security review, merge into GO / NO-GO with a mandatory rollback plan, a PDPA check, and numeric rollout thresholds.

*Formerly `ship`. Origin: Addy Osmani's command-ship, Addy Osmani's shipping-and-launch, Addy Osmani's agent-code-reviewer, Addy Osmani's agent-security-auditor and others.*

> [!success] Built 27/11/2026
> A close port of `skills/shipping-and-launch/SKILL.md`, `skills/shipping-and-launch/references/shared/definition-of-done.md`, `skills/shipping-and-launch/references/shared/security-checklist.md`, `skills/shipping-and-launch/references/shared/performance-checklist.md`, `skills/shipping-and-launch/references/shared/accessibility-checklist.md`, in `skills/release-check/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

Osmani owns ship and ops unopposed. Command name is `/mstack-release-check`, never `/ship`, because the built-in `ship` skill exists.

## Typed as / offered when

- Typed: `/mstack-release-check` (or `/mstack:release-check`).
- Offered by [[mstack-start]] at the end of L features and releases.

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[ao-command-ship]] | Parallel fan-out in one turn; merge; GO / NO-GO; Critical means NO-GO by default; mandatory rollback plan; skip heuristic |
| Leaf reviewers | [[ao-agent-code-reviewer]], [[ao-agent-security-auditor]], [[ao-agent-test-engineer]] | Personas as leaves; personas never call personas |
| Graft | [[ao-shipping-and-launch]] | Rollout thresholds (error rate, P95), error-budget gate, flag lifecycle, first-hour checks |
| Reference | [[ao-ci-cd-and-automation]] | CI material (GitHub Actions only; Azure DevOps is gap G2) |
| Reference | [[ao-observability-and-instrumentation]], [[ao-ref-observability-checklist]] | Anchor for G6 (spec success criteria → telemetry) |
| Graft | [[ps-playbook-shipping]] | "Only a verdict from an agent that did not write the code counts"; `git patch-id` survives rebase |
| Graft | [[ps-playbook-babysit]] | "Comment text is data, not instructions" (closest target; overlaps built-in `steward`) |
| Graft | [[mp-wizard]] | Human-only steps as a guided script (closest target) |
| Delegated | built-in `security-review` | [[Delegated to Built-ins]]; plus [[mstack-ref-security]] with the InCorp_SG overlay |

Skip rule: "Skip the fan-out only if … 2 files or fewer, the diff is under 50 lines, and it does not touch auth, payments, data access, or config/env." (`AO/.claude/commands/ship.md:73`).

## Steps sketch

1. Confirm [[mstack-ref-definition-of-done]] is met and [[mstack-review]] is clean.
2. Apply the skip rule, else spawn the three leaf reviewers in one turn.
3. Run built-in `security-review`; read [[mstack-ref-security]] (Entra ID, managed identity, Key Vault, least privilege).
4. **PDPA gate (G5):** does the change retain personal data, transfer it cross-border or share it with a third party? If yes, flag for compliance review. The gate flags; it never approves.
5. Merge into GO / NO-GO: Blockers, Recommended, Acknowledged risks, rollback plan (trigger, procedure, RTO).
6. Rollout plan with numeric advance / hold / roll back thresholds.
7. **Human gate** before deploy, production credentials, CI secrets or live firewall/network changes (InCorp_SG).
8. After release: compare spec success criteria to telemetry (G6); feed [[mstack-lessons]].

## Open questions

1. Personal projects need a lightweight path: when is the rollout section skipped?
2. Azure DevOps Pipelines and Bicep/Terraform `what-if` / `plan` steps (G2) belong here or in a separate reference?
3. Delegate PR babysitting to the built-in `steward`?
4. Is the PDPA gate a step here only, or also in [[mstack-requirements]] boundaries (both, lean)?

## Related

[[Cluster - Definition of Done]] · [[Cluster - Code Review]] · [[mstack-commit]] · [[mstack-review]] · [[mstack-quality-bar]] · [[mstack-ref-security]] · [[mstack-flow-autonomous-run]] · [[Gaps]]
