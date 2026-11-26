---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: scaffold-exercises
source_path: skills/misc/scaffold-exercises/SKILL.md
upstream_commit: 6f7f783
lines: 106
phase: domain-specific
invocation: model
tier: drop
converges_into: ["[[Dropped]]"]
tags: [skill, pack/mattpocock, phase/domain-specific, tier/drop]
updated: 26/11/2026
---

# scaffold-exercises

> Create course exercise folders (`XX-section/XX.YY-exercise/{problem,solution,explainer}`) that pass the AI Hero course linter.

## What it does

Turns a course plan into directories and stub readmes that pass `pnpm ai-hero-cli internal lint`, then commits.

## When it fires

- Model-invoked: "Use when user wants to scaffold exercises, create exercise stubs, or set up a new course section."

## How it works

1. Parse the plan into sections, exercises and variants.
2. `mkdir -p` each path.
3. Write a stub `readme.md` per variant folder.
4. Run the linter; fix until it passes.
5. Use `git mv` for renumbering; re-run lint after moves.

## Notable ideas

- The skill caches the linter's rules ("No `.gitkeep` files", "No broken links in readmes") so first output passes, and still uses the linter as the loop exit.
- "Use `git mv` (not `mv`) to rename directories - preserves git history" (`skills/misc/scaffold-exercises/SKILL.md:69`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| "Run until the linter passes" loop | Fully tied to Matt's course tooling |
| | Restating the linter's rules is a **cache** that `writing-for-agents` itself warns can go stale |

## Convergence

**Decision: DROP** (synthesis §4.1). Listed in [[Dropped]]. The "deterministic tool as loop exit" idea is already covered by [[mstack-principle-prove-it-works]].

## Related

- Same pack: [[mp-writing-for-agents]], [[mp-migrate-to-shoehorn]]
- Other packs: [[ps-principle-prove-it-works]], [[ao-incremental-implementation]]
- Pack overview: [[_Matt Pocock]]
