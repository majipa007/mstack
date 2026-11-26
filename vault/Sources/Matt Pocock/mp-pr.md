---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: pr
source_path: skills/engineering/pr/SKILL.md
upstream_commit: 6f7f783
lines: 170
phase: shipping-ops
invocation: model
tier: must
cluster: "[[Cluster - PR and Commit]]"
converges_into: ["[[mstack-commit-and-pr]]"]
tags: [skill, pack/mattpocock, phase/shipping-ops, tier/must]
updated: 26/11/2026
---

# pr

> A PR-body template built for fast review: a visual Summary, Before/After Evidence, and Merge Danger (one-way vs two-way door plus blast radius).

## What it does

Gives a fixed three-section PR body and a menu of compact visuals (pseudocode, call tree, component tree, shallow file tree, Mermaid sequence, `diff` sketches of trees/stacks/state). Supporting file: `pr/CREDITS.md`, attributing the visual menu to Dex Horthy's `show-me` skill (copied in, not depended on).

## When it fires

Model-invoked, but the description is only "Use when writing a PR body." No trigger phrases, so it likely fires only when a PR is explicitly being written.

## How it works

1. Fill `## Summary` with the smallest view that makes the key point clear.
2. Fill `## Evidence` with Before/After: screenshots (S-tier) or execution output (A-tier), including the exact test that now fails then passes.
3. Fill `## Merge Danger`: **Door** (one-way or two-way) and **Blast Radius** in one word, with optional ramifications.
4. Skip preambles, keep prose brief, use `GLOSSARY.md` vocabulary.

## Notable ideas

- "Pick the smallest view that makes the key point clear." (`skills/engineering/pr/SKILL.md:41`)
- "Screenshots are S-tier" / "Execution-based evidence is A-tier." (`skills/engineering/pr/SKILL.md:162-164`)
- "Changes that involve destructive actions or hard-to-reverse decisions are one-way doors." (`:168`)
- Attribution by copying: `CREDITS.md` explains a hard dependency "would break standalone installs".

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| PR as evidence plus risk, not prose | Weak trigger description |
| Diff-of-a-tree visuals summarise structural change compactly | Does not tell the agent to **produce** evidence (run tests, take screenshots), only where to put it |
| One-way/two-way door is a clear risk vocabulary | No title convention, closing keywords, test plan, or diff gathering; no commit-message guidance |

## Convergence

**Decision:** MUST, **base** for [[mstack-commit-and-pr]] (`00-SYNTHESIS.md` §5 row 18).

What goes where:
- **Template (Summary / Evidence / Merge Danger), evidence tiers, door + blast radius, visual menu** → [[mstack-commit-and-pr]] PR section. Keep the Dex Horthy credit if the visual menu is reused (and record in `THIRD_PARTY_NOTICES.md`).
- **Grafts:** pstack title format, 40-line cap and `## Why` first ([[ps-playbook-opening-a-pr]]); Osmani commit discipline, "DIDN'T TOUCH" list and filename-only secret scan ([[ao-git-workflow-and-versioning]]).
- **Fixes:** rewrite the description with the L1 template ("Use when writing a commit message or PR body, even when ..."); add an explicit "gather the diff and produce the evidence" step; link blast radius wording to [[mstack-blast-radius]]'s evidence ladder.
- **Commit message rule from [[mp-diagnosing-bugs]]**: state the hypothesis that turned out correct.

Pipeline role ([[mstack-start]]): final "commit + PR" step in [[mstack-flow-feature]] and [[mstack-flow-bug-fix]]; draft vs ready is a user preference (open question Q15), surfaced as a checkbox.

## Related

- Same pack: [[mp-implement]] · [[mp-implement-spec]] · [[mp-diagnosing-bugs]] · [[mp-code-review]] · [[_Matt Pocock]]
- Cluster: [[Cluster - PR and Commit]]
- Same job elsewhere: [[ps-playbook-opening-a-pr]] · [[ps-playbook-shipping]] · [[ps-blast-radius]] · [[ao-git-workflow-and-versioning]] · [[ao-command-ship]] · [[ao-shipping-and-launch]]
- mstack: [[mstack-commit-and-pr]] · [[mstack-blast-radius]] · [[mstack-ship]]
