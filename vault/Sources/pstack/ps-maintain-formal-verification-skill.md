---
type: source-skill
author: Lauren Tan
pack: pstack
name: maintain-formal-verification-skill
source_path: skills/maintain-formal-verification-skill/SKILL.md
upstream_commit: b1fbf4b
lines: 58
phase: testing-verification
invocation: user-only
tier: nice
cluster: "[[Cluster - Definition of Done]]"
converges_into: ["[[mstack-principle-prove-it-works]]", "[[mstack-root-cause-analysis]]", "[[mstack-review]]"]
tags: [skill, pack/pstack, phase/testing-verification, tier/nice]
updated: 26/11/2026
---

# maintain-formal-verification-skill

> Bring formal checks back in line after the code changed without rechecking, and label each failure as drift in the verification or a bug in the code.

## What it does

Upkeep for a verify skill from [[ps-create-formal-verification-skill]] (or any model-checker / prover / verifier skill). Names the stale pass, a check that still passes while describing code that no longer exists, as the main risk.

## When it fires

- `disable-model-invocation: true`. `/maintain-formal-verification-skill`, "is the model still true to the code", or after merges and refactors that touched verified code.

## How it works

1. Find the checks by behaviour; collect property, covered code, bounds, command, sync commit.
2. Run each check as-is and record the result (a pass only means the old description holds).
3. Read every change to covered code since the sync commit, including moved or renamed code, and classify: no effect / verification no longer describes code / promise changed on purpose (cite evidence) / promise may be broken.
4. Update from the code, not from the result; change a property only for an intended promise change.
5. Rerun. On pass, re-break the new code to prove the check can still fail. On fail, replay the counterexample against real code: impossible step = model error, all steps possible = bug.
6. Update the verify skill and sync commit; run it once as the next agent would.
7. Report outcome per check: `in sync`, `updated`, `bug`, `blocked` (updated + bug allowed).

## Notable ideas

- "the check can keep passing while it describes code that no longer exists. That pass is the dangerous case, because it looks like a proof." (`skills/maintain-formal-verification-skill/SKILL.md:9`)
- "Update from the code, not from the result" (`skills/maintain-formal-verification-skill/SKILL.md:38`)
- "For a check that passed before you updated it and fails after, say that the old pass was on a stale description." (`skills/maintain-formal-verification-skill/SKILL.md:56`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Stale-pass framing applies to any test, spec or doc | Same niche as its sibling |
| Four-way change classification is reusable | Requires an existing formal verify skill |
| Verification updates kept in a separate change from product fixes | Long; heavy for most repos |

## Convergence

**Decision: NICE, not in the v1 lineup; graft two reusable rules.** No mstack target owns formal-check upkeep; noted in [[Gaps]] together with its sibling.

- Into [[mstack-principle-prove-it-works]]: "a passing check that no longer describes the code is a stale pass, not a proof"; after updating any check, re-break to show it can still fail.
- Into [[mstack-root-cause-analysis]]: when a test or model reports a failure, replay it step by step against the real code; classify "the check is wrong" vs "the code is wrong" before fixing either.
- Into [[mstack-review]] (Spec axis): the four-way classification (no effect / description stale / promise changed on purpose with evidence / promise may be broken) when a diff touches code that a spec, test or doc describes.
- Initiator: no default step.

## Related

- pstack: [[ps-create-formal-verification-skill]], [[ps-statechart]], [[ps-maintain-verification-skill]], [[ps-principle-prove-it-works]]
- Cluster: [[Cluster - Definition of Done]]
- Matt Pocock: no equivalent
- Addy Osmani: no equivalent; nearest [[ao-constraint-driven-development]] (do not lower the bar to get green)
- mstack: [[mstack-principle-prove-it-works]], [[mstack-root-cause-analysis]], [[mstack-review]], [[Gaps]]
