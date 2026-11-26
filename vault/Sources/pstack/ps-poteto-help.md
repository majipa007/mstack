---
type: source-skill
author: Lauren Tan
pack: pstack
name: poteto-help
source_path: skills/poteto-help/SKILL.md
upstream_commit: b1fbf4b
lines: 163
phase: meta-routing
invocation: user-only
tier: nice
cluster: "[[Cluster - Routing]]"
converges_into: ["[[mstack-start]]"]
tags: [skill, pack/pstack, phase/meta-routing, tier/nice]
updated: 26/11/2026
---

# poteto-help

> Help desk for pstack: answers "which skill or playbook for this?", hands back a prompt the user can send, and does not start the work.

## What it does

Maps a question to the skill, playbook or principle that answers it, using a 35-row "The user wants to → Skill" table, a "Close calls" list that separates neighbours, and a symptom → fix table for runs that went wrong. Ships two references: `references/prompting.md` (how to word a prompt) and `references/recipes.md` (copyable prompts by phase).

## When it fires

User-only: `/poteto-help <question>`. A message that asks for work ("use pstack to fix this bug") is not a help question; it reads `poteto-mode` and does the work instead.

## How it works

1. Infer the need from the message. If unclear, ask one multiple-choice question: Get set up / Start a task / Pick a skill / Fix a run / Make pstack my own.
2. Check state that changes the answer (no model rule, no `verify-*` skill, no formal verification skill) and mention it only when it matters.
3. Answer from the matching section, reading the routed skill first and trusting it over the map.
4. Give at most one example prompt in a code block, adapted from `recipes.md`, plus a link to the source file.

## Notable ideas

- Answer, don't run: "For a help question, don't start the work. The user asked how, and a pstack run spends real tokens, so let them send the prompt." (`skills/poteto-help/SKILL.md:9`)
- Map defers to source: "Read the file you route to before you quote it, and trust it when it disagrees with this map." (`skills/poteto-help/SKILL.md:13`)
- Close calls cut overlap: "`/how` explains what the code does. `/why` explains the reasons. `/teach` runs one or both" (`skills/poteto-help/SKILL.md:108`)
- Good prompts leave out the how: "It doesn't list skills, because a hand-written sequence tends to drop or reorder steps the playbook would keep." (`skills/poteto-help/SKILL.md:52`)
- Prompting guide: a done check that "can pass or fail" and no "theory of the cause, until the agent restates the problem" (`skills/poteto-help/references/prompting.md`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Separates "help me choose" from "do it" | Routing table is hand-synced with the skill list (admits this, falls back to frontmatter) |
| Close-calls list is a cheap fix for overlapping skills | Long; much of it is Cursor UI advice (Custom Modes, Option+Enter) |
| Symptom → fix table for failed runs | Points to public GitHub copies, not local files |
| Prompting guide and recipes are reusable | Does not show the user the steps a playbook will run |

## Convergence

**Decision: NICE as a pattern, not as a separate skill. Folds into [[mstack-start]].**

Why: the synthesis keeps one router, never two (`00-SYNTHESIS.md` §5 row 19, §7.2 item 5). The initiator absorbs the useful parts. `analysis/03` drops poteto-help as a standalone skill ("a docs page does the job").

What goes where:

- "Answer and hand back a prompt, don't run" → [[mstack-start]] help mode (`/mstack` with a question, or no arguments prints the cheat sheet of flows and steering handles).
- Close-calls list → [[mstack-start]] manifest: one line per pair of neighbouring flows or skills, so classification picks the right one.
- Symptom → fix table → [[mstack-start]] "fix a run" section, rewritten for Claude Code.
- `prompting.md` rules (done check that can pass or fail, leave out the how) → [[mstack-start]] intake: when it restates the task it asks for a pass/fail done check.
- `recipes.md` → seed examples for the flows such as [[mstack-flow-autonomous-run]].
- Cursor setup and model-budget sections → [[Dropped]].

## Related

- Same pack: [[ps-poteto-mode]] · [[ps-setup-pstack]] · [[ps-how]] · [[ps-why]] · [[ps-teach]] · [[_pstack]]
- Cluster: [[Cluster - Routing]]
- Same job elsewhere: [[mp-ask-matt]] (base for the mstack router) · [[ao-using-agent-skills]]
