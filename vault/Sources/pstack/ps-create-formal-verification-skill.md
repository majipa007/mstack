---
type: source-skill
author: Lauren Tan
pack: pstack
name: create-formal-verification-skill
source_path: skills/create-formal-verification-skill/SKILL.md
upstream_commit: b1fbf4b
lines: 43
phase: testing-verification
invocation: user-only
tier: nice
cluster: "[[Cluster - Definition of Done]]"
converges_into: ["[[mstack-principle-prove-it-works]]", "[[mstack-lessons]]", "[[mstack-principle-encode-lessons-in-structure]]"]
tags: [skill, pack/pstack, phase/testing-verification, tier/nice]
updated: 26/11/2026
---

# create-formal-verification-skill

> Pick the highest-value property in the repo, verify it with the cheapest fitting formal tool, prove the check can fail, and leave a project-local skill that rechecks it.

## What it does

Tool-agnostic formal verification. Chooses a target where a bug costs most and tests reach least (concurrency, retries, state machines, parsers, unsafe code), picks a model checker, verifier, property tester or proof assistant to match the question, and generates a project-local verify skill with a coverage record and sync commit.

## When it fires

- `disable-model-invocation: true`. `/create-formal-verification-skill`, "model-check this race", "prove this invariant".

## How it works

1. Choose the target from the code: the strongest promise, not the easiest to verify.
2. Let the question choose the tool (TLA+ for ordering; code-level verifier for memory/overflow; generated-input testing when no verifier exists; proofs for unbounded properties).
3. Meet the quality bar: true to the code, able to fail, findings stay findings, honest about scope, readable without the tool, cheap to rerun, kept in step via a sync commit.
4. Generate the skill with coverage record and sync commit; refer to [[ps-statechart]] by name only.
5. Prove it on a scratch break in the real code; drop the break and confirm the baseline.
6. Hand off: what was verified, tool and why, bounds, findings in plain words, how to run, what is not covered.

## Notable ideas

- "**Able to fail.** A check that you have never seen fail proves nothing." (`skills/create-formal-verification-skill/SKILL.md:24`)
- "Choose the strongest such target in the repo, not the one that is easiest to verify." (`skills/create-formal-verification-skill/SKILL.md:15`)
- "Refer to `/statechart` by name. Its commands, options, and file paths change between releases and machines, so copy none of them" (`skills/create-formal-verification-skill/SKILL.md:35`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Mutation-style "able to fail" proof | Very high skill ceiling; rarely invoked |
| Sync-commit drift marker | No worked example |
| Tool choice driven by the question, not habit | Generated tools may need Java/TLA+ or language verifiers |

## Convergence

**Decision: NICE, not in the v1 lineup; graft the quality bar.** No mstack skill owns formal verification. The skill itself is logged in [[Gaps]] as an optional later L2 (`/mstack-formal`), and the bundled tool it leans on is in [[Dropped]] (see [[ps-statechart]]).

- Into [[mstack-principle-prove-it-works]]: "a check you have never seen fail proves nothing; show it failing on a deliberate break" (applies to tests, lints and hooks, not only formal checks).
- Into [[mstack-lessons]]: same rule for any new check `/retro` adds (pairs with PS `correct` "prove each new check fails on a real past mistake").
- Into [[mstack-principle-encode-lessons-in-structure]]: record which code a check covers plus the commit it was last confirmed against.
- Initiator: no default step.

## Related

- pstack: [[ps-maintain-formal-verification-skill]], [[ps-statechart]], [[ps-create-verification-skill]], [[ps-correct]], [[ps-principle-prove-it-works]]
- Cluster: [[Cluster - Definition of Done]]
- Matt Pocock: no equivalent
- Addy Osmani: no equivalent; nearest [[ao-test-driven-development]]
- mstack: [[mstack-principle-prove-it-works]], [[mstack-lessons]], [[mstack-principle-encode-lessons-in-structure]], [[Gaps]]
