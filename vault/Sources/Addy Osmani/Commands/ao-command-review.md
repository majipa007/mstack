---
type: source-command
author: Addy Osmani
pack: osmani
name: /review
source_path: .claude/commands/review.md
upstream_commit: e997ac5
lines: 17
phase: review
invocation: user-only
tier: nice
cluster: "[[Cluster - Code Review]]"
converges_into: ["[[mstack-review-diff]]"]
tags: [skill, command, pack/osmani, phase/review, tier/nice]
updated: 26/11/2026
---

# /review

> User-only five-axis review of staged or recent changes, with severity labels and file:line references, run in the main session rather than as a persona.

## What it does

Thin wrapper over [[ao-code-review-and-quality]]. Unlike [[ao-command-ship]], the command body does **not** spawn the [[ao-agent-code-reviewer]] persona; the skill runs in the main session. Note the doc/implementation mismatch: `references/orchestration-patterns.md:30-40` describes `/review` as a single-persona command (`/review → code-reviewer`), but `.claude/commands/review.md` only invokes the skill.

## When it fires

Only when the user types it (`disable-model-invocation: true`). It collides with Claude Code's built-in `/review`, so users must type `/agent-skills:review` (`README.md:39`).

## How it works

1. **Correctness:** matches the spec, edge cases, adequate tests.
2. **Readability:** names, straightforward logic, organisation.
3. **Architecture:** existing patterns, boundaries, abstraction level.
4. **Security:** input, secrets, auth (defers to [[ao-security-and-hardening]]).
5. **Performance:** N+1, unbounded operations (defers to [[ao-performance-optimization]]).
6. Categorise as Critical / Required / Optional / Nit, with file:line references and fixes.

## Notable ideas

- Severity vocabulary: "Categorize findings as Critical, Required, Optional, or Nit." (`.claude/commands/review.md:16`)
- The underlying skill's description carries the measured clause "even when the diff is pasted inline and the review looks quick to do from reading it" (`skills/code-review-and-quality/SKILL.md:3`). The "pasted inline" part took four review phrasings from 7/27 to 21/27 fires; the "looks quick" extension took the plainest phrasing from 3/12 to 12/12 (`evals/README.md:116`, `:128`).

## Strengths / Weaknesses

- **Strengths:** a usable taxonomy; file:line discipline; delegates domain depth to specialist skills.
- **Weaknesses:** the command omits the skill's best parts (mutation probe, false-positive filter, pre-existing vs regression labels). One reviewer covers five axes in one context, so spec gaps can hide behind style findings (Matt's two-axis split addresses this). Name collides with a built-in.

## Convergence

**Decision:** command not kept; [[mstack-review-diff]] replaces it.

| Part | Goes to |
|---|---|
| Severity labels + file:line + fix per finding | [[mstack-review-diff]] output contract |
| Correctness axis | Third sub-agent in [[mstack-review-diff]], grafted with pstack run-proof ([[ps-interrogate]]) |
| Readability / architecture axes | Standards axis of [[mstack-review-diff]] (from [[mp-code-review]]) |
| Security axis | [[mstack-ref-security]] pointer; trigger moment handled by built-in `security-review` ([[Delegated to Built-ins]]) |
| Performance axis | Pointer to [[mstack-measure]] when a number is claimed |
| Name `/review` | [[Dropped]]: mstack uses `review-diff` to avoid built-in collision |

**Initiator role:** "review" is a near-always-on checkbox in feature and bug-fix flows. The initiator can default it off only under a skip rule like `/ship`'s (≤2 files, <50 lines, no auth/payments/data/config).

## Related

- Same pack: [[ao-code-review-and-quality]] · [[ao-agent-code-reviewer]] · [[ao-doubt-driven-development]] · [[ao-security-and-hardening]] · [[ao-command-ship]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Code Review]]
- Other packs: [[mp-code-review]] · [[ps-interrogate]] · [[ps-blast-radius]] · [[ps-show-me-your-work]]
