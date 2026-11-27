---
type: source-skill
author: Addy Osmani
pack: osmani
name: deprecation-and-migration
source_path: skills/deprecation-and-migration/SKILL.md
upstream_commit: e997ac5
lines: 252
phase: shipping-ops
invocation: model
tier: nice
converges_into: ["[[mstack-task-list]]", "[[mstack-principle-subtract-first]]", "[[mstack-release-check]]"]
tags: [skill, pack/osmani, phase/shipping-ops, tier/nice]
updated: 26/11/2026
---

# deprecation-and-migration

> Code is a liability: decide whether to sunset, migrate consumers yourself (the Churn Rule), and change production schemas with expand/contract.

## What it does

Covers removing systems, APIs and features safely and moving consumers off them. Includes a deprecation decision, advisory vs compulsory deprecation, a four-step migration process (build replacement, announce, migrate incrementally, remove), four migration patterns (strangler, adapter, feature flag per user, expand/contract for schemas) and handling zombie code.

## When it fires

Model-invoked. Fires on removing systems, APIs or features, migrating users, "migrating a database schema in production, such as renaming or dropping a column without downtime (expand/contract)", and maintain-vs-sunset decisions. Positive prompts include "Rename a database column without downtime". Only 1 eval case.

## How it works

1. **Decide:** unique value, consumer count, replacement exists, migration cost, cost of not deprecating.
2. **Choose** advisory (default) or compulsory (security/cost; requires tooling).
3. **Process:** build and prove the replacement in production → announce (notice template) → migrate consumers one at a time → verify zero usage → remove code, tests, docs, config and notices.
4. **Pick a pattern:** strangler (0/10/50/100%), adapter, per-user flag, expand/contract.
5. **Handle zombie code:** assign an owner or deprecate.

## Notable ideas

- "**The Churn Rule:** If you own the infrastructure being deprecated, you are responsible for migrating your users" (`skills/deprecation-and-migration/SKILL.md:106`)
- "**Additive first, destructive last and alone.**" (`skills/deprecation-and-migration/SKILL.md:191`)
- "**Every migration has a tested down path.** A migration you can't reverse is a deploy you can't roll back." (`skills/deprecation-and-migration/SKILL.md:192`)
- Design-time question: "How would we remove this in 3 years?" (`:35`)
- "Zombie code cannot stay in limbo — it either gets investment or removal." (`:207`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Few packs cover removing code at all | Organisation-oriented (consumers, announcements); less useful for solo repos |
| Expand/contract worked example (`name` → `full_name`: expand, dual-write, batched backfill, switch reads, contract in a later deploy) is production-ready | No codemod guidance (Rule of 500 lives in [[ao-code-simplification]]) |
| Churn Rule assigns migration cost to the owner | 1 eval case; "Celebrate — removing code is an achievement" (`:117`) adds tone, not content |
| Tested-down-path rule | No Azure / IaC angle (Bicep/Terraform resource retirement) |

## Convergence

**Decision:** keep as reference material, no standalone skill (`analysis/06` §5.4: "Reference from `to-tickets` (wide refactors) together with PS `migrate-callers-then-delete`"). No dedicated migration note exists in the draft target list, so the closest targets are used.

What goes where:
- **Expand/contract recipe, strangler and adapter patterns** → [[mstack-task-list]] wide-refactor / schema-change section (MP [[mp-to-tickets]] already orders expand-contract tickets); this is also where "fenced breakage only inside expand-contract" from [[mstack-build]] is defined.
- **Churn Rule + migrate callers then delete** → [[mstack-principle-subtract-first]] (merges pstack [[ps-principle-migrate-callers-then-delete-legacy-apis]]).
- **Tested down path + "additive first, destructive last and alone"** → [[mstack-release-check]] rollback-plan requirement for any deploy carrying a migration. Dropping a column or table in production is a data deletion and stays on the always-pause list in [[mstack-always-on]]; personal-data columns also trigger the PDPA retention flag.
- **Deprecation decision questions and notice template** → optional appendix of [[mstack-task-list]]; if the user wants a separate `mstack-ref-migration` file, that is new authoring → [[Gaps]].
- **Zombie-code rule, "Celebrate"** → [[Dropped]].

Pipeline role ([[mstack-start]]): a task classified "schema change" or "API removal" gets a pipeline with checked steps `expand → dual-write → backfill → switch reads → contract (separate deploy)`, each a separate local markdown ticket, with a human-pause before the contract step.

## Related

- Same pack: [[ao-api-and-interface-design]] · [[ao-code-simplification]] · [[ao-incremental-implementation]] · [[ao-shipping-and-launch]] · [[_Addy Osmani]]
- Cluster: none (single-pack domain skill); closest [[Cluster - Tickets]] and [[Cluster - Architecture]]
- Same job elsewhere: [[mp-to-tickets]] · [[mp-codebase-design]] · [[ps-principle-migrate-callers-then-delete-legacy-apis]] · [[ps-playbook-refactoring]] · [[ps-principle-subtract-before-you-add]]
- mstack: [[mstack-task-list]] · [[mstack-principle-subtract-first]] · [[mstack-release-check]]
