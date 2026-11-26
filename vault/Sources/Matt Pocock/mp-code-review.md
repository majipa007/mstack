---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: code-review
source_path: skills/engineering/code-review/SKILL.md
upstream_commit: 6f7f783
lines: 89
phase: review
invocation: model
tier: must
cluster: "[[Cluster - Code Review]]"
converges_into: ["[[mstack-review-diff]]"]
tags: [skill, pack/mattpocock, phase/review, tier/must]
updated: 26/11/2026
---

# code-review

> Reviews a diff since a fixed point along two independent axes, Standards and Spec, in parallel fresh-context sub-agents, and reports them side by side without reranking.

## What it does

Separates "did we build it well?" (Standards) from "did we build what was asked?" (Spec). The Standards axis always carries a built-in 12-smell Fowler baseline, so it works even in repos with no documented standards.

## When it fires

Model-invoked. Description ends "Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to "review since X"." Called by [[mp-implement]] and [[mp-implement-spec]]. Competes with the Claude Code built-in `code-review` skill of the same name (`analysis/06` §5.2).

## How it works

1. **Pin the fixed point** (ask if missing). `git diff <fp>...HEAD` (merge-base) plus `git log <fp>..HEAD --oneline`. Verify with `git rev-parse` and fail early on an empty diff.
2. **Find the spec**: issue refs in commits → path argument → `docs/`, `specs/`, `.scratch/` → ask. None → Spec axis skipped.
3. **Find standards**: every doc on how code is written (`CODING_STANDARDS.md`, `CONTRIBUTING.md` mandatory if present) plus the smell baseline (Mysterious Name, Duplicated Code, Feature Envy, Data Clumps, Primitive Obsession, Repeated Switches, Shotgun Surgery, Divergent Change, Speculative Generality, Message Chains, Middle Man, Refused Bequest).
4. **Spawn both sub-agents together**, foreground, fresh context; each brief caps the sub-agent's **report** at 400 words. Baseline pasted in full into the Standards brief. Missing spec → Spec sub-agent skipped and noted.
5. **Aggregate** under `## Standards` and `## Spec`, no merging or reranking; end with per-axis counts and the worst finding per axis.

## Notable ideas

- "A bad ref or empty diff should fail here, not inside two parallel sub-agents." (`skills/engineering/code-review/SKILL.md:23`)
- Baseline rules: "**The repo overrides.**" and "**Always a judgement call.**" (`skills/engineering/code-review/SKILL.md:40-41`)
- Scope creep is a first-class Spec finding: "behaviour in the diff that wasn't asked for" (`:72`).
- "Reporting them separately stops one axis from masking the other." (`:89`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Spec gaps cannot hide behind style findings | No correctness/bug-hunting, security, performance or test-adequacy axis |
| Portable smell baseline with "repo overrides" | No severity scale; no single action list (by design) |
| Fail-fast on bad ref / empty diff | No pass that tries to disprove findings before reporting |
| Fresh contexts, fixed briefs, word-capped reports | No fix step; name clashes with built-in `code-review` |

## Convergence

**Decision:** MUST, **structural base** for [[mstack-review-diff]] (`00-SYNTHESIS.md` §5 row 9; named `review-diff`, never `review`/`code-review`, per `analysis/06` C8).

What goes where:
- **Two-axis structure, fixed-point pinning, spec-source search order, no-rerank aggregation** → [[mstack-review-diff]] as-is.
- **12-smell baseline with "repo overrides" / "always a judgement call"** → Standards axis of [[mstack-review-diff]]; Osmani's five bar-lowering moves join it (from [[ao-constraint-driven-development]]).
- **New third axis: Correctness** → from pstack [[ps-interrogate]] ("prove each finding with a run") + Osmani mutation probe and false-positive filter ([[ao-code-review-and-quality]]) + [[ao-doubt-driven-development]] "withhold the claim".
- **Add:** severity and pre-existing vs regression labels while keeping per-axis grouping; evidence ladder from [[ps-blast-radius]].
- **Security pass** is not re-implemented → [[Delegated to Built-ins]] (`security-review`); cleanup suggestions → built-in `/simplify`.
- **Install hygiene:** uninstall the `mattpocock-skills` plugin when mstack is installed so two `code-review` descriptions do not compete (human review required: harness config change).

Pipeline role ([[mstack-start]]): default-checked "review" step near the end of [[mstack-flow-feature]] and [[mstack-flow-bug-fix]], placed **after** a commit so the `...HEAD` diff is non-empty.

## Related

- Same pack: [[mp-implement]] · [[mp-implement-spec]] · [[mp-retro]] · [[mp-to-spec]] · [[mp-setup-matt-pocock-skills]] · [[_Matt Pocock]]
- Cluster: [[Cluster - Code Review]]
- Same job elsewhere: [[ao-code-review-and-quality]] · [[ao-command-review]] · [[ao-agent-code-reviewer]] · [[ao-doubt-driven-development]] · [[ps-interrogate]] · [[ps-blast-radius]] · [[ps-show-me-your-work]] · [[ps-agent-comment-sicko]]
- mstack: [[mstack-review-diff]] · [[mstack-interrogate]] · [[mstack-blast-radius]] · [[mstack-constraints]] · [[Delegated to Built-ins]]
