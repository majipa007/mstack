---
type: mstack-target
name: mstack-review
aliases: [review, review-diff, mstack-review-diff]
formerly: mstack-review-diff
layer: L1
status: built
invocation: user-only
sources: ["[[mp-code-review]]", "[[ps-interrogate]]", "[[ps-blast-radius]]", "[[ao-code-review-and-quality]]", "[[ao-doubt-driven-development]]", "[[ao-command-review]]", "[[ao-constraint-driven-development]]"]
cluster: "[[Cluster - Code Review]]"
tags: [mstack, layer/L1, status/built, phase/review]
updated: 27/11/2026
---

> [!note] User-only since 30/11/2026
> Only `start` and `help` are model-invoked, so mstack never takes a request from another skill pack. Run it as `/mstack:review` or as a `start` step.

# mstack-review

> Review a pinned diff along three separate axes in parallel fresh subagents: Standards, Spec and Correctness. Correctness findings must be proven by a run. Report side by side, no reranking.

*Formerly `review-diff`. Origin: Matt Pocock's code-review, pstack's interrogate, pstack's blast-radius, Addy Osmani's code-review-and-quality and others.*

> [!success] Built 27/11/2026
> A close port of [[mp-code-review]], in `skills/review/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

Matt's two axes stop spec gaps hiding behind style findings, but nothing is run. pstack's interrogate runs everything but cannot see spec drift. Osmani adds the filter and labels. Three axes, one report. Named `review-diff` so it never collides with the built-in `code-review` or Osmani's `/review`.

## Fires on / stays quiet on

| Fires on | Stays quiet on |
|---|---|
| "review this diff / PR / branch", "review since X" | A commit message or PR body ([[mstack-commit]]) |
| A diff pasted inline, even when it looks quick | Cleanup only (built-in `/simplify`, [[Delegated to Built-ins]]) |
| End of [[mstack-build]] before the final commit | "what broke" ([[mstack-root-cause-analysis]]) |

**Draft description:** "Review a diff for standards, spec match and correctness. Use when asked to review a diff, PR, branch or changes since a commit, even when the diff is pasted inline and the review looks quick to do. The skill runs three separate reviewers and proves correctness findings with a run, never a single read-through alone." (Osmani's clause took review from 7/27 to 21/27 fires, `AO/evals/README.md:116`.)

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-code-review]] | Pin the fixed point, fail fast on an empty diff, parallel fresh subagents, "Do **not** merge or rerank" |
| Axis | [[ps-interrogate]] | Correctness brief: "Prove each finding with a run"; "Leave out anything you did not run." (`PS/skills/interrogate/SKILL.md:19`); Dropped list |
| Graft | [[ps-blast-radius]] | Evidence ladder ("1. You said so. Worthless on its own" ... "5. You reproduced it in the running app") in the Correctness brief |
| Graft | [[ao-code-review-and-quality]] | Mutation probe; callers/guards/tests filter; pre-existing vs regression labels; severity; clean-checkout check |
| Graft | [[ao-doubt-driven-development]] | "Do NOT pass the CLAIM" (`AO/skills/doubt-driven-development/SKILL.md:108`); doubt-theater flag; 3-cycle cap |
| Merge | [[ao-command-review]] | Its name clashes with the built-in; folded in |
| Graft | [[ao-constraint-driven-development]] | Five bar-lowering moves on the Standards axis |
| Graft | pstack `references/bugbot-triage.md` | fix / dismiss / ask shape for bot comments |

## Steps sketch

1. Pin the fixed point. Confirm it resolves, the diff is non-empty, the checkout is clean and `HEAD` matches the reviewed ref.
2. Spawn three fresh subagents in one turn, each brief starting with the [[mstack-ref-worker]] line:
   - **Standards:** repo standards, smell baseline, bar-lowering moves (threshold moved, test made easier, checker silenced, unfinished work, new exception).
   - **Spec:** quote the spec or ticket line; missing, partial, scope creep, implemented wrong.
   - **Correctness:** gets the intent as a contract, not the author's claim; break it, prove each finding with a run; mutation probe.
3. Filter each finding against callers, guards and tests. Label pre-existing vs regression, and severity.
4. Report the three axes side by side, each with a Dropped list. Zero findings is valid.
5. Report only. Fixes are a separate step, before the final commit.

## Open questions

1. Cost on small diffs: skip heuristic (Osmani `/ship`: ≤2 files, <50 lines, no auth/payments/data/config)?
2. Cross-model second opinion: sending code to a non-Claude model is third-party sharing (**PDPA / compliance review**, Q9).
3. Where do accepted findings go: new steps in the plan file, local markdown ticket files, or inline fixes?

## Related

[[Cluster - Code Review]] · [[mstack-stress-test]] · [[mstack-impact-check]] · [[mstack-quality-bar]] · [[mstack-build]] · [[mstack-release-check]] · [[ao-agent-code-reviewer]] · [[ps-no-comments]] · [[ps-agent-comment-sicko]]
