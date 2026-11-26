---
type: source-command
author: Addy Osmani
pack: osmani
name: /code-simplify
source_path: .claude/commands/code-simplify.md
upstream_commit: e997ac5
lines: 23
phase: review
invocation: user-only
tier: drop
cluster: "[[Cluster - Simplification]]"
converges_into: ["[[Delegated to Built-ins]]"]
tags: [skill, command, pack/osmani, phase/review, tier/drop]
updated: 26/11/2026
---

# /code-simplify

> User-only behaviour-preserving cleanup of recent changes: read conventions, understand callers and tests, simplify one step at a time, revert any step that breaks a test.

## What it does

Thin wrapper over [[ao-code-simplification]]. Scope defaults to recently changed code. Ends by suggesting a review with [[ao-code-review-and-quality]].

## When it fires

Only when the user types `/code-simplify` (`disable-model-invocation: true`). The name does not clash with Claude Code's built-in `/simplify` (upstream gives no stated reason for the name).

## How it works

1. Read CLAUDE.md and project conventions.
2. Identify the target: recent changes unless told otherwise.
3. Understand purpose, callers, edge cases and test coverage before touching anything.
4. Scan for: deep nesting, long functions, nested ternaries, generic names, duplicated logic, dead code (remove only after confirming).
5. Apply each simplification incrementally, running tests after each.
6. Verify tests, build and a clean diff.

## Notable ideas

- Revert on red: "If tests fail after a simplification, revert that change and reconsider." (`.claude/commands/code-simplify.md:23`)
- Understand before touching (`.claude/commands/code-simplify.md:12`), the command-level form of Chesterton's Fence from the skill.
- The skill behind it was the clearest eval win: "Simplify this function…" with pasted code fired 0/9 before the description clause and 8/9 after (`evals/README.md:120`).

## Strengths / Weaknesses

- **Strengths:** small and safe; per-step test runs and revert-on-red are good defaults.
- **Weaknesses:** the smell list is generic and largely what the base model already does. Duplicates the built-in `/simplify`, which sits in the same skill list and competes on description routing.

## Convergence

**Decision:** [[Delegated to Built-ins]]. No mstack simplify skill or command (cluster resolution C6).

| Part | Goes to |
|---|---|
| The command and its smell list | Built-in `/simplify` ([[Delegated to Built-ins]]) |
| "Understand callers and tests first"; "don't remove what you don't understand" | [[mstack-principle-subtract-first]] |
| Reader-load framing | [[mstack-principle-minimize-reader-load]] |
| Revert on red, one change at a time | Already in [[mstack-principle-sequence-verifiable-units]] |

**Initiator role:** "simplify" can appear as an optional checkbox after implementation in [[mstack-flow-feature]], wired to the built-in `/simplify`, default off.

## Related

- Same pack: [[ao-code-simplification]] · [[ao-code-review-and-quality]] · [[ao-command-review]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Simplification]]
- Other packs: [[ps-principle-subtract-before-you-add]] · [[ps-principle-minimize-reader-load]] · [[ps-principle-laziness-protocol]] · [[mp-codebase-design]] · [[mp-improve-codebase-architecture]]
