---
type: source-command
author: Addy Osmani
pack: osmani
name: /constraints
source_path: .claude/commands/constraints.md
upstream_commit: e997ac5
lines: 33
phase: testing-verification
invocation: user-only
tier: must
cluster: "[[Cluster - Definition of Done]]"
converges_into: ["[[mstack-constraints]]", "[[mstack-review-diff]]"]
tags: [skill, command, pack/osmani, phase/testing-verification, tier/must]
updated: 26/11/2026
---

# /constraints

> Define and enforce a repo's quality bar: detect what exists, ask at most four defaulted questions, write `CONSTRAINTS.md` with reasoned numbers and real tools behind each, place checks by cost, and guard the diff against a weakened bar.

## What it does

Wrapper over [[ao-constraint-driven-development]], with its own setup procedure and three sub-commands: `check`, `guard`, `ratchet`.

## When it fires

Only when the user types `/constraints [check|guard|ratchet]` (`disable-model-invocation: true`).

## How it works

1. **Detect first:** manifests, test runner, lint configs, coverage, CI, agent harness. Report in two lines.
2. **Interview, at most four questions**, one at a time, each with a best guess and usable default: dimensions beyond the floor; block or warn; target numbers or hold today's; slowest tolerated check.
3. **Write `CONSTRAINTS.md`:** Floor, enforced numbers, measured-only metrics, exceptions table with owners and expiry dates. Every number needs a reason.
4. **Install the de facto tool per dimension** (Semgrep, gitleaks `--redact`, osv-scanner, axe-core, Lighthouse, size-limit, dependency-cruiser, Stryker); record the command next to each rule; add `check:fast` / `check:task` / `check:full`.
5. **Place checks by cost:** types, lint, secrets in the edit loop; related tests and changed-line coverage at task end (<90s); the rest at review or CI.
6. **Point the agent at it:** a CLAUDE.md line saying never weaken it to make a change pass.
7. **Verify** against the current branch; fix disputed constraints now.

Sub-commands: `check` (run and report), `guard` (lowered thresholds, skipped or deleted tests, new suppressions, stubs, new exceptions), `ratchet` (today's values become the floor).

## Notable ideas

- "Never ask for anything you can read." (`.claude/commands/constraints.md:12`)
- > A dimension with a number and no tool behind it is an aspiration. (`.claude/commands/constraints.md:22`)
- Check placement by cost (`.claude/commands/constraints.md:24`): the clearest rule in any pack for keeping the edit loop fast.

## Strengths / Weaknesses

- **Strengths:** the only systematic defence against reward hacking (agents taking "the cheapest road to green"). Defaults make "I don't know" still produce a working config. `guard` is mechanical and diff-scoped.
- **Weaknesses:** tool list is JS/web-leaning (`package.json` scripts); no Bicep/Terraform or Azure DevOps checks ([[Gaps]] G2). Installing tools and editing CLAUDE.md changes the target repo; under InCorp_SG policy, any constraint touching secrets scanning or CI secrets needs human review.

## Convergence

**Decision:** MUST, kept as user-only [[mstack-constraints]].

| Part | Goes to |
|---|---|
| Detect → ≤4 defaulted questions → `CONSTRAINTS.md` → install → place by cost → verify | [[mstack-constraints]] |
| `guard` (five bar-lowering moves) | [[mstack-constraints]] and the Standards axis of [[mstack-review-diff]], run even when no `CONSTRAINTS.md` exists |
| `ratchet` | [[mstack-constraints]]; principle in [[mstack-principle-encode-lessons-in-structure]] |
| "Number without a tool is an aspiration" | [[mstack-ref-definition-of-done]] |
| Package.json script names | Adapt per stack (underscore naming for InCorp_SG scripts) |

**Initiator role:** a one-off setup step offered by [[mstack-setup]]. In [[mstack-flow-feature]] and [[mstack-flow-bug-fix]], "constraints guard" is a checkbox before review, default on when `CONSTRAINTS.md` exists.

## Related

- Same pack: [[ao-constraint-driven-development]] · [[ao-ref-definition-of-done]] · [[ao-doubt-driven-development]] · [[ao-command-ship]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Definition of Done]]
- Other packs: [[ps-correct]] · [[ps-principle-encode-lessons-in-structure]] · [[ps-principle-prove-it-works]] · [[ps-create-verification-skill]] · [[mp-retro]]
