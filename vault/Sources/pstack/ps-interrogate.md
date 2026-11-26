---
type: source-skill
author: Lauren Tan
pack: pstack
name: interrogate
source_path: skills/interrogate/SKILL.md
upstream_commit: b1fbf4b
lines: 31
phase: review
invocation: user-only
tier: must
cluster: "[[Cluster - Code Review]]"
converges_into: ["[[mstack-interrogate]]", "[[mstack-review-diff]]"]
tags: [skill, pack/pstack, phase/review, tier/must]
updated: 26/11/2026
---

# interrogate

> Adversarial multi-model review: adversaries try to break a change, and a finding survives only if a run proves it.

## What it does

Reports verified failures in a change or design. No fixes. Keeps every verified finding from every adversary and shows how many were dropped and why.

## When it fires

User-only: "interrogate", "adversarial review", "challenge this", "tear this apart". Routed by [[ps-poteto-mode]] for contested designs and by the Feature playbook.

## How it works

1. Frame scope: what the user names, else the branch diff from merge base through the working tree.
2. Restate intent with [[ps-in-your-own-words]]; ask the user if intent is unclear.
3. Reuse arena's runner selection and worktrees; copy uncommitted changes into each worktree.
4. Give each adversary the scope, intent and the "Break this change" brief.
5. Verify by rerunning each finding's command. Keep it only if the output shows a failure that breaks intent.
6. Merge findings by root cause. Skip arena's judge, pick and graft.
7. Output: Intent, Findings (command, output, how it breaks intent, who found it), Dropped (count and reason per adversary).

## Notable ideas

- Proof by run: "Prove each finding with a run against the real code, such as a failing test, a repro script, or command output" (`skills/interrogate/SKILL.md:19`)
- Noise filter: "Leave out anything you did not run. That covers style, naming, structure, and risks that need a future change to matter." (`skills/interrogate/SKILL.md:19`)
- "No findings is a valid result." (`skills/interrogate/SKILL.md:19`)
- Keep all verified findings: "Adversaries find different failures, so the verdict keeps every verified finding" (`skills/interrogate/SKILL.md:25`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Kills speculative review noise | Misses design problems a run cannot show today (by design) |
| Visible Dropped list keeps the filter honest | Costly multi-agent run |
| Report only, no fixes, so review stays separate from authoring | Cross-vendor reviewers become Claude-only in Claude Code |
| 31 lines | Depends on arena's setup steps |

## Convergence

**Decision: MUST. Two homes: user-only [[mstack-interrogate]] and the Correctness axis of [[mstack-review-diff]].**

Why: `00-SYNTHESIS.md` §4.2 ("Kills speculative review noise") and §5 row 9 (review-diff = MP two axes + a third Correctness sub-agent from PS interrogate run-proof).

What goes where:

- Full adversarial fan-out, Dropped list, merge by root cause → [[mstack-interrogate]] (user-only, costly).
- "Prove each finding with a run; leave out anything you did not run" → Correctness sub-agent brief in [[mstack-review-diff]] (alongside AO mutation probe and doubt claim-withholding).
- Intent restatement step → shared with [[mstack-always-on]] goal restatement.
- Initiator: [[mstack-flow-feature]] and [[mstack-flow-bug-fix]] end with a review step; the checklist offers `review-diff` by default and `interrogate` as an opt-in heavier option.
- Non-Claude adversaries are third-party sharing: PDPA / compliance review.

## Related

- Same pack: [[ps-arena]] · [[ps-blast-radius]] · [[ps-in-your-own-words]] · [[ps-poteto-mode]] · [[ps-principle-prove-it-works]] · [[_pstack]]
- Cluster: [[Cluster - Code Review]]
- Same job elsewhere: [[mp-code-review]] (Standards + Spec axes) · [[ao-code-review-and-quality]] · [[ao-doubt-driven-development]] · [[ao-agent-code-reviewer]] · [[ao-command-review]]
