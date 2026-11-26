---
type: source-skill
author: Addy Osmani
pack: osmani
name: code-simplification
source_path: skills/code-simplification/SKILL.md
upstream_commit: e997ac5
lines: 331
phase: review
invocation: model
tier: drop
cluster: "[[Cluster - Simplification]]"
converges_into: ["[[Delegated to Built-ins]]", "[[mstack-principle-subtract-first]]", "[[mstack-principle-minimize-reader-load]]"]
tags: [skill, pack/osmani, phase/review, tier/drop]
updated: 26/11/2026
---

# code-simplification

> Behaviour-preserving readability refactor: Chesterton's Fence first, signal tables with thresholds, one change at a time, Rule of 500.

## What it does

Reduces complexity in working code without changing behaviour. The bar: "Would a new team member understand this faster than the original?" It credits its origin openly as an adaptation of the Claude Code Simplifier plugin, made model-agnostic.

## When it fires

Model-invoked. Fires on refactoring for clarity, accumulated complexity, "simplify, clean up, or reduce the nesting of a function or module that already works, even when the code is pasted inline". When NOT: already clean, not yet understood, performance-critical, about to be rewritten. Evals: fires on a pasted function; `simplify-stays-quiet-on-make-it-fast` (owned by performance-optimization).

## How it works

1. **Five principles:** preserve behaviour exactly (4 ask-before questions), follow project conventions (read CLAUDE.md), clarity over cleverness, keep balance (over-simplifying is a failure), scope to what changed.
2. **Chesterton's Fence:** answer six questions, including `git blame`, before removing anything.
3. **Scan signal tables:** structural, naming, redundancy.
4. **Apply one change at a time**, test each, revert on failure.
5. **Compare before and after** as a whole.
6. **Rule of 500:** past 500 lines, use codemods / AST transforms instead of hand edits.

## Notable ideas

- Provenance: "Inspired by the Claude Code Simplifier plugin ... Adapted here as a model-agnostic, process-driven skill" (`skills/code-simplification/SKILL.md:8`)
- Mechanical behaviour-change detector: "Simplification that requires modifying tests to pass (you likely changed behavior)" (`skills/code-simplification/SKILL.md:311`)
- "If a refactoring would touch more than 500 lines, invest in automation (codemods, sed scripts, AST transforms)" (`skills/code-simplification/SKILL.md:171`)
- Thresholds: "Deep nesting (3+ levels)", "Long functions (50+ lines)", duplicated logic "Same 5+ lines" (`:131-151`)
- Judgement calls stay with the human: "flag it, don't auto-refactor." (`:294`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Chesterton's Fence as a required first step | Overlaps the built-in `/simplify` and [[ao-code-review-and-quality]]; itself adapted from the separate code-simplifier plugin agent (`:8`) |
| Over-simplification guardrails | Partly trivial language examples; removing `async`/`await` changes stack traces, an unmentioned behaviour change |
| Tests-must-not-change red flag | Line-level only: no deep-module or interface view (MP [[mp-codebase-design]] covers that) |
| Good When-NOT list | Fires on a moment the harness already owns |

## Convergence

**Decision:** delegate. No mstack simplification skill; the built-in `/simplify` covers the trigger moment ([[Delegated to Built-ins]], `analysis/06` C6, `00-SYNTHESIS.md` §5 row 10).

What goes where:
- **The skill as a whole** → [[Delegated to Built-ins]] (`/simplify`).
- **Chesterton's Fence (six questions incl. `git blame`) + "don't remove comments you don't understand"** (the latter is Rule 0.5 of [[ao-incremental-implementation]], kept per `00-SYNTHESIS.md` §5 row 10) → [[mstack-principle-subtract-first]] (understand why before removing) and the scope line in [[mstack-always-on]].
- **"New team member faster?" bar and clarity over cleverness** → [[mstack-principle-minimize-reader-load]] (pstack's 30-second test is the base).
- **"Tests had to change → behaviour changed" red flag** → [[mstack-principle-test-behavior]] and the Standards axis of [[mstack-review-diff]].
- **Rule of 500 (codemods past 500 lines)** → [[mstack-tickets]] wide-refactor note, alongside expand-contract from [[ao-deprecation-and-migration]].
- **Signal tables and language examples** → [[Dropped]] (the base model and `/simplify` already do this).

Pipeline role ([[mstack-start]]): for a "refactor / cleanup" task the initiator proposes the built-in `/simplify` as a step after green tests, not an mstack skill; it stays unchecked on bug fixes.

## Related

- Same pack: [[ao-code-review-and-quality]] · [[ao-command-code-simplify]] · [[ao-incremental-implementation]] · [[ao-performance-optimization]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Simplification]]
- Same job elsewhere: [[ps-principle-minimize-reader-load]] · [[ps-principle-subtract-before-you-add]] · [[ps-principle-laziness-protocol]] · [[ps-no-comments]] · [[ps-playbook-refactoring]] · [[mp-codebase-design]] · [[mp-improve-codebase-architecture]]
- mstack: [[Delegated to Built-ins]] · [[mstack-principle-subtract-first]] · [[mstack-principle-minimize-reader-load]]
