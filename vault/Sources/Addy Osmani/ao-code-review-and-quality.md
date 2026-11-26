---
type: source-skill
author: Addy Osmani
pack: osmani
name: code-review-and-quality
source_path: skills/code-review-and-quality/SKILL.md
upstream_commit: e997ac5
lines: 402
phase: review
invocation: model
tier: nice
cluster: "[[Cluster - Code Review]]"
converges_into: ["[[mstack-review-diff]]", "[[mstack-principle-minimize-reader-load]]"]
tags: [skill, pack/osmani, phase/review, tier/nice]
updated: 26/11/2026
---

# code-review-and-quality

> Five-axis code review (correctness, readability, architecture, security, performance) with severity labels, a mutation probe on tests and a false-positive filter.

## What it does

Reviews a diff or PR across five axes and returns severity-labelled findings plus a verdict. The approval bar: approve when the change "definitely improves overall code health, even if it isn't perfect" (`:12`). Shared security and performance checklists sit in `references/shared/` (byte copies of the top-level `references/`).

## When it fires

Model-invoked from its description. The last clause targets the "I'll just read it inline" shortcut:

> "Use when asked to review a diff or a pull request, even when the diff is pasted inline and the review looks quick to do from reading it." (`skills/code-review-and-quality/SKILL.md:3`)

Also reached through `/review` (main session, no persona) and indirectly through the `/ship` fan-out via [[ao-agent-code-reviewer]].

## How it works

1. **Understand the context**: read the spec or task before the code.
2. **Review the tests first**, and check them by mutation: invert one condition, run the suite, restore the file. A mutation that stays green is a finding.
3. **Review the implementation** file by file across the five axes.
4. **Categorise findings**: verify each against callers, guards and tests first; drop what they rule out; label pre-existing defects separately from regressions. Prefix with `Critical:`, (none = Required), `Nit:`, `Optional:`/`Consider:`, `FYI`.
5. **Verify the verification**: check the author's evidence; before running anything, confirm a clean checkout on the reviewed ref.

## Notable ideas

- Mutation probe: "Invert one condition the change adds (drop a negation, swap `&&` for `||`), run the suite, then restore the file from a copy." (`skills/code-review-and-quality/SKILL.md:164`)
- False-positive filter: "Before reporting a finding, check it against the callers, guards and tests that reach the changed code, and drop it if they rule it out." (`:181`)
- "Zero findings is a valid result; do not invent one." (`:181`)
- Clean checkout before probing: "`git status --short` is empty and `git rev-parse HEAD` matches the PR head" (`:209`)
- Complexity relocated vs reduced: "Count the concepts a reader must hold to follow the change." (`:60`)
- Structural remedies name the move, e.g. "Delete a pass-through wrapper that adds indirection without clarifying the API." (`:98`)
- Lead with leverage (`:195`); anti-sycophancy: "Sycophancy is a failure mode in reviews." (`:282`)
- Change sizing: ~100 lines good, ~300 acceptable, ~1000 split; dependency discipline (changelog, one dependency per change, lockfile diff); dead code listed and deleted only after asking.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Mutation probe and false-positive filter are the same moves strong agentic review tools use | 402 lines; mixes human-team process (one-business-day SLA, disagreement handling) with agent instructions |
| Pre-existing vs regression split keeps reviews honest | No distinct Spec axis; spec conformance folded into Correctness |
| Description clause measurably lifted firing (7/27 to 21/27 in AO evals, per synthesis) | Severity vocabulary drifts from [[ao-agent-code-reviewer]] (no FYI there) |
| "Zero findings is valid" counters invented findings | "Multi-Model Review Pattern" is aspirational, no mechanism |

## Convergence

**Decision: NICE, grafted into [[mstack-review-diff]].** Base structure comes from [[mp-code-review]] (Standards and Spec as separate sub-agents). This skill supplies the third **Correctness** axis material alongside [[ps-interrogate]] run-proof.

| Part | Goes into |
|---|---|
| Mutation probe on tests | [[mstack-review-diff]] Correctness sub-agent |
| False-positive filter, "zero findings is valid", pre-existing vs regression labels | [[mstack-review-diff]] reporting rules |
| Severity prefixes (Critical / Required / Nit / Optional / FYI) | [[mstack-review-diff]] output format (one vocabulary, fixes the persona drift) |
| Clean-checkout check before running probes | [[mstack-review-diff]] step 0 |
| Description clause "even when the diff is pasted inline" | [[mstack-review-diff]] description (re-measure on CLI 2.1.332) |
| "Count the concepts" / complexity relocated | [[mstack-principle-minimize-reader-load]] |
| Structural remedies list | [[mstack-review-diff]] Standards axis (short list) |
| Dependency-upgrade discipline | Seed for the standalone upgrade skill, see [[Gaps]] (G4) |
| Review SLA, handling disagreements, multi-model pattern | [[Dropped]] (team process, no mechanism) |

Name the mstack skill `review-diff`, never `review` or `code-review`, to avoid clashing with the built-in `code-review`.

**Initiator step:** [[mstack-start]] proposes `review-diff` as a default checked step at the end of [[mstack-flow-feature]] and [[mstack-flow-bug-fix]]; the user can untick it for trivial diffs.

## Related

- Same pack: [[ao-agent-code-reviewer]] · [[ao-command-review]] · [[ao-command-ship]] · [[ao-doubt-driven-development]] · [[ao-code-simplification]] · [[ao-security-and-hardening]] · [[ao-performance-optimization]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Code Review]]
- Other packs, same job: [[mp-code-review]] · [[ps-interrogate]] · [[ps-blast-radius]] · [[ps-agent-comment-sicko]]
