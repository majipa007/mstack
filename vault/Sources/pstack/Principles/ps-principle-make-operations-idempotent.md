---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-make-operations-idempotent
source_path: skills/principle-make-operations-idempotent/SKILL.md
upstream_commit: b1fbf4b
lines: 15
phase: design
invocation: by-reference
tier: nice
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[mstack-ref-idempotency]]"]
tags: [skill, principle, pack/pstack, phase/design, tier/nice]
updated: 26/11/2026
---

# principle-make-operations-idempotent

> Every state-changing operation converges to the correct state however many times it runs and wherever the last run stopped.

## What it does

Prevents partial runs, crashes and retries from leaving corrupt or duplicated state, stale locks or half-written files.

## When it fires

Never from its description (`disable-model-invocation: true`). Architecture group of the index in `skills/poteto-mode/SKILL.md:53`. Trigger: designing commands, lifecycle steps or processing loops that run amid crashes, restarts and retries.

## How it works

1. Derive each step from the state that exists, not from what the previous run meant to do: read, compare to the goal, apply only the difference.
2. Make every leftover (lock, temp file, half-written record, claimed job) recognisable as stale by the next run.
3. Write to a temporary path and rename into place.
4. Test: what if this runs twice? What if the previous run crashed at every possible point? If the answer depends on leftovers, add a reconciliation step.

## Notable ideas

- "Derive each step from the state that exists, not from what the previous run meant to do." (`skills/principle-make-operations-idempotent/SKILL.md:11`)
- "The test: what happens if this runs twice?" (`skills/principle-make-operations-idempotent/SKILL.md:15`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Concrete test question; temp-path-and-rename recipe | Domain-specific; rarely triggered in ordinary feature work |
| Directly relevant to agent loops, setup scripts and overnight runs | |

## Convergence

**Decision:** reference, not a principle file (`00-SYNTHESIS.md` §8.5 lists `idempotency.md` under references).

What goes where:
- **Whole rule + "runs twice / crashed anywhere" test** → [[mstack-ref-idempotency]], combined with Osmani's idempotency material from API design. This leaf supplies the operational recipe (read-compare-apply, stale leftovers, temp + rename).
- **Pointer** from [[mstack-setup]] (it writes the L0 block "in place", so it must be safe to rerun) and from [[mstack-flow-autonomous-run]].
- InCorp_SG note: for IaC and pipeline steps (gap G2 in [[Gaps]]) the same test applies to Bicep/Terraform deploy scripts; live network changes still need human review.

## Related

- Same pack: [[ps-principle-separate-before-serializing-shared-state]] · [[ps-principle-build-the-lever]] · [[ps-playbook-autonomous-run]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Architecture]]
- Same job elsewhere: [[ao-api-and-interface-design]] · [[ao-ci-cd-and-automation]] · [[ao-shipping-and-launch]] · [[mp-wizard]]
- mstack: [[mstack-ref-idempotency]] · [[mstack-setup]] · [[mstack-flow-autonomous-run]]
