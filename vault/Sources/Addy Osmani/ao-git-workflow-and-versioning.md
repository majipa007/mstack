---
type: source-skill
author: Addy Osmani
pack: osmani
name: git-workflow-and-versioning
source_path: skills/git-workflow-and-versioning/SKILL.md
upstream_commit: e997ac5
lines: 355
phase: shipping-ops
invocation: model
tier: nice
cluster: "[[Cluster - PR and Commit]]"
converges_into: ["[[mstack-commit-and-pr]]", "[[mstack-ship]]", "[[mstack-implement]]", "[[mstack-flow-pause-safely]]", "[[mstack-ref-orchestration]]"]
tags: [skill, pack/osmani, phase/shipping-ops, tier/nice]
updated: 26/11/2026
---

# git-workflow-and-versioning

> Commits as save points, branches as sandboxes, history as documentation; plus SemVer, tags and human-written changelogs.

## What it does

Two jobs in one skill: everyday commit discipline (trunk-based, atomic commits with why-messages, size targets, worktrees for parallel agents, save points, change summaries, pre-commit hygiene) and release management (SemVer with Hyrum's Law, tag as source of truth, changelog).

## When it fires

Model-invoked. Description opens "Use when making any code change" (When to Use: "Always."), then lists committing, branching, splitting a messy tree, PRs, releases, changelogs, "even when the diff is pasted inline and the message seems easy to write from it". Evals: fires on a commit-message request; `gitflow-stays-quiet-on-what-broke`. Fixture `evals/fixtures/git-workflow-and-versioning/.eval/working-tree.patch` tests splitting into atomic commits.

## How it works

1. **Trunk-based:** short branches (1-3 days), flags over long branches.
2. **Commit early, atomically,** `<type>: <description>` explaining why.
3. **Separate concerns:** refactor and feature in different commits, ideally PRs.
4. **Size:** ~100 lines ideal, ~300 acceptable, ~1000 split.
5. **Worktrees** for parallel agents.
6. **Save Point:** test fails → revert to last commit → investigate.
7. **Change summary** after every modification.
8. **Pre-commit hygiene:** review staged diff, filename-only secret scan, tests, lint, types.
9. **Release:** SemVer, tag, changelog entry written with the change.

## Notable ideas

- Change summary with a "THINGS I DIDN'T TOUCH (intentionally):" section; "it shows you exercised scope discipline" (`skills/git-workflow-and-versioning/SKILL.md:200,209`)
- Secret scan that prints names, not values: `git diff --staged -i -G'password|secret|api_key|token' --name-only` (`skills/git-workflow-and-versioning/SKILL.md:220`)
- "When unsure whether a change is breaking, assume it is" (`skills/git-workflow-and-versioning/SKILL.md:284`)
- Changelog timing: "Write the entry in the same change that makes the change, while the impact is fresh" (`:311`)
- Unguarded reset: "`git reset --hard HEAD` takes you back to the last successful state." (`:189`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Agent-specific practice (worktrees, save points, change summaries) plus release engineering | "Always" trigger: fires too often or gets ignored |
| Filename-only secret scan | Mixes commit discipline with release management |
| Size targets and separate-concerns rule | Save Point recommends `git reset --hard HEAD` with no warning about uncommitted or user changes (destructive) |
| Assume-breaking rule for SemVer | npm pre-commit block contradicts Discover the Stack; "Squashing destroys the development narrative" (`:319`) conflicts with squash-merge teams |

## Convergence

**Decision:** split and graft. Commit / split / changelog parts feed [[mstack-commit-and-pr]] (base MP [[mp-pr]] + pstack [[ps-playbook-opening-a-pr]]); release parts go to [[mstack-ship]] (`analysis/06` §5.4, `00-SYNTHESIS.md` §5 row 18).

What goes where:
- **Atomic commits, why-messages, separate concerns, size targets, split-a-messy-tree** → [[mstack-commit-and-pr]] (L1). Its description reuses the "even when the diff is pasted inline" clause with a stays-quiet eval on "what broke".
- **Filename-only secret scan** → [[mstack-commit-and-pr]] pre-commit step (extend the pattern for InCorp_SG: connection strings, Key Vault refs; never print values). Any hit touching production credentials or API keys is **flagged for human review**.
- **Change summary (CHANGES MADE / DIDN'T TOUCH / POTENTIAL CONCERNS)** → end-of-slice reply of [[mstack-implement]] and the PR body section in [[mstack-commit-and-pr]].
- **Changelog entry with the change** → [[mstack-commit-and-pr]] (one home; not duplicated in docs).
- **SemVer, assume-breaking, tag as source of truth** → [[mstack-ship]].
- **Save Point** → [[mstack-flow-pause-safely]], rewritten to `git stash` or a `wip:` commit; never `reset --hard` without explicit user confirmation (destructive; always-pause list in [[mstack-always-on]]).
- **Worktrees for parallel agents** → [[mstack-ref-orchestration]] (used by [[mstack-swarm]] and whole-spec [[mstack-implement]]).
- **Rejected:** the "always" trigger, npm pre-commit block, anti-squash rationalization (merge style is a team preference, not a rule; nearest open question is Q15 PR defaults) → [[Dropped]].

Pipeline role ([[mstack-start]]): every code-change pipeline ends with a checked `commit-and-pr` step; a "release" task adds `ship` (SemVer + tag + changelog review). Each step is ticked in the plan file as it completes.

## Related

- Same pack: [[ao-incremental-implementation]] · [[ao-documentation-and-adrs]] · [[ao-shipping-and-launch]] · [[ao-ci-cd-and-automation]] · [[ao-command-ship]] · [[ao-api-and-interface-design]] · [[_Addy Osmani]]
- Cluster: [[Cluster - PR and Commit]] · see also [[Cluster - Handoff and Resume]]
- Same job elsewhere: [[mp-pr]] · [[mp-git-guardrails-claude-code]] · [[ps-playbook-opening-a-pr]] · [[ps-playbook-pause-safely]] · [[ps-playbook-worktree-cleanup]] · [[ps-playbook-shipping]]
- mstack: [[mstack-commit-and-pr]] · [[mstack-ship]] · [[mstack-flow-pause-safely]] · [[mstack-ref-orchestration]]
