---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Authoring or modifying a skill
source_path: skills/poteto-mode/playbooks/authoring-a-skill.md
upstream_commit: b1fbf4b
lines: 12
phase: writing
invocation: by-reference
tier: nice
cluster: "[[Cluster - Writing]]"
converges_into: ["[[mstack-writing-for-agents]]"]
tags: [skill, playbook, pack/pstack, phase/writing, tier/nice]
updated: 26/11/2026
---

# Authoring or modifying a skill

> You own the skill's voice: author with the host's skill tool, validate frontmatter and links, test if structural, and delete any prose that does not change a decision.

## What it does

The step list for writing or editing a SKILL.md, plus a dense paragraph of style rules for agent-facing prose.

## When it fires

Read by path from `/poteto-mode` when the task is creating or editing a skill.

## How it works

1. Author with Cursor's built-in `create-skill`.
2. Validate: frontmatter has `name` and `description`, referenced files exist, cross-skill links resolve.
3. Test cases if structural; skip if subjective.
4. Run Opening a PR.

Style rules: delete when in doubt, tell it to do the thing, explain only confusing rules, match tone to scope, point at structural sources, delegate by path, don't restate; propose a new skill for a recurring uncaptured workflow.

## Notable ideas

- "When in doubt, delete. Keep only prose that changes a decision." (`skills/poteto-mode/playbooks/authoring-a-skill.md:10`)
- "Tell it to do the thing and skip the reason." (`authoring-a-skill.md:10`)
- "Delegate to other skills by path. Don't restate." (`authoring-a-skill.md:10`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Sharp, testable deletion rule | Depends on a Cursor built-in for the actual authoring |
| Validation of links and frontmatter | No trigger-description guidance or firing evals (Osmani's measured finding) |
| Delegate-by-path keeps skills small | Very short; Matt's skill is the fuller treatment |

## Convergence

**Decision: NICE, grafted into [[mstack-writing-for-agents]]** (Matt `writing-for-agents` is the base, synthesis cluster 11).

- Graft: "Keep only prose that changes a decision", "delegate by path, don't restate", validate frontmatter and links.
- Add from Osmani: the description template ("even when ... pasted inline") and a fires / stays-quiet eval pair per model-invoked skill (synthesis §7.2).
- Validation step becomes the `scripts/check_skills.mjs` lint in the mstack layout (synthesis §8.7).

## As an mstack flow

Initiator route: **write or edit a skill / CLAUDE.md**. Cues: editing `SKILL.md`, `AGENTS.md`, `CLAUDE.md`. Writing to global `~/.claude/CLAUDE.md` or settings is a human-review item.

- [x] Restate what decision the skill should change and who invokes it (model vs user-only) → [[mstack-writing-for-agents]]
- [x] Draft with the positive, delete prose that changes no decision → [[mstack-writing-for-agents]]
- [x] Validate frontmatter keys, referenced files, links → [[mstack-writing-for-agents]]
- [ ] Model-invoked: write fires / stays-quiet eval pair and run it → [[mstack-writing-for-agents]]
- [ ] Structural change: test cases → [[mstack-tdd]]
- [ ] Touches global CLAUDE.md or settings: stop for human review → [[mstack-always-on]]
- [x] Commit and PR → [[mstack-commit-and-pr]]

## Related

- Siblings: [[ps-playbook-eval]] · [[ps-playbook-opening-a-pr]] · [[_pstack]]
- pstack skills: [[ps-principle-encode-lessons-in-structure]] · [[ps-technical-writing]] · [[ps-reflect]]
- Cluster: [[Cluster - Writing]]
- Other packs: [[mp-writing-for-agents]] · [[ao-using-agent-skills]] · [[ao-documentation-and-adrs]]
