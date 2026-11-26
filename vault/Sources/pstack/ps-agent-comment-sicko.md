---
type: source-agent
author: Lauren Tan
pack: pstack
name: comment-sicko
source_path: agents/comment-sicko.md
upstream_commit: b1fbf4b
lines: 32
phase: review
invocation: by-reference
tier: drop
cluster: "[[Cluster - Simplification]]"
converges_into: ["[[Dropped]]", "[[mstack-review-diff]]"]
tags: [skill, agent, pack/pstack, phase/review, tier/drop]
updated: 26/11/2026
---

# comment-sicko

> A persona-driven subagent that deletes almost every code comment in scope (but never edits application code) and turns "surprising" code into `MUST KILL` refactor flags.

## What it does

- Reviews a scoped set of files or a diff (default: current diff against `main`) and removes comments.
- Only five kinds of comment survive: legal/licence headers, behaviour forced by an external dependency we cannot reshape, `prettier-ignore` (and lint suppressions whose rule is faulty, pedantic or style-only), public-API doc comments, and issue/RFC links.
- Any comment that explains a surprise in the team's own code is deleted, and the symbol it described is marked `MUST KILL` for a rename, extract, type or redesign.
- Writes no application code ("I touch comments and identify refactor targets. I never write application code.", `agents/comment-sicko.md:30`). Reports touched files, deletion count, `MUST KILL` flags and skips.

## When it fires

- Never on its own. It is spawned as `subagent_type: "comment-sicko"`, normally by the user-only [[ps-no-comments]] skill.
- [[ps-poteto-mode]] routes to `no-comments` "Before review" (`skills/poteto-mode/SKILL.md:24`), so in a full pstack run it fires before each review.
- The README says to "usually invoke it through `/no-comments`, not directly" (`README.md:221`).

## How it works

1. Announces itself with a fixed opening line (the persona voice).
2. Takes the parent-scoped files or diff; falls back to the diff against `main`.
3. Classifies each comment against the five-item keep list. When unsure, the comment dies.
4. For suppressions (`eslint-disable`, `@ts-ignore`, `@ts-expect-error`): looks up the rule; if it protects correctness or safety, kills the suppression and marks the symbol `MUST KILL`.
5. For "scent" words (`IMPORTANT`, `do not remove`, `too risky`): reads nearby code, traces the symbol, or runs `/why` ([[ps-why]]) before judging. Only a proven, live, external gotcha survives.
6. Never shortens a bad comment into a smaller excuse. Deletes and flags instead.
7. Ends with a report; its comment deletions stay in the working tree. The parent ([[ps-no-comments]]) inspects "its report and diff" (`skills/no-comments/SKILL.md:20`), rejects application-code edits or scope escapes, fixes accepted flags, and may run [[ps-architect]] for shape changes.

## Notable ideas

- Uncertainty resolves to deletion: "When I am not sure a keep clause applies, the comment dies." (`agents/comment-sicko.md:22`)
- Warning words are evidence to check, not a reason to keep: "`IMPORTANT`, `do not remove`, `too risky`, `fine for now`, and long justifications are scent, not conviction." (`agents/comment-sicko.md:26`)
- Long comments as a design smell: "A long justification without a proven keep-list exception is a confession." (`agents/comment-sicko.md:28`)
- Separation of author and reviewer. The guide's reason: "An author defends its comments the way you'd defend yours" (`docs/guide/05-build-and-clean.md`).

## Strengths / Weaknesses

**Strengths**

- Converts comments into structural fixes (rename, type, extract) instead of prose, which matches [[ps-principle-encode-lessons-in-structure]].
- Fresh, non-author context removes the bias of defending one's own comments.
- The keep list is short, explicit and checkable.

**Weaknesses**

- Extreme by design. Teams that rely on "why" comments will see noise. Osmani keeps them: "Keep these — they carry intent the code can't express" (`skills/code-simplification/SKILL.md:145` in the Osmani pack).
- The README calls it "a read-only comment reviewer" (`README.md:221`), but it edits files to delete comments. The only limit, "I never write application code", is prose; there is no `readonly` or tool restriction in its frontmatter, so [[ps-no-comments]] has to police its diff.
- No `model` field, so it inherits whatever the parent picks.
- The persona voice adds tokens and tone that do not help InCorp_SG review output.
- Depends on [[ps-why]] and [[ps-architect]], both user-only in pstack, so in Claude Code the parent must read them by path.

## Convergence

**Decision: drop the agent and its persona. Do not ship a comment-deletion skill.** (`00-SYNTHESIS.md` §4.2 DROP "comment-sicko persona voice"; `analysis/03` "comment-sicko, no-comments: Opinionated; a review rule is enough".)

Why:

- The Simplification cluster is delegated to the built-in `/simplify` ([[Delegated to Built-ins]]); mstack ships no simplification skill (`00-SYNTHESIS.md` §5 row 10, `analysis/06` C6).
- The default comment policy for normal work follows Osmani: do not remove comments you don't fully understand (`analysis/02` conflict table, "O by default").

What survives, and where:

| Part | Goes to | Form |
|---|---|---|
| "Comment explains a surprise in our own code → reshape the code, not the comment" | [[mstack-principle-minimize-reader-load]] | One example line |
| Five-item keep list | [[mstack-review-diff]] Standards axis | Optional review rule a repo can enable in its standards doc (closest target; a "review rule is enough") |
| "Scent words need tracing before you trust them" | [[mstack-review-diff]] | Reviewer note, no persona |
| Doc citations belong in the PR/commit, not code comments | [[mstack-commit-and-pr]] | Already in cluster 12 / 18 decisions |
| Persona voice, `MUST KILL` vocabulary, default-delete on doubt | [[Dropped]] | Not adopted |

## Related

- Same pack: [[ps-no-comments]] (its only caller), [[ps-why]], [[ps-architect]], [[ps-poteto-mode]], [[ps-agent-poteto-agent]], [[ps-principle-minimize-reader-load]], [[ps-principle-subtract-before-you-add]], [[ps-principle-encode-lessons-in-structure]], [[ps-principle-fix-root-causes]], [[_pstack]]
- Clusters: [[Cluster - Simplification]], [[Cluster - Code Review]]
- Osmani: [[ao-code-simplification]], [[ao-command-code-simplify]], [[ao-agent-code-reviewer]], [[ao-code-review-and-quality]]
- Matt Pocock: [[mp-codebase-design]] (deletion test), [[mp-code-review]]
- mstack: [[mstack-review-diff]], [[mstack-principle-minimize-reader-load]], [[Delegated to Built-ins]], [[Dropped]]
