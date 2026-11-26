---
type: source-skill
author: Lauren Tan
pack: pstack
name: technical-writing
source_path: skills/technical-writing/SKILL.md
upstream_commit: b1fbf4b
lines: 70
phase: writing
invocation: user-only
tier: nice
cluster: "[[Cluster - Writing]]"
converges_into: ["[[mstack-unslop]]", "[[mstack-commit-and-pr]]", "[[mstack-principle-minimize-reader-load]]"]
tags: [skill, pack/pstack, phase/writing, tier/nice]
updated: 26/11/2026
---

# technical-writing

> A layered doc standard: Diátaxis for the document's mode, Google developer style for sentences, Simplified Technical English for instructions, Global English for unambiguous syntax.

## What it does

Owns structure and syntax of human-facing docs, RFCs, readmes, PR descriptions and commit messages. Defers the AI-slop catalogue to [[ps-unslop]].

## When it fires

- `disable-model-invocation: true`. `/technical-writing`, or the router: "Docs, PR descriptions, commit messages → **technical-writing**." (`skills/poteto-mode/SKILL.md:23`)

## How it works

1. Pick one Diátaxis mode: tutorial, how-to, reference or explanation. Split and link instead of mixing.
2. Write sentences to the reader (Google style): "you", present tense, commands, condition first, no "simply".
3. Load statements one at a time (STE): one instruction per sentence, split instructions over about 20 words and other sentences over about 25.
4. Remove double readings (Global English): place "only"/"not" next to their word, no clause-pointing "this", one name per thing.
5. Run [[ps-unslop]] over the result.
6. For PRs and commits: every layer except Diátaxis applies.

## Notable ideas

- "Write so a tired engineer understands on the first read." (`skills/technical-writing/SKILL.md:9`)
- Release valve: "When a rule makes a sentence worse, fix the sentence another way or leave it alone." (`skills/technical-writing/SKILL.md:13`)
- "A PR body is a briefing that a reviewer can read in under a minute. Do not paste swarm logs, SHA lists, or metric tables. Link them." (`skills/technical-writing/SKILL.md:68`)
- "Make every count or tree claim true at the commit that lands it, and include the command that regenerates it." (`skills/technical-writing/SKILL.md:70`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Layers four real, published standards instead of inventing one | No examples |
| Clear ownership split with `unslop` | Some house style (tabs in code snippets) |
| Release valve stops rule-following from making prose worse | Overlaps Matt's `writing-for-agents` / `pr` and Osmani's docs skill |

## Convergence

**Decision: NICE, merge with `unslop` into the single human-facing writing skill [[mstack-unslop]] (L2).** Synthesis cluster 11 splits writing into two jobs: agent-facing ([[mstack-writing-for-agents]], Matt) and human-facing (this skill plus unslop).

- Into [[mstack-unslop]]: the four layers as the "structure" half (Diátaxis one-mode rule, Google sentence rules, STE length limits, Global English ambiguity rules) and the release valve. Catalogue half comes from [[ps-unslop]].
- Into [[mstack-commit-and-pr]]: the PR-body-as-one-minute-briefing rule, "link logs, don't paste them", and "counts true at the landing commit with the regenerating command".
- Into [[mstack-principle-minimize-reader-load]]: "tired engineer, first read" as the test sentence.
- Not kept: tabs-for-code-snippets house rule.
- Initiator: "doc mode chosen (Diátaxis)" as a checkbox on docs tasks; PR-body rules ride along with the commit-and-pr step in every code flow.

## Related

- pstack: [[ps-unslop]], [[ps-bro]], [[ps-playbook-opening-a-pr]], [[ps-principle-minimize-reader-load]]
- Cluster: [[Cluster - Writing]], [[Cluster - PR and Commit]]
- Matt Pocock: [[mp-writing-for-agents]], [[mp-pr]], [[mp-wait-what]], [[mp-domain-modeling]] (ADR gate)
- Addy Osmani: [[ao-documentation-and-adrs]], [[ao-git-workflow-and-versioning]]
- mstack: [[mstack-unslop]], [[mstack-commit-and-pr]], [[mstack-writing-for-agents]], [[mstack-principle-minimize-reader-load]]
