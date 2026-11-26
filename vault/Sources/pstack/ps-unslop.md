---
type: source-skill
author: Lauren Tan
pack: pstack
name: unslop
source_path: skills/unslop/SKILL.md
upstream_commit: b1fbf4b
lines: 40
phase: writing
invocation: user-only
tier: nice
cluster: "[[Cluster - Writing]]"
converges_into: ["[[mstack-unslop]]", "[[mstack-commit-and-pr]]"]
tags: [skill, pack/pstack, phase/writing, tier/nice]
updated: 26/11/2026
---

# unslop

> A numbered catalogue of AI writing tells to scan for and rewrite, with stable rule ids other skills can cite.

## What it does

Edits any prose to remove AI patterns while preserving meaning and tone. One line per rule; numbers are permanent ids.

## When it fires

- `disable-model-invocation: true`. `/unslop`, or the router: "Prose, your reply included → **unslop**." (`skills/poteto-mode/SKILL.md:23`)
- Cited by [[ps-technical-writing]], [[ps-blast-radius]], [[ps-show-me-your-work]], [[ps-automate-me]], [[ps-teach]], [[ps-recall]] and the `investigation` playbook (`:10`).

## How it works

1. Scan the text against the numbered rules.
2. Rewrite offending sentences, keeping meaning and intended tone.
3. Cite rules by number when another skill depends on them; a removed rule leaves a gap (ids 1, 2, 4, 6 and 21 are absent).

## Notable ideas

- "Rule numbers are stable ids that other skills cite. A removed rule leaves a gap." (`skills/unslop/SKILL.md:11`)
- "7. No AI vocabulary: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant." (`skills/unslop/SKILL.md:15`)
- "13. No em dashes, en dashes, or hyphens used as dashes" (`skills/unslop/SKILL.md:21`)
- "Cut a sentence that could appear unchanged in another project's docs." (`skills/unslop/SKILL.md:34`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Very tight; one line per rule | No examples, no before/after |
| Stable ids enable cross-skill citation | Some rules are house taste (no em dashes, no parentheses as dashes) and may clash with other style guides |
| Rule 27 is a sharp test for generic filler | No mechanical compliance check |

## Convergence

**Decision: NICE, keep as the user-only [[mstack-unslop]] (L2), merged with [[ps-technical-writing]].**

- Into [[mstack-unslop]]: the whole numbered catalogue (rewritten, not copied; keep stable ids and the gap rule) as the slop catalogue half of human-facing writing.
- Into [[mstack-commit-and-pr]]: a pointer, so PR bodies and commit messages are passed through the catalogue.
- Into [[mstack-writing-for-agents]]: nothing; agent-facing docs follow Matt's guide.
- Open choice (synthesis Q11): apply unslop to every reply by default (an L0 line in [[mstack-always-on]]) or keep it typed-only. Lean: typed-only, plus the 3-4 checkable rules (no AI vocabulary, no chatbot phrases, no praise openers, plain words) as one L0 line.
- Initiator: "unslop the final reply / doc" as an optional last checkbox on writing-heavy pipelines.

## Related

- pstack: [[ps-technical-writing]], [[ps-bro]], [[ps-blast-radius]], [[ps-show-me-your-work]], [[ps-automate-me]], [[ps-poteto-mode]]
- Cluster: [[Cluster - Writing]]
- Matt Pocock: [[mp-writing-for-agents]], [[mp-wait-what]], [[mp-pr]]
- Addy Osmani: [[ao-documentation-and-adrs]]
- mstack: [[mstack-unslop]], [[mstack-commit-and-pr]], [[mstack-always-on]], [[mstack-principle-minimize-reader-load]]
