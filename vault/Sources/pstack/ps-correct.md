---
type: source-skill
author: Lauren Tan
pack: pstack
name: correct
source_path: skills/correct/SKILL.md
upstream_commit: b1fbf4b
lines: 32
phase: learning-retro
invocation: user-only
tier: must
cluster: "[[Cluster - Retro]]"
converges_into: ["[[mstack-lessons]]", "[[mstack-principle-encode-lessons-in-structure]]"]
tags: [skill, pack/pstack, phase/learning-retro, tier/must]
updated: 26/11/2026
---

# correct

> Find the mistakes agents keep repeating in a repo and make each one impossible: architecture first, then types, then a lint that names the fix, then tests, docs last.

## What it does

Changes the repo (not the prompt) so the next agent cannot repeat a known mistake, and proves each new guard fails on a real past mistake.

## When it fires

User-only: `/correct`. Meant to be repeated "each time the operator corrects you".

## How it works

1. Model the contributor: an agent that sees only open files, copies the nearest example, takes the shortest path that compiles.
2. Mine recent commits, reverts, review comments, instruction files and workaround comments. Group into classes; a class counts after two occurrences.
3. Fix each class at the highest level that works: architecture, types, lint whose error names the fix, behaviour tests, docs last.
4. For already-common patterns, fail only when a change adds more (ratchet).
5. Fix the most frequent classes now, one commit each. Prove each check fails on a real past mistake. Run the same command locally and in CI.
6. Exceptions sit on the offending line with a reason, an expiry date and human approval.
7. Keep a rule → enforcer table in the agent instruction file; drop a rule once its mistake cannot happen.

## Notable ideas

- Contributor model: "Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles." (`skills/correct/SKILL.md:11`)
- Docs last: "Write docs or agent rules last, only for judgment calls. Nothing fails when an agent skips them." (`skills/correct/SKILL.md:22`)
- Proof on history: "Prove each new check fails on a real past mistake." (`skills/correct/SKILL.md:26`)
- Ratchet: "If the pattern is already common, fail only when a change adds more." (`skills/correct/SKILL.md:20`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Enforcement ladder with docs last | Large blast radius per run |
| Guards proven against real history | Needs a good commit and review history to mine |
| Ratchet for existing debt | Touches CI config, which may need review |
| Rule → enforcer table keeps instruction files honest | Separate command from `reflect` |

## Convergence

**Decision: MUST. Becomes stage two of [[mstack-lessons]]; the ladder also lives in [[mstack-principle-encode-lessons-in-structure]].**

Why: `00-SYNTHESIS.md` §4.2 (MUST: "Turns corrections into structure"), §5 row 15 (one `/retro`, two stages), `analysis/06` §4 C5.

What goes where:

- Contributor model, class threshold (two occurrences), enforcement ladder, ratchet, proof on a real past mistake, exception format, rule → enforcer table → [[mstack-lessons]] stage 2 (enforce and prove).
- Ladder ordering and "docs last" → [[mstack-principle-encode-lessons-in-structure]].
- AO's five bar-lowering moves (from constraint-driven-development) join the same stage as known mistake classes.
- Org policy: adding hooks or editing `~/.claude/settings.json` from a retro needs human review. CI changes that touch production credentials or pipelines are flagged for review before execution.
- Initiator: the retro step at the end of a flow can expand to "enforce" when stage 1 found a repeat.

## Related

- Same pack: [[ps-reflect]] · [[ps-principle-encode-lessons-in-structure]] · [[ps-principle-test-behavior-not-implementation]] · [[ps-principle-build-the-lever]] · [[_pstack]]
- Cluster: [[Cluster - Retro]]
- Same job elsewhere: [[mp-retro]] · [[mp-git-guardrails-claude-code]] · [[ao-constraint-driven-development]] · [[ao-command-constraints]]
