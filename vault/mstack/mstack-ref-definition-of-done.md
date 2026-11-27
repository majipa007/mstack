---
type: mstack-target
layer: L3
kind: reference
status: draft
name: ref-definition-of-done
planned_path: references/definition-of-done.md
merged_from: ["[[ao-ref-definition-of-done]]", "[[ps-principle-prove-it-works]]", "[[ps-create-verification-skill]]", "[[ps-playbook-multi-phase-plan]]"]
cluster: "[[Cluster - Definition of Done]]"
tags: [mstack, layer/L3, kind/reference, status/draft]
updated: 26/11/2026
---

# reference: definition-of-done

> The standing bar every change clears, the same every time. Acceptance criteria say "did we build this thing?"; the DoD says "is it finished to our standard?".

Osmani: "A Definition of Done that is renegotiated every sprint is not a Definition of Done." (`references/definition-of-done.md:59`)

## Draft checklist

Tailor once per repo in [[mstack-setup]], then reuse unchanged. Every flow ends on this gate.

**Correctness (per task)**
- [ ] Acceptance criteria met
- [ ] Verified at runtime on the matching surface, output shown ([[mstack-principle-prove-it-works]])
- [ ] New behaviour covered by tests that fail without the change ([[mstack-principle-test-behavior]])
- [ ] Existing tests pass; no regressions
- [ ] Error paths handled, not only the happy path

**Quality (per task)**
- [ ] Scoped to the task; out-of-scope findings listed under "Noticed, not touching"
- [ ] No dead code, debug output or commented-out blocks
- [ ] Lint and format pass
- [ ] Review findings fixed before the final commit ([[mstack-review]])

**Integration and docs (per feature)**
- [ ] Works with the rest of the system, not only in isolation
- [ ] Migrations, config, feature flags accounted for
- [ ] Public interface changes: backward compatibility or expand/contract
- [ ] Decisions worth keeping recorded as ADRs ([[mstack-glossary]])

**Ship-readiness (per release)**
- [ ] Security reviewed for untrusted input, auth, secrets, data handling ([[mstack-ref-security]], built-in `security-review`)
- [ ] Observability on new critical paths
- [ ] Rollback path exists for anything risky ([[mstack-release-check]])
- [ ] Human reviewed and approved before merge or deploy

**InCorp_SG additions (always)**
- [ ] No secrets or customer PII in code, logs, test fixtures, PR text ([Customer Name], [NRIC] placeholders)
- [ ] PDPA check: personal-data retention, cross-border transfer or third-party sharing flagged for compliance review ([[Gaps]] G5)
- [ ] IaC change: `what-if` / `terraform plan` output attached; live firewall/network rules have human sign-off ([[Gaps]] G2)
- [ ] Finished steps ticked in the plan file

## Merged from

| Source | What it contributes |
|---|---|
| [[ao-ref-definition-of-done]] (base) | Standing checklist, DoD vs acceptance criteria, per task / feature / release scopes |
| [[ps-principle-prove-it-works]] | The runtime-proof line is non-negotiable |
| [[ps-create-verification-skill]] | A `verify-<app>` skill makes the runtime line one command |
| [[ps-playbook-multi-phase-plan]] | Unit / live / perf boxes per PR: "Tests alone are not sufficient verification." (`playbooks/multi-phase-plan.md:8`) |

## Used by

Final gate in every flow ([[mstack-flow-feature]], [[mstack-flow-bug-fix]], [[mstack-flow-hillclimb]], [[mstack-flow-autonomous-run]], [[mstack-flow-multi-phase-plan]], [[mstack-flow-visual-parity]]) · [[mstack-build]] · [[mstack-release-check]].

## Open

A `Stop` hook that enforces this at end of turn is a noted option, not built (analysis/06 §5.8; human review required).

## Related

[[Cluster - Definition of Done]]
