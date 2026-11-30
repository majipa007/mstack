---
type: mstack-target
name: mstack-commit
aliases: [commit, commit-and-pr, mstack-commit-and-pr]
formerly: mstack-commit-and-pr
layer: L1
status: built
invocation: user-only
sources: ["[[mp-pr]]", "[[ps-playbook-opening-a-pr]]", "[[ao-git-workflow-and-versioning]]"]
cluster: "[[Cluster - PR and Commit]]"
tags: [mstack, layer/L1, status/built, phase/shipping-ops]
updated: 27/11/2026
---

> [!note] User-only since 30/11/2026
> Only `start` and `help` are model-invoked, so mstack never takes a request from another skill pack. Run it as `/mstack:commit` or as a `start` step.

# mstack-commit

> Atomic commits that stage only touched files, a `type(scope): subject` title, and a PR body under 40 lines that opens with Why, carries evidence by tier, and says what was not touched.

*Formerly `commit-and-pr`. Origin: Matt Pocock's pr, pstack's playbook opening-a-pr, Addy Osmani's git-workflow-and-versioning.*

> [!success] Built 27/11/2026
> A close port of [[ao-git-workflow-and-versioning]] (commits) and [[mp-pr]] (PR body), in `skills/commit/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

The last step of nearly every [[mstack-start]] pipeline. Matt brings evidence tiers and merge danger, pstack the format and length cap, Osmani the commit discipline.

## Fires on / stays quiet on

| Fires on | Stays quiet on |
|---|---|
| "write a commit message", "commit this" | "what broke" |
| "write the PR body", "open a PR" | Reviewing a diff ([[mstack-review]]) |
| "split this into commits" | Release gating ([[mstack-release-check]]) |

**Draft description:** "Write commits and pull request bodies. Use when committing, splitting commits, or writing a PR title or body, even when the change is small and the message looks obvious. The skill stages only the files it touched and states evidence and what was not touched, never runs git add -A."

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-pr]] | Visual summary menu; evidence tiers ("Screenshots are S-tier ... Execution-based evidence is A-tier"); merge danger as one-way/two-way door + blast radius. Keep the credit to Dex Horthy's `show-me` (`MP/skills/engineering/pr/CREDITS.md`) |
| Graft | [[ps-playbook-opening-a-pr]] | Title `type(scope): subject`; body ≤40 lines; `## Why` first; Scope, Tradeoffs, Blast Radius, Verification |
| Graft | [[ao-git-workflow-and-versioning]] | One logical change per commit; never `git add -A` blindly; "THINGS I DIDN'T TOUCH"; filename-only secret scan |

## Steps sketch

1. Inspect the working tree. Stage only files this task touched.
2. Scan staged files for secrets and customer PII; report filenames only, never the matched text.
3. Split into atomic commits (failing repro before fix, per [[mstack-root-cause-analysis]]).
4. Commit message: `type(scope): subject`, body says why. Attribution lines per the harness.
5. PR body (≤40 lines): Why · What changed · Scope (incl. Didn't touch) · Evidence (tiered) · Merge danger · Verification.
6. Draft vs ready per your preference (Q15).
7. Pushing to a shared branch or opening the PR is an external action: follow the L0 pause list.

## Open questions

1. Q15: draft vs ready-for-review by default; enforce `type(scope)`?
2. Overlap with built-in `ship` and `steward` for PR watching ([[Convergence Map]] note 4).
3. Azure DevOps PRs (`az repos pr create`) as well as GitHub?

## Related

[[Cluster - PR and Commit]] · [[mstack-release-check]] · [[mstack-review]] · [[mstack-ref-definition-of-done]] · [[mstack-humanize]] · [[ps-playbook-shipping]]
