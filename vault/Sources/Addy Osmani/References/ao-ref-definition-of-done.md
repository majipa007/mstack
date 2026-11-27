---
type: source-reference
author: Addy Osmani
pack: osmani
name: definition-of-done
source_path: references/definition-of-done.md
upstream_commit: e997ac5
lines: 67
phase: testing-verification
invocation: by-reference
tier: must
cluster: "[[Cluster - Definition of Done]]"
converges_into: ["[[mstack-ref-definition-of-done]]"]
tags: [skill, reference, pack/osmani, phase/testing-verification, tier/must]
updated: 26/11/2026
---

# definition-of-done

> A standing, project-wide bar every change must clear, kept separate from per-task acceptance criteria.

## What it does

Splits two questions: acceptance criteria ask "did we build *this thing*?" per task; the Definition of Done asks "is it *ready*?" and never changes. Used as the final gate by planning, incremental implementation and shipping.

## When it fires

By reference from `planning-and-task-breakdown`, `incremental-implementation` and `shipping-and-launch`.

## How it works

1. Check **Correctness**: acceptance criteria met, runtime-verified, tests that fail without the change, no regressions, edge and error paths handled.
2. Check **Quality**: intent-revealing code, no duplicated logic, no dead code, scoped to the task, lint passes.
3. Check **Integration**: works with the rest of the system; migrations, config and flags accounted for; backward compatibility.
4. Check **Documentation**: public behaviour documented, ADRs where warranted, timeless language.
5. Check **Ship-readiness**: security reviewed, observability in place, rollback path, human approval before merge or deploy.
6. Apply per task (Correctness + Quality), per feature (+ Integration + Documentation), per release (all, plus shipping gates).

## Notable ideas

- "Code runs and behaves as intended, verified at runtime, not just compiled or typechecked" (`references/definition-of-done.md:23`)
- "New behavior is covered by tests that fail without the change and pass with it" (`:24`)
- "A Definition of Done that is renegotiated every sprint is not a Definition of Done." (`:59`)
- Red flag: "\"It's done, I just haven't run it yet\": unverified work is not done." (`:63`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Short (67 lines), checkable, stack-neutral | Some items are team-flavoured ("every sprint") |
| AC vs DoD split stops "tests pass" being treated as done | No proof format; says what, not how to evidence it |
| Graduated application per task / feature / release | Physically duplicated into several skills' `references/shared/` |

## Convergence

**Decision: MUST.** Becomes [[mstack-ref-definition-of-done]] as a single canonical file (no byte copies).

| Part | Goes into |
|---|---|
| AC vs DoD table | [[mstack-ref-definition-of-done]] opening |
| Standing checklist (trimmed) | [[mstack-ref-definition-of-done]]; Correctness section mirrors [[mstack-principle-prove-it-works]] |
| Per task / feature / release application | Mapped to [[mstack-build]] (per ticket), [[mstack-flow-feature]] (per feature), [[mstack-release-check]] (per release) |
| "Human approved before merge or deploy" | [[mstack-always-on]] pause list |
| Ship-readiness security line | Extended with the InCorp_SG PDPA check ([[Gaps]] G5) |

**Initiator step:** every flow [[mstack-start]] proposes ends with a fixed "DoD check" step. It is shown checked and greyed: the user can see it but should not remove it without saying why.

## Related

- Same pack: [[ao-shipping-and-launch]] · [[ao-planning-and-task-breakdown]] · [[ao-incremental-implementation]] · [[ao-code-review-and-quality]] · [[ao-ref-observability-checklist]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Definition of Done]]
- Other packs, same job: [[ps-principle-prove-it-works]] · [[ps-create-verification-skill]] · [[mp-implement]]
