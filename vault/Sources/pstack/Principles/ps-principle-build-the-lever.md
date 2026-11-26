---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-build-the-lever
source_path: skills/principle-build-the-lever/SKILL.md
upstream_commit: b1fbf4b
lines: 14
phase: implementation
invocation: by-reference
tier: must
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[mstack-ref-worker]]", "[[mstack-ref-orchestration]]", "[[mstack-principle-prove-it-works]]", "[[mstack-implement]]"]
tags: [skill, principle, pack/pstack, phase/implementation, tier/must]
updated: 26/11/2026
---

# principle-build-the-lever

> For any non-trivial work, build the tool that does or proves it (codemod, script, generator, delegate skill) instead of working by hand.

## What it does

Prevents hand-made edits and analyses that nobody can rerun or audit, and fan-out to subagents with no shared recipe. The tool is the artefact a reviewer reruns.

## When it fires

Never from its description (`disable-model-invocation: true`). Core group of the index in `skills/poteto-mode/SKILL.md:46`. Trigger: "any non-trivial work". Cited in `skills/poteto-mode/playbooks/worktree-cleanup.md:3` and `docs/guide/06-verify-and-ship.md:75`.

## How it works

1. Decide by triviality, not repetition: skip the tool only for a couple of obvious edits.
2. Do the first unit by hand.
3. Build the smallest tool that does or proves the job; rerun it on that first unit to prove it. Make it safe to rerun.
4. Prefer a deterministic tool over fan-out. If you fan out, write the recipe, the verification contract and the fences as one skill the delegates read and cannot edit.
5. Self-audit: applying the principle leaves a file in the diff. Commit it when the work outlives the session.

## Notable ideas

- "The bar is triviality, not repetition." (`skills/principle-build-the-lever/SKILL.md:9`)
- "No script, codemod, generator, or delegate skill in the diff means you didn't apply it." (`skills/principle-build-the-lever/SKILL.md:13`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Built-in self-audit (a file exists or it was not applied) | "Any non-trivial work" is very wide; read literally it over-engineers small tasks |
| "Hand-do one unit, then automate and validate on it" bootstrap | No direct equivalent in the other packs to cross-check against |
| Fan-out contract idea feeds the delegate model | |

## Convergence

**Decision:** keep (MUST in `00-SYNTHESIS.md` §4.2), but the synthesis' 11-file principle list (§8.5) has **no `build-the-lever` file**. Logged in [[Gaps]] as an open choice: add a twelfth principle file, or keep it split as below.

What goes where (current draft):
- **Fan-out recipe + verification contract + fences as one read-only file** → [[mstack-ref-worker]] (the delegate contract) and [[mstack-ref-orchestration]].
- **"Script the check, rerun it"** → [[mstack-principle-prove-it-works]], which already says to script the check.
- **"First unit by hand, then build the tool"** → [[mstack-implement]] guidance for sweeps and migrations, alongside [[mstack-principle-sequence-verifiable-units]].
- Narrow the trigger in mstack: "more than a handful of similar edits, or a check you will run again".

## Related

- Same pack: [[ps-principle-prove-it-works]] · [[ps-principle-sequence-verifiable-units]] · [[ps-principle-encode-lessons-in-structure]] · [[ps-playbook-worktree-cleanup]] · [[ps-create-verification-skill]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Implementation]]
- Same job elsewhere: [[ao-ci-cd-and-automation]] · [[mp-implement-spec]]
- mstack: [[mstack-ref-worker]] · [[mstack-ref-orchestration]] · [[mstack-principle-prove-it-works]] · [[mstack-implement]] · [[Gaps]]
