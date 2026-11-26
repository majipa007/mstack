---
type: cluster
name: PR and Commit
cluster_no: 18
members: ["[[mp-pr]]", "[[ps-playbook-opening-a-pr]]", "[[ao-git-workflow-and-versioning]]", "[[ao-code-review-and-quality]]", "[[ps-playbook-shipping]]", "[[mp-setup-pre-commit]]", "[[mp-git-guardrails-claude-code]]"]
base: "[[mp-pr]]"
target: ["[[mstack-commit-and-pr]]", "[[mstack-ship]]", "[[mstack-ref-worker]]"]
tags: [cluster, cluster/pr-and-commit, phase/shipping-ops]
updated: 26/11/2026
---

# Cluster - PR and Commit

> Commit messages and PR bodies that a reviewer can trust in one minute. Matt's `pr` (visual summary, evidence tiers, one-way/two-way door) is the base; pstack adds the title format, heading order and 40-line cap; Osmani adds commit discipline, the "didn't touch" list and a filename-only secret scan.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-pr]] | 170 lines. PR body: smallest visual of the change, before/after evidence by tier, door call + blast radius. Model-invoked |
| pstack | [[ps-playbook-opening-a-pr]] | 9 lines. `type(scope): subject`; `## Why` first; under 40 lines; open ready, not draft |
| Addy Osmani | [[ao-git-workflow-and-versioning]] | 355 lines. Atomic commits, splitting a messy tree, change summary, staged secret scan, versioning |
| Addy Osmani | [[ao-code-review-and-quality]] | Change Descriptions section only (full note in [[Cluster - Code Review]]) |
| pstack | [[ps-playbook-shipping]] | 12 lines. Land a verified stack bottom-up, one PR at a time |
| Matt Pocock | [[mp-setup-pre-commit]] | 91 lines. Husky + lint-staged setup; JS-only |
| Matt Pocock | [[mp-git-guardrails-claude-code]] | 95 lines. PreToolUse hook that blocks dangerous git commands |

pstack's worker contract (`skills/poteto-mode/worker.md:8-9`) repeats the PR title and "ready, never draft" rules for subagents; that file maps to [[mstack-ref-worker]].

## Side by side

| Element | [[mp-pr]] | [[ps-playbook-opening-a-pr]] | [[ao-git-workflow-and-versioning]] |
|---|---|---|---|
| Title | n/a | `type(scope): subject`, real symbol | "Short, imperative, standalone" |
| Body | Summary visual, Evidence, Merge Danger | Why, What changed, Scope, Tradeoffs, Blast Radius, Verification | CHANGES MADE / THINGS I DIDN'T TOUCH / POTENTIAL CONCERNS |
| Length | Not capped | "under 40 lines" | n/a |
| Evidence | Screenshots S-tier, execution A-tier | Logs linked, not pasted | n/a |
| Risk | One-way vs two-way door; blast radius | `## Blast Radius` | Potential concerns |
| Draft | n/a | Ready, never draft | n/a |
| Commits | n/a | Small, landable, rebased | Atomic; stage only touched files; secret scan on staged names |
| Trigger | Model-invoked on writing a PR | Run at end of every playbook | Description includes "even when the diff is pasted inline" |

Quotes:

- "Screenshots are S-tier ... Execution-based evidence is A-tier." (`skills/engineering/pr/SKILL.md:162-164`, Matt)
- "Describe whether it's a one-way or two-way door." (`skills/engineering/pr/SKILL.md:168`, Matt)
- "Body: a one-minute briefing under 40 lines with these `##` headings in order" (`skills/poteto-mode/playbooks/opening-a-pr.md:7`, pstack)
- "The "DIDN'T TOUCH" section is especially important" (`skills/git-workflow-and-versioning/SKILL.md:209`, Osmani)
- `git diff --staged -i -G'password|secret|api_key|token' --name-only` (`skills/git-workflow-and-versioning/SKILL.md:220`, Osmani)

## Best base

[[mp-pr]]: the evidence tiers and the door call are the parts no other pack has, and it is already model-invoked at the right moment. Commit discipline comes from Osmani because neither Matt nor pstack has a commit skill.

## Grafts

| Element | Source | Lands in |
|---|---|---|
| Title `type(scope): subject` | [[ps-playbook-opening-a-pr]] | [[mstack-commit-and-pr]] |
| `## Why` first; heading order; 40-line cap; link logs, don't paste | [[ps-playbook-opening-a-pr]] | [[mstack-commit-and-pr]] PR template |
| "Didn't touch" list under Scope | [[ao-git-workflow-and-versioning]] | [[mstack-commit-and-pr]] |
| Atomic commits; split a messy tree; stage only touched files, never `git add -A` | [[ao-git-workflow-and-versioning]] | [[mstack-commit-and-pr]] commit half |
| Filename-only staged secret scan (prints names, not values) | [[ao-git-workflow-and-versioning]] | [[mstack-commit-and-pr]]; extend pattern for InCorp_SG (connection strings, SAS tokens) and customer PII |
| Description clause "even when the diff is pasted inline and the message seems easy" | [[ao-git-workflow-and-versioning]] | [[mstack-commit-and-pr]] description |
| Doc citations go in the commit/PR, not code comments | [[Cluster - Research]] resolution | [[mstack-commit-and-pr]] |
| Failing-repro commit before fix commit | [[ps-playbook-bug-fix]] | [[mstack-commit-and-pr]] + [[mstack-flow-bug-fix]] |
| Bottom-up landing of a verified stack | [[ps-playbook-shipping]] | [[mstack-ship]] |
| PR rules repeated for subagents | pstack `worker.md` | [[mstack-ref-worker]] |

## Rejected

- Hard-coding "never as a draft": user preference (synthesis Q15).
- Osmani's changelog/semver depth in the default skill: keep as a reference section; most InCorp_SG repos are not versioned libraries.
- [[mp-setup-pre-commit]]: JS-only Husky setup. [[Dropped]].
- [[mp-git-guardrails-claude-code]] as a default: it is a hook and edits harness settings. Optional, offered by [[mstack-setup]] only after **human review** (InCorp_SG).
- Built-in `ship` overlap: mstack names its release command `mstack-ship`, never bare `ship`.

## Converges into

- [[mstack-commit-and-pr]] (L1, model-invoked): fires on commit message, PR body, split commits, even when the diff is pasted. Stays quiet on "what broke" and review requests.
- [[mstack-ship]] (L2): stack landing, release gate.
- [[mstack-ref-worker]] (L3): the subagent copy of the PR rules.

Initiator role ([[mstack-start]]): every code flow ends `- [ ] commit-and-pr` before `- [ ] /retro`. The checklist row shows the chosen defaults (draft or ready, title type) so the user can flip them per task.

## Open questions

1. Q15: draft vs ready by default; title format confirmed as `type(scope): subject`?
2. Azure DevOps Repos PRs (`az repos pr create`) vs GitHub `gh`: which forge does `commit-and-pr` target first? No pack covers Azure DevOps (G2 in [[Gaps]]).
3. Should the commit half and the PR half be one skill (current draft) or two descriptions that fire separately?

## Related

[[Cluster - Code Review]] · [[Cluster - Writing]] · [[Cluster - Implementation]] · [[Cluster - Definition of Done]] · [[_Matt Pocock]] · [[_pstack]] · [[_Addy Osmani]]
