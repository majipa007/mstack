---
type: source-skill
author: Lauren Tan
pack: pstack
name: why
source_path: skills/why/SKILL.md
upstream_commit: b1fbf4b
lines: 9
phase: learning-retro
invocation: user-only
tier: nice
cluster: "[[Cluster - Research]]"
converges_into: ["[[mstack-check-docs]]", "[[mstack-root-cause-analysis]]"]
tags: [skill, pack/pstack, phase/learning-retro, tier/nice]
updated: 26/11/2026
---

# why

> Explain why code is shaped the way it is, from the historical record (commits, PRs), not from the code.

## What it does

Code archaeology: reads the commits and PR discussions that introduced a target and each later change, cites what authors wrote, labels inferences, and states what the record does not answer.

## When it fires

User-only: "why does X work this way", "why we picked Y", design rationale, regressions, postmortems, data-backed thresholds. Used by [[ps-teach]], the Bug fix playbook ("regression history") and the Investigation playbook.

## How it works

1. Find the commits and PR discussions that introduced the target.
2. Follow each later change.
3. Read other sources if the trail is thin.
4. Cite the authors, mark inferences as inferences, and say what the record does not answer.

## Notable ideas

- "Answer from the record, not the code" (`skills/why/SKILL.md:9`)
- "Cite what the authors wrote, mark your own inferences as inferences, and say what the record does not answer." (`skills/why/SKILL.md:9`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Separates history (blame, PRs) from mechanics | No tool guidance (`git log -S`, `gh pr view`) |
| Explicit inference labels and "what the record does not answer" | No scope limit |
| One sentence; cheap | User-only |

## Convergence

**Decision: NICE. Closest homes: a "history" mode of [[mstack-check-docs]] and a regression-history step in [[mstack-root-cause-analysis]].**

Why: `00-SYNTHESIS.md` §5 row 12 keeps how/why as small extras under source-check. The Bug fix playbook already seeds subagents with `why` for regression history, which belongs in diagnosis.

What goes where:

- Record-first rule, author citations, inference labels, "what the record does not answer" → [[mstack-check-docs]] `why` mode. Add tool hints (`git log -S`, `git blame -w`, `gh pr view`).
- "When did this regress and why" → optional step in [[mstack-root-cause-analysis]] and [[mstack-flow-bug-fix]]; the initiator pre-checks it when the bug is a regression.
- Inference labelling matches the L0 "measured / inferred / guess" rule in [[mstack-always-on]].
- Postmortem use touches gap G1 (incident response) in [[Gaps]].

## Related

- Same pack: [[ps-how]] · [[ps-teach]] · [[ps-playbook-bug-fix]] · [[ps-playbook-investigation]] · [[_pstack]]
- Cluster: [[Cluster - Research]]
- Same job elsewhere: [[mp-research]] · [[mp-diagnosing-bugs]] · [[ao-debugging-and-error-recovery]] · [[ao-documentation-and-adrs]]
