---
type: source-skill
author: Lauren Tan
pack: pstack
name: blast-radius
source_path: skills/blast-radius/SKILL.md
upstream_commit: b1fbf4b
lines: 50
phase: review
invocation: user-only
tier: must
cluster: "[[Cluster - Code Review]]"
converges_into: ["[[mstack-impact-check]]", "[[mstack-review]]", "[[mstack-principle-prove-it-works]]"]
tags: [skill, pack/pstack, phase/review, tier/must]
updated: 26/11/2026
---

# blast-radius

> Find what a change breaks outside the diff, and prove the one fact its safety depends on by running real code instead of writing it up.

## What it does

A review mode for small diffs you don't trust. It skips caller-listing (grep does that) and goes after breakage grep cannot see, then grades every safety claim on a five-rung evidence ladder.

## When it fires

- `disable-model-invocation: true`. `/blast-radius`, "blast radius of X", "what could this break", or "reviewing a small diff you don't trust".
- Companion to `how` (what code does) and `why` (why it is shaped so).

## How it works

1. Read the change, including what the diff does not spell out. Pull the PR and commits.
2. Find the one fact the change is safe because of.
3. Look where grep stops: library source at the pinned version and local patches, timing (microtasks, teardown), JSON/DB columns/wire formats, other languages reading the same bytes, feature flags, code three hops downstream.
4. Rate each risk by real likelihood and cost; list cleared risks separately; cite real `file:line`.
5. Prove the one fact with a script or test that runs real code; paste the output.
6. For wide changes, run an `arena` (several models, merged answers).
7. Hand back: what it does, the one fact (with ladder rung or "unproven"), risks, cleared, before-you-merge check.

## Notable ideas

- "A blast-radius writeup that sounds right is worthless. It reads as convincing whether or not it's true." (`skills/blast-radius/SKILL.md:17`)
- Evidence ladder, from "1. You said so. Worthless on its own." to "5. You reproduced it in the running app." (`skills/blast-radius/SKILL.md:23-27`)
- "get it as far down this list as is cheap, and say where it stopped." (`skills/blast-radius/SKILL.md:21`)
- "Listing the callers is not the job. ... The job is the breakage grep won't show you." (`skills/blast-radius/SKILL.md:13`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Evidence ladder is the best reusable verification vocabulary in any pack | `arena` is pstack-internal and cross-vendor |
| "One fact it's safe because of" focuses effort on the load-bearing assumption | No structured output template beyond five headings |
| Hand-back marks claims proven or unproven | Finding the right "one fact" depends on judgement |

## Convergence

**Decision: MUST. Keep as the user-only [[mstack-impact-check]] (L2) and export its ladder.**

- Into [[mstack-impact-check]]: the whole flow (steps 1-7) and hand-back shape, rewritten. The `arena` step becomes "for wide changes, offer [[mstack-compare-options]]" with a Claude-only judge (cross-vendor judging is third-party sharing: PDPA review).
- Into [[mstack-review]]: the evidence ladder and "one fact" question go into the **Correctness** sub-agent brief, alongside PS `interrogate` run-proof and Osmani's mutation probe (synthesis cluster 9).
- Into [[mstack-principle-prove-it-works]]: the five rung names as the shared vocabulary for every verification claim (and the "measured / inferred / guess" label in [[mstack-always-on]]).
- Initiator: in [[mstack-flow-bug-fix]] and [[mstack-flow-feature]], "blast-radius check" is an unticked optional step that the initiator pre-ticks when the diff touches shared libraries, wire formats, DB schema or feature flags.

## Related

- pstack: [[ps-interrogate]], [[ps-arena]], [[ps-how]], [[ps-why]], [[ps-principle-prove-it-works]], [[ps-unslop]]
- Cluster: [[Cluster - Code Review]]
- Matt Pocock: [[mp-code-review]]
- Addy Osmani: [[ao-code-review-and-quality]], [[ao-doubt-driven-development]], [[ao-command-review]], [[ao-agent-code-reviewer]]
- mstack: [[mstack-impact-check]], [[mstack-review]], [[mstack-stress-test]], [[mstack-principle-prove-it-works]], [[mstack-compare-options]]
