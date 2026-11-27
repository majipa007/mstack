---
type: cluster
name: Code Review
cluster_no: 9
members: ["[[mp-code-review]]", "[[ao-code-review-and-quality]]", "[[ao-command-review]]", "[[ao-agent-code-reviewer]]", "[[ao-doubt-driven-development]]", "[[ao-command-ship]]", "[[ps-interrogate]]", "[[ps-blast-radius]]"]
base: "[[mp-code-review]]"
target: ["[[mstack-review]]", "[[mstack-stress-test]]", "[[mstack-impact-check]]", "[[mstack-release-check]]"]
tags: [cluster, cluster/code-review, phase/review]
updated: 26/11/2026
---

# Cluster - Code Review

> Review a pinned diff in fresh contexts without letting one concern mask another. Matt's two parallel axes are the base; a third run-based Correctness axis is built from pstack's `interrogate` and Osmani's mutation probe and filter.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-code-review]] | 89 lines. Pin `<fixed-point>...HEAD`, two parallel fresh subagents (Standards, Spec), do not merge or rerank |
| Addy Osmani | [[ao-code-review-and-quality]] | 402 lines. One reviewer, five axes, false-positive filter, pre-existing vs regression, severity labels, mutation probe |
| Addy Osmani | [[ao-command-review]] | 17-line command invoking the skill above |
| Addy Osmani | [[ao-agent-code-reviewer]] | 102-line reviewer persona |
| Addy Osmani | [[ao-doubt-driven-development]] | 245 lines. In-flight review of a decision: pass artefact + contract, never the claim; max 3 cycles |
| Addy Osmani | [[ao-command-ship]] | 73 lines. Release fan-out to persona reviewers, with a skip heuristic for small diffs |
| pstack | [[ps-interrogate]] | 31 lines. Adversaries in worktrees; keep only findings proven by a run; do not apply fixes |
| pstack | [[ps-blast-radius]] | 50 lines. Evidence ladder from "You said so" to "reproduced in the running app"; the one fact it is safe because of |

## Side-by-side procedure

| Element | [[mp-code-review]] | [[ao-code-review-and-quality]] | [[ps-interrogate]] | [[ao-doubt-driven-development]] |
|---|---|---|---|---|
| Scope pin | `git diff <fixed-point>...HEAD`; confirm non-empty before spawning | Clean checkout on the reviewed ref | Branch diff from merge base through the working tree | Smallest artefact + contract |
| Structure | Two parallel fresh subagents | One reviewer, five axes | N adversaries | One fresh reviewer, optional cross-model |
| Spec axis | Missing, partial, scope creep, wrong; quote the spec line | One bullet | Intent restated | Contract |
| Smells | 12 Fowler smells, repo overrides | Readability/architecture questions | Excluded (no style, naming, structure) | n/a |
| Filter | None | Check callers, guards, tests; label pre-existing; zero findings is valid | Keep only findings the output shows | Precedence: contract misread > actionable > trade-off > noise |
| Proof | None | Mutation probe | Prove each finding with a run | None |
| Bias control | Fresh context | Optional multi-model | Adversarial brief | Withhold the claim |
| Output | Two headed reports | Critical / Nit / Optional / FYI | Intent, Findings, Dropped | Bounded to 3 cycles |

Quotes:

- "Do **not** merge or rerank findings" (`skills/engineering/code-review/SKILL.md:78`, Matt)
- "Break this change. Prove each finding with a run against the real code" (`skills/interrogate/SKILL.md:19`, pstack)
- "**Pass ARTIFACT + CONTRACT only. Do NOT pass the CLAIM.**" (`skills/doubt-driven-development/SKILL.md:108`, Osmani)

Gaps each has alone: Matt runs nothing and has no run-based correctness axis (his Spec item (c) only catches wrong-looking code by reading). Osmani mixes five axes in one context. pstack discards anything not runnable, so it misses spec drift and standards.

## Best base

[[mp-code-review]] structure: pinned diff, fail fast on an empty diff, parallel fresh subagents, no cross-axis reranking.

## Grafts

| Element | Source | Lands in |
|---|---|---|
| Third subagent **Correctness**: "Break this change. Prove each finding with a run"; no findings is valid | [[ps-interrogate]] | [[mstack-review]] axis 3 |
| Mutation probe (invert one condition, run the suite; a mutation that stays green is a finding) | [[ao-code-review-and-quality]] | Correctness axis |
| False-positive filter (check callers, guards, tests before reporting) | [[ao-code-review-and-quality]] | all three axes |
| Withhold the author's claim; give intent as a contract | [[ao-doubt-driven-development]] | Correctness brief |
| Pre-existing vs regression labels and severity prefixes | [[ao-code-review-and-quality]] | all three axes |
| Clean-checkout check next to the `rev-parse` check | [[ao-code-review-and-quality]] | [[mstack-review]] step 1 |
| Evidence ladder (1 "You said so. Worthless on its own" ... 5 "You reproduced it in the running app") | [[ps-blast-radius]] | quoted in the Correctness brief; deep mode in [[mstack-impact-check]] |
| Five bar-lowering moves (threshold moved, test got easier, checker silenced, work unfinished, exception appeared) | Osmani `constraint-driven-development` (see [[Cluster - Retro]]) | Standards axis |
| Release fan-out with skip heuristic (≤2 files, <50 lines, no auth/payments/data/config) | [[ao-command-ship]] | [[mstack-release-check]] only |
| Security pass on auth/input/secrets/data diffs | Osmani security reference | [[mstack-ref-security]]; trigger delegated to built-in `security-review` ([[Delegated to Built-ins]]) |

## Rejected elements and why

- One reviewer with five axes ([[ao-code-review-and-quality]]): one axis masks another; Matt's separation wins.
- Interrogate as the only review ([[ps-interrogate]]): cannot see spec drift or standards. Kept as a standalone adversarial pass, [[mstack-stress-test]].
- Name `review` or `code-review`: clashes with the built-in `code-review` description and the installed `mattpocock-skills:code-review` (resolution C8). Name is `review-diff`.
- Cross-model reviewer by default ([[ao-doubt-driven-development]]): sending code to another vendor is third-party sharing (PDPA review). Optional, read-only via stdin.
- Fan-out on every review: costly; reserved for release gating in [[mstack-release-check]].

## Converges into

- [[mstack-review]] (L1, model-invoked): three axes, Standards / Spec / Correctness.
- [[mstack-stress-test]], [[mstack-impact-check]] (L2): deep adversarial modes.
- [[mstack-release-check]] (L2): release fan-out + built-in `security-review` + rollback plan.
- Doubt-driven "review the decision before commit" folds into the Correctness brief; standalone use goes to [[Dropped]] unless the user wants an in-flight command.

Initiator role ([[mstack-start]]): supplies `- [ ] Review the diff (review-diff)`, pre-ticked in every code-changing flow, and `- [ ] Adversarial pass (interrogate / blast-radius)` unticked unless the change touches auth, payments, data or config. The checkbox label should state the fixed point it will diff against.

## Open questions

1. Is the description wording enough for [[mstack-review]] to beat built-in `code-review` on "review this diff"? Needs a fires/stays-quiet eval on 2.1.332.
2. Should the Correctness axis always run (token cost of executing tests) or only above a diff size?
3. Keep doubt-driven as its own L2 command for decisions (not diffs)?

## Related

[[Cluster - Implementation]] · [[Cluster - Simplification]] · [[Cluster - PR and Commit]] · [[Cluster - Definition of Done]] · [[Cluster - Retro]] · [[_Matt Pocock]] · [[_pstack]] · [[_Addy Osmani]]
