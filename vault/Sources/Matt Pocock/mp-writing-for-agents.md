---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: writing-for-agents
source_path: skills/productivity/writing-for-agents/SKILL.md
upstream_commit: 6f7f783
lines: 81
phase: meta-routing
invocation: model
tier: must
cluster: "[[Cluster - Writing]]"
converges_into: ["[[mstack-writing-for-agents]]", "[[mstack-start]]"]
tags: [skill, pack/mattpocock, phase/meta-routing, tier/must]
updated: 26/11/2026
---

# writing-for-agents

> The pack's theory of writing any document an agent reads: skills, `AGENTS.md`/`CLAUDE.md`, and docs behind a pointer.

## What it does

A reference skill (no steps) that explains why the pack's skills look the way they do. `SKILL-MECHANICS.md` (22 lines) adds the skill-only branch: invocation choice and router skills. `retro` calls it in step 1.

## When it fires

- Model-invoked: "Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md."

## How it works

Reference concepts, applied while writing:

1. **Context pointer**: a description or `AGENTS.md` line; its wording decides when the material is reached.
2. **Two loads**: context load (always-loaded tokens) vs cognitive load (what the human must remember).
3. **Information hierarchy**: in-file step → in-file reference → disclosed reference. Inline what every branch needs; disclose what only some branches reach.
4. **Completion criteria**: clear and demanding; "The strongest criteria are both checkable and exhaustive."
5. **When to split**: by sequence (hide later steps across a real context boundary) or by invocation.
6. **Leading words**: pretrained concepts (_lesson_, _fog of war_, _tracer bullets_) that anchor behaviour in few tokens; refactor triads into one word ("fast, deterministic, low-overhead" → _tight_). Prompt the **positive**; negation is a failure mode.
7. **Pruning**: single source of truth, environment as source of truth (restating it is a **cache**), sediment, no-ops.

## Notable ideas

- "A must-have target behind a weakly worded pointer is a variance bug" (`skills/productivity/writing-for-agents/SKILL.md:12`)
- "Hiding only works across a real context boundary" (`:49`)
- "Pick model-invocation only when the agent must reach the skill on its own, or another skill must." (`skills/productivity/writing-for-agents/SKILL-MECHANICS.md:12`)
- Router skill: "It can only hint, never fire them" (`SKILL-MECHANICS.md:22`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Written design rationale for a whole pack; rare | Dense and abstract |
| Gives the rationale behind the pack's `Done when:` lines (completion criteria), user-only aliases (invocation choice) and short descriptions (pointer pruning); it never names these conventions directly | No worked before/after example, no lint checklist |
| Directly answers the "fires when it matters" question (pointer wording) | "Settle it by running the document" needs an eval harness it does not supply |

## Convergence

**Decision: MUST. Base of [[mstack-writing-for-agents]] (L1).** Tier note: synthesis §4.1 lists it NICE, but §8.3 and analysis/06 put it in the L1 lineup (borderline per Q3). This note follows §8.3.

| Part | Goes into |
|---|---|
| Whole body (pointers, two loads, hierarchy, completion criteria, leading words, positive prompting, pruning) | [[mstack-writing-for-agents]], plus a short lint checklist and one before/after example (new) |
| Invocation test and alias pattern | mstack authoring rules; also the lint in mstack `scripts/check_skills.mjs` |
| Router-skill limit: a user-only router can hint but never fire user-only skills | [[mstack-start]] design constraint. The initiator proposes a pipeline; steps that are L2 user-only skills either run by reading their `SKILL.md` by path (the [[mp-chief-of-staff]] "Procedures" workaround) or are handed back as "type `/mstack:x`". Flows themselves live as plain L3 files ([[mstack-flow-feature]], [[mstack-flow-bug-fix]]) so the initiator can read and edit them |
| Completion criteria rule | Every [[mstack-start]] pipeline step carries a "Done when" line |

## Related

- Same pack: [[mp-grill-me]], [[mp-retro]], [[mp-ask-matt]], [[mp-setup-matt-pocock-skills]]
- Cluster: [[Cluster - Writing]], [[Cluster - Routing]]
- Other packs: [[ps-playbook-authoring-a-skill]], [[ps-technical-writing]], [[ao-using-agent-skills]], [[ao-context-engineering]], [[ao-documentation-and-adrs]]
- Pack overview: [[_Matt Pocock]]
