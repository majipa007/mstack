---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: setup-ts-deep-modules
source_path: skills/in-progress/setup-ts-deep-modules/SKILL.md
upstream_commit: 6f7f783
lines: 102
phase: design
invocation: user-only
tier: drop
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[Dropped]]", "[[mstack-principle-prove-it-works]]", "[[mstack-lessons]]"]
tags: [skill, pack/mattpocock, phase/design, tier/drop]
updated: 26/11/2026
---

# setup-ts-deep-modules

> Wire dependency-cruiser into a TS repo so every package is a deep module, reachable only through its root entry-point files, and prove the rules bite.

## What it does

Installs dependency-cruiser and a bundled config (`dependency-cruiser.config.cjs`, 95 lines) enforcing four rules: entry-point boundary, intra-package freedom, tests through entry points, no cycles. Scaffolds an `example/` package and documents the rule with a context pointer in `CLAUDE.md`/`AGENTS.md`. Beta (`in-progress/`). Calls `codebase-design` for vocabulary.

## When it fires

- User only (`disable-model-invocation: true`).

## How it works

Seven steps, each with a **Done when:** line.

1. Detect package manager, packages root, existing config (merge, never overwrite).
2. Install dependency-cruiser.
3. Copy the config; set `PACKAGES_ROOT`.
4. Add `lint:boundaries` to the umbrella check that runs typecheck.
5. Scaffold `example/` (`index.ts`, `lib/impl.ts`, `tests/example.test.ts`).
6. **Prove the rules bite**: pass, plant a deep import and see it fail, revert and pass.
7. Write `<packages-root>/README.md` and a one-line pointer in the agent instructions file.

## Notable ideas

- "a config that doesn't fail on a violation is worthless." (`skills/in-progress/setup-ts-deep-modules/SKILL.md:81`)
- "you have observed a pass, then a fail on the deep import, then a pass again." (`:87`)
- "Entry points, not a barrel" (`:33`)
- Context pointer so an agent discovers the boundary rule "instead of tripping over it" (`:93`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Architecture as a deterministic, agent-readable constraint | TypeScript / dependency-cruiser only |
| Strongest verification step in the shard (pass-fail-pass) | Assumes a flat `packages/` layout; layering left as a stub |
| `Done when:` on every step | Beta |

## Convergence

**Decision: DROP the skill (stack-specific), keep the proof pattern.** Not named in synthesis §4.1; the 03 shard doc says "Generalise it into a 'prove the guard bites' rule". Listed in [[Dropped]].

| Part | Goes into |
|---|---|
| Pass → planted violation fails → pass, as the completion criterion for any guard, lint or hook | [[mstack-principle-prove-it-works]] (one line), [[mstack-lessons]] enforce stage (pairs with PS `correct`: "Prove each new check fails on a real past mistake") |
| Context pointer to a boundary README from `CLAUDE.md`/`AGENTS.md` | [[mstack-setup]] pattern; [[mstack-principle-encode-lessons-in-structure]] |
| Deep-module vocabulary | Already in [[mstack-glossary]] via MP `codebase-design` |
| Stack-specific install | Possible per-stack reference later (gap G9, see [[Gaps]]) |

## Related

- Same pack: [[mp-codebase-design]], [[mp-improve-codebase-architecture]], [[mp-git-guardrails-claude-code]], [[mp-setup-pre-commit]]
- Cluster: [[Cluster - Architecture]]
- Other packs: [[ps-correct]], [[ps-principle-encode-lessons-in-structure]], [[ps-principle-boundary-discipline]], [[ao-constraint-driven-development]], [[ao-api-and-interface-design]]
- Pack overview: [[_Matt Pocock]]
