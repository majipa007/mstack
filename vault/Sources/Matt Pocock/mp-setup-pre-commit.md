---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: setup-pre-commit
source_path: skills/misc/setup-pre-commit/SKILL.md
upstream_commit: 6f7f783
lines: 91
phase: shipping-ops
invocation: model
tier: drop
converges_into: ["[[Dropped]]"]
tags: [skill, pack/mattpocock, phase/shipping-ops, tier/drop]
updated: 26/11/2026
---

# setup-pre-commit

> Add Husky + lint-staged (Prettier) + typecheck + test pre-commit hooks to a JS/TS repo.

## What it does

A setup recipe for commit-time checks in JS/TS repos, ending with a commit that runs the new hooks as a smoke test.

## When it fires

- Model-invoked: "Use when user wants to add pre-commit hooks, set up Husky, configure lint-staged, or add commit-time formatting/typechecking/testing."

## How it works

1. Detect the package manager from the lockfile.
2. Install `husky lint-staged prettier` as dev dependencies; run `npx husky init`.
3. Write `.husky/pre-commit` (`lint-staged`, `typecheck`, `test`), omitting scripts the repo lacks.
4. Write `.lintstagedrc`; write `.prettierrc` only if no config exists.
5. Run the verify checklist.
6. Commit; the commit runs the new hooks.

## Notable ideas

- "If repo has no `typecheck` or `test` script in package.json, omit those lines and tell the user." (`skills/misc/setup-pre-commit/SKILL.md:47`)
- "This will run through the new pre-commit hooks: a good smoke test that everything works." (`:85`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Small, idempotent-minded (writes Prettier config only if missing) | JS-only; no `pre-commit` framework or Python branch |
| End-to-end proof via a real commit | Commits on its own, against "commit only when asked" rules |
| | Full test suite on every commit can be slow |

## Convergence

**Decision: DROP as-is** (synthesis §4.1: "JS-only"). Listed in [[Dropped]].

If revived, it would be an opt-in step inside [[mstack-setup]], language-agnostic (detect stack, offer the `pre-commit` framework for non-JS repos) and without the auto-commit. The "real run as smoke test" idea is already covered by [[mstack-principle-prove-it-works]].

## Related

- Same pack: [[mp-git-guardrails-claude-code]], [[mp-setup-ts-deep-modules]], [[mp-setup-matt-pocock-skills]]
- Other packs: [[ao-ci-cd-and-automation]], [[ao-git-workflow-and-versioning]], [[ps-correct]]
- Pack overview: [[_Matt Pocock]]
