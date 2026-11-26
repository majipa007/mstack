---
type: source-skill
author: Lauren Tan
pack: pstack
name: no-comments
source_path: skills/no-comments/SKILL.md
upstream_commit: b1fbf4b
lines: 24
phase: review
invocation: user-only
tier: drop
cluster: "[[Cluster - Simplification]]"
converges_into: ["[[Dropped]]", "[[mstack-review-diff]]", "[[mstack-principle-encode-lessons-in-structure]]"]
tags: [skill, pack/pstack, phase/review, tier/drop]
updated: 26/11/2026
---

# no-comments

> Strip comments from a diff before review with the adversarial Comment Sicko subagent, then fix the root causes the comments were apologising for and offer to encode claimed constraints.

## What it does

Treats comments as a symptom detector. Each workaround comment points at code that should be reshaped; each "do not remove" comment is a constraint that should be enforced by a type, runtime check, test or lint instead of prose.

## When it fires

- `disable-model-invocation: true`. `/no-comments`, or the router: "Before review → **no-comments**." (`skills/poteto-mode/SKILL.md:24`)
- `autopilot-full` playbook requires it before the code-ready push (`skills/poteto-mode/playbooks/autopilot-full.md:10`).

## How it works

1. Scope: caller's files, else diff vs base branch (default `main`) including the working tree.
2. Spawn [[ps-agent-comment-sicko]] on the scope.
3. Parent audits the report: reject app-code edits, scope escapes and wrong `MUST KILL` reasons. One rerun; a second rejection fails the pass.
4. Fix trivial flags directly; for anything needing a shape, run `/architect` once, sketch only.
5. Smallest in-scope root-cause fix; never bolt on symptom guards.
6. Constraint comments: offer the cheapest type/runtime/test/lint encoding, wait for approval, then encode and delete.
7. Report deletions, restores, reruns, sketch, fixes, encodings and open work.

## Notable ideas

- "Revert and rerun one rejected report with the failure named. Reject a second, report it open, and fail `/no-comments`." (`skills/no-comments/SKILL.md:20`)
- "Never bolt on symptom guards." (`skills/no-comments/SKILL.md:22`)
- Encode then delete: "Offer the cheapest in-scope type, runtime, test, or CI lint. Wait for interactive approval." (`skills/no-comments/SKILL.md:23`)
- Persona keep-list stance: "A long justification without a proven keep-list exception is a confession." (`agents/comment-sicko.md:28`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Comments as pointers to code that needs reshaping | Extreme stance; many teams want "why" comments |
| "Encode then delete" turns prose constraints into enforced ones | Persona voice is theatre |
| Parent audits child with a one-retry budget | Depends on `/architect`, `/why` and principles outside the skill; step 2 is one dense paragraph |
| | Conflicts with Osmani's "don't remove comments you don't understand" |

## Convergence

**Decision: DROP as a skill; graft two mechanics.** Synthesis drops the comment-sicko persona voice and analysis/03 rates `no-comments` "Opinionated; a review rule is enough". Simplification is delegated ([[Delegated to Built-ins]] `/simplify`).

- Into [[mstack-review-diff]] (Standards axis): a "comment smells" check. A workaround or apology comment in the diff is a finding that names the code to reshape, not a request to delete the comment. Suppressions (`@ts-ignore`, `eslint-disable`) that guard correctness are findings.
- Into [[mstack-principle-encode-lessons-in-structure]]: "a constraint written as a comment should be offered as a type, test or lint, with approval, then the comment removed".
- Default comment rule stays Osmani's: during other work, do not remove comments you don't understand.
- Not kept: the persona, the mandatory pre-review stripping pass, the `/architect` dependency. Listed in [[Dropped]].

## Related

- pstack: [[ps-agent-comment-sicko]], [[ps-architect]], [[ps-why]], [[ps-principle-fix-root-causes]], [[ps-principle-encode-lessons-in-structure]], [[ps-playbook-autopilot-full]]
- Cluster: [[Cluster - Simplification]], [[Cluster - Code Review]]
- Matt Pocock: [[mp-code-review]]
- Addy Osmani: [[ao-code-simplification]], [[ao-command-code-simplify]], [[ao-code-review-and-quality]]
- mstack: [[mstack-review-diff]], [[mstack-principle-encode-lessons-in-structure]], [[Delegated to Built-ins]], [[Dropped]]
