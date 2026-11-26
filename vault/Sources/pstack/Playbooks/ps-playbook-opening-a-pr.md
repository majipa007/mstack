---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Opening a PR
source_path: skills/poteto-mode/playbooks/opening-a-pr.md
upstream_commit: b1fbf4b
lines: 9
phase: shipping-ops
invocation: by-reference
tier: must
cluster: "[[Cluster - PR and Commit]]"
converges_into: ["[[mstack-commit-and-pr]]"]
tags: [skill, playbook, pack/pstack, phase/shipping-ops, tier/must]
updated: 26/11/2026
---

# Opening a PR

> The terminal step of every other playbook: worktree off trunk, small landable commits, `type(scope): subject` title, a body under 40 lines with fixed headings, opened ready.

## What it does

Standardises the PR. Invoked at the end of every code-changing playbook. Does not start a babysit.

## When it fires

Read by path as the last step of Bug fix, Feature, Refactoring, Perf issue, Hillclimb, Visual parity, Authoring a skill.

## How it works

1. Work from a worktree off trunk; keep unrelated work out.
2. Rebase into small landable commits; run `/deslop` (cursor-team-kit) over the diff.
3. Title `type(scope): subject`, naming a real symbol when one carries the change.
4. Body under 40 lines, headings in order, empty ones dropped: Why, What changed, Scope, Tradeoffs (only rejected alternatives a reviewer would ask about), Blast Radius, Verification.
5. Stack follow-ups by base branch. Open ready (`draft: false`, or `gh pr create` without `--draft`).

## Notable ideas

- Heading order `## Why`, `## What changed`, `## Scope`, `## Tradeoffs`, `## Blast Radius`, `## Verification` (`skills/poteto-mode/playbooks/opening-a-pr.md:7`)
- "a one-minute briefing under 40 lines" (`opening-a-pr.md:7`)
- "Opening a PR does not start a babysit." (`opening-a-pr.md:9`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Short, fixed, reviewer-first body | `/deslop` lives in another plugin |
| Blast Radius heading forces a scope statement | Never-draft is a preference, not a rule (synthesis Q15) |
| Title names a real symbol | Origin CLI branch is irrelevant outside Cursor |

## Convergence

**Decision: MUST as a graft into [[mstack-commit-and-pr]]** (Matt `pr` is the base, synthesis cluster 18).

- Graft: title format, 40-line cap, heading order with Why first, Tradeoffs restricted to rejected alternatives, Blast Radius heading.
- Matt adds evidence tiers and one-way/two-way door; Osmani adds commit discipline, "DIDN'T TOUCH" list and filename-only secret scan.
- `/deslop` replaced by optional [[mstack-unslop]] for prose and built-in `/simplify` for code ([[Delegated to Built-ins]]).
- Draft vs ready left to the user (Q15).

## As an mstack flow

Not a route on its own: it is the **terminal block** the initiator appends to every code-changing flow. Cues if asked directly: "open a PR", "write the PR body".

- [x] Confirm worktree/branch off trunk with no unrelated changes → [[mstack-commit-and-pr]]
- [x] Small landable commits, staged by file (never `git add -A`) → [[mstack-commit-and-pr]]
- [ ] Code cleanup pass → built-in `/simplify` ([[Delegated to Built-ins]])
- [x] Secret / PII scan on the diff (placeholders only) → [[mstack-commit-and-pr]]
- [x] Title `type(scope): subject` → [[mstack-commit-and-pr]]
- [x] Body: Why, What changed, Scope, Tradeoffs, Blast Radius, Verification (≤40 lines) → [[mstack-commit-and-pr]]
- [ ] Blast-radius evidence ladder for risky changes → [[mstack-blast-radius]]
- [ ] Open as draft instead of ready (user preference) → [[mstack-commit-and-pr]]
- [x] Tick the PR step in the plan file → [[mstack-start]]

## Related

- Siblings: [[ps-playbook-babysit]] · [[ps-playbook-shipping]] · [[ps-playbook-feature]] · [[ps-playbook-bug-fix]] · [[_pstack]]
- pstack skills: [[ps-blast-radius]] · [[ps-unslop]] · [[ps-no-comments]]
- Cluster: [[Cluster - PR and Commit]]
- Other packs: [[mp-pr]] · [[ao-git-workflow-and-versioning]] · [[ao-code-review-and-quality]]
