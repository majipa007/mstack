---
type: convergence
title: Gaps
tags: [convergence, gaps]
updated: 26/11/2026
---

# Gaps

> What none of the three packs covers well, so mstack has to author it or decide to live without it.

Source: `research/00-SYNTHESIS.md` §6, narrowed by the verification notes in `analysis/01-lifecycle-coverage.md` §5. New authoring in the synthesis draft (§8.6): G1, G2, G5, G6. Priority order is [[Open Questions]] Q13.

| # | Gap | Proposed home | InCorp_SG flag |
|---|---|---|---|
| G1 | Production incident response | New flow (incident) | - |
| G2 | IaC and Azure DevOps | New reference + path-scoped rule | Live network rules: human review |
| G3 | Durable cross-session memory | [[mstack-handoff]], [[mstack-catch-up]], plan file | PDPA (transcripts) |
| G4 | Dependency upgrades | Candidate flow | - |
| G5 | PDPA gate | Gate step + security overlay | Compliance review |
| G6 | Spec criteria to telemetry | [[mstack-requirements]] + [[mstack-release-check]] | - |
| G7 | Shared artefact contract | Local markdown issues + spec path + plan file | - |
| G8 | Understand before you change | [[mstack-check-docs]] for now | - |
| G9 | Non-JS stack depth | Per-stack references | - |
| G10 | Always-on layer that loads | [[mstack-always-on]] | Editing CLAUDE.md: human review |

---

## G1: Production incident response and postmortems

- **What exists:** passing mentions only. Osmani's debugging skill says its triage works for production incidents ([[ao-debugging-and-error-recovery]], `AO/skills/debugging-and-error-recovery/SKILL.md:10`); [[ao-observability-and-instrumentation]] says to update runbooks; [[ps-why]] lists postmortems in its description. Nothing covers mitigate-first, comms or a blameless writeup.
- **Why it matters:** every pack's lifecycle ends at launch. The "it broke in prod" moment has no owner.
- **Proposed home:** a new incident flow for [[mstack-start]] to offer when it classifies a bug as a production incident: mitigate or roll back first ([[mstack-release-check]] rollback plan), then [[mstack-root-cause-analysis]], then a blameless postmortem that feeds [[mstack-lessons]].

## G2: IaC and cloud provisioning (Bicep, Terraform, Azure DevOps Pipelines)

- **What exists:** a grep finds 0 IaC content in Osmani or pstack skills. [[ao-ci-cd-and-automation]] is GitHub Actions only. [[mp-wizard]] covers human click-paths, not IaC.
- **Why it matters:** InCorp_SG defaults to Azure and Entra ID and prefers Bicep or Terraform over portal steps.
- **Proposed home:** a new reference (Bicep/Terraform review, `what-if` / `plan` before apply, managed identity, least privilege) loaded by a path-scoped rule (`paths: ["**/*.bicep", "**/*.tf"]`), plus an Azure DevOps Pipelines section next to the folded CI material in [[mstack-release-check]]. Reviews go through [[mstack-review]].
- **Flag:** any change to live firewall or network rules, or anything touching production credentials, needs human review before execution.

## G3: Durable cross-session memory

- **What exists:** Osmani admits nobody has solved it (`AO/docs/comparison.md:111`). [[mp-handoff]] is one-shot; [[mp-chief-of-staff]] is a beta wiki; [[ps-recall]] rebuilds memory from transcripts.
- **Why it matters:** if you only reach for skills now and then, memory is what lets the next run pick up earlier decisions.
- **Proposed home:** [[mstack-handoff]] (write), [[mstack-catch-up]] (read), the local markdown issues and plan file as task memory, and the glossary and ADRs from [[mstack-glossary]] as decision memory.
- **Flag:** transcript mining may read customer personal data. Keep it workspace-scoped, redact PII, and get a PDPA compliance review before any transcript content leaves the machine.

## G4: Standalone dependency-upgrade skill

- **What exists:** an upgrade workflow section inside [[ao-code-review-and-quality]] (`:285-306`), audit triage in [[ao-security-and-hardening]], expand/contract in [[ao-deprecation-and-migration]], [[ps-principle-migrate-callers-then-delete-legacy-apis]]. [[mp-migrate-to-shoehorn]] is a one-library one-off.
- **Why it matters:** the most common maintenance task on brownfield repos.
- **Proposed home:** a candidate upgrade flow (one dependency per change, read the changelog, green suite before and after, expand/contract for breaking changes) that the initiator can offer.

## G5: PDPA gate

- **What exists:** [[ao-security-and-hardening]] has a privacy section (minimisation, retention, consent-gated sharing, data-processing agreements). It names only GDPR and CCPA, has no cross-border transfer review, and is a section, not a gate.
- **Why it matters:** InCorp_SG requires compliance review for personal-data retention, cross-border transfer and third-party sharing.
- **Proposed home:** four touch points:
  1. the L0 pause line in [[mstack-always-on]];
  2. an "Ask first" boundary seeded in [[mstack-requirements]];
  3. an InCorp_SG overlay in [[mstack-ref-security]];
  4. a gate step in [[mstack-release-check]].
- **Flag:** this is compliance work. The gate flags for review; it never approves.

## G6: Spec success criteria to production telemetry

- **What exists:** [[ao-spec-driven-development]] has success criteria, [[ao-observability-and-instrumentation]] has on-call questions, and [[ao-shipping-and-launch]] watches business metrics. They are never linked.
- **Why it matters:** no pack checks that a shipped feature met its *goal*, only that it works.
- **Proposed home:** each success criterion in [[mstack-requirements]] names the signal that will show it; [[mstack-release-check]] checks the signal exists before GO; [[mstack-lessons]] reads it after release.

## G7: Shared artefact contract between phases

- **What exists:** Matt uses `.scratch/<feature>/issues/`, Osmani uses `SPEC.md` + `tasks/`, pstack uses a plan file with PR checkboxes.
- **Why it matters:** mixing packs breaks without one contract.
- **Proposed home:** local markdown files in the repo are the default task target ([[mstack-task-list]]: `.scratch/<feature>/issues/NN-slug.md`, with "Blocked by" lines or frontmatter for blocking and parent-child edges); GitHub Issues or Azure DevOps Boards are optional adapters chosen in [[mstack-setup]]. One spec path ([[mstack-requirements]]). A confirmed [[mstack-start]] pipeline is written to a markdown plan file holding the checklist (draft `.mstack/plan.md`), which makes it visible and resumable (plan file + git state).

## G8: Model-invocable "understand before you change"

- **What exists:** [[ps-how]], [[ps-why]], [[ps-teach]] and [[ps-playbook-investigation]] (all user-only). Matt deleted `zoom-out`.
- **Why it matters:** brownfield onboarding.
- **Proposed home:** for now these are grafted into [[mstack-check-docs]] as small extras. Whether "investigate / understand" deserves its own flow or L1 skill is an open question.

## G9: Non-JS stack depth

- **What exists:** examples are JS/TS almost everywhere.
- **Proposed home:** keep Osmani's "Discover the Stack First" step in [[mstack-test-first]]; add per-stack references (for example Python, .NET, PowerShell, Bicep) only when a real task needs them.

## G10: An always-on layer that actually loads on Claude Code

- **What exists:** Matt has none; pstack's principle index loads only through `/poteto-mode`; Osmani's SessionStart hook is deliberately unwired.
- **Proposed home:** [[mstack-always-on]] as a `## mstack` block in global `~/.claude/CLAUDE.md`. See [[Activation]].
- **Flag:** writing global CLAUDE.md changes harness config and needs human review.

---

## Initiator-specific gaps (new, from the Convergence Map)

The initiator needs a flow for every task type it can classify. The draft flow list covers feature, bug fix, hillclimb, autonomous run, pause, multi-phase plan and visual parity. These task types have source material but **no draft flow**:

| Task type | Source material today | Parked in |
|---|---|---|
| Refactor | [[ps-playbook-refactoring]] | [[mstack-principle-subtract-first]] |
| Investigate / understand | [[ps-playbook-investigation]], [[ps-how]], [[ps-why]] | [[mstack-check-docs]] |
| Performance issue (unmeasured) | [[ps-playbook-perf-issue]] | [[mstack-kpi]] |
| Production incident | none (G1) | none |
| Dependency upgrade | G4 material | none |
| IaC / infrastructure change | none (G2) | none |
| Docs / writing | [[ps-technical-writing]], [[mp-writing-for-agents]] | [[mstack-humanize]], [[mstack-write-for-ai]] |

Bug-fix sub-paths (regression, crash, flaky test, performance regression, production incident) are not split anywhere in the three packs. [[mp-diagnosing-bugs]] has one loop for all bugs, and [[ps-playbook-bug-fix]] has one playbook. A per-bug-type path is new design work. See [[Open Questions]].
