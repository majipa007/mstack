---
type: source-skill
author: Lauren Tan
pack: pstack
name: maintain-verification-skill
source_path: skills/maintain-verification-skill/SKILL.md
upstream_commit: b1fbf4b
lines: 39
phase: testing-verification
invocation: user-only
tier: nice
cluster: "[[Cluster - Definition of Done]]"
converges_into: ["[[mstack-setup]]", "[[mstack-ref-orchestration]]", "[[mstack-lessons]]"]
tags: [skill, pack/pstack, phase/testing-verification, tier/nice]
updated: 26/11/2026
---

# maintain-verification-skill

> A periodic pass that keeps a verify skill and its feature map true to the app: parallel read-only source readers per feature, one serial live driver, at most one PR of proven corrections.

## What it does

The upkeep loop for a skill made by [[ps-create-verification-skill]]. Covers every feature from source and exercises every feature live, then classifies each mismatch as doc drift, harness gap or product gap.

## When it fires

- `disable-model-invocation: true`. `/maintain-verification-skill` or "audit the verify skill".
- No cadence or code-change trigger; a human must remember to run it.

## How it works

0. Locate the target verify skill; ask if several, stop if none.
1. Index hygiene: fix missing, extra, duplicate or dead map entries.
2. Source wave: one read-only subagent per feature file, concurrent; return "feature summary / source entry points / likely drift or none / one recipe".
3. Reconcile: merge recipes, spot-check drift, sweep recent churn for unmapped surfaces (concrete source path required).
4. Live pass by the coordinator only, required even when source looks clean, under three invariants (doctor before driving, evidence survives cleanup, nothing outlives its drive).
5. Triage: doc drift (fix map), harness gap (fix harness), product gap (report, keep out of the PR).
6. Outcome `clean`, `changed` (one PR) or `blocked`.

## Notable ideas

- "a behavior the map describes that the app no longer does is either doc drift (fix the map) or a product regression (report it, don't paper over it in docs)." (`skills/maintain-verification-skill/SKILL.md:21`)
- "Children never drive the app and never edit files." (`skills/maintain-verification-skill/SKILL.md:29`)
- Evidence "checked at its named location, not assumed" (`skills/maintain-verification-skill/SKILL.md:33`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Clean split: parallel read-only readers, one serial live driver | Assumes a PR workflow and Cursor paths |
| Three fixed outcomes; honest "blocked" | No trigger tied to code change |
| Never edits product code; product gaps are reported, not papered over | Long single paragraph for the live pass |

## Convergence

**Decision: NICE. A "maintain" mode of the verify-skill option in [[mstack-setup]]**, not a separate command (keeps the L2 count down). No dedicated mstack target exists; this is the closest.

- Into [[mstack-setup]]: `/mstack-setup verify --maintain` runs the seven-step pass (steps 0-6) with the three outcomes and the drift / harness gap / product gap triage.
- Into [[mstack-ref-orchestration]]: the pattern "fan out read-only readers, serialise side effects in one coordinator", which matches Osmani's depth ≤ 1 doctrine.
- Into [[mstack-lessons]]: a product gap found here is a retro input, not a doc fix.
- Missing trigger (run after N merges, or when covered files change) is logged in [[Gaps]].
- Initiator: when the initiator sees a feature change in a repo with a verify skill whose map lacks that feature, it adds an unticked "update the verify map" step.

## Related

- pstack: [[ps-create-verification-skill]], [[ps-maintain-formal-verification-skill]], [[ps-principle-separate-before-serializing-shared-state]], [[ps-swarm]]
- Cluster: [[Cluster - Definition of Done]]
- Matt Pocock: no equivalent
- Addy Osmani: [[ao-browser-testing-with-devtools]], [[ao-ref-orchestration-patterns]]
- mstack: [[mstack-setup]], [[mstack-ref-orchestration]], [[mstack-lessons]], [[Gaps]]
