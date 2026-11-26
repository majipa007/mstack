---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-encode-lessons-in-structure
source_path: skills/principle-encode-lessons-in-structure/SKILL.md
upstream_commit: b1fbf4b
lines: 11
phase: learning-retro
invocation: by-reference
tier: must
cluster: "[[Cluster - Retro]]"
converges_into: ["[[mstack-principle-encode-lessons-in-structure]]", "[[mstack-retro]]", "[[mstack-writing-for-agents]]"]
tags: [skill, principle, pack/pstack, phase/learning-retro, tier/must]
updated: 26/11/2026
---

# principle-encode-lessons-in-structure

> When you write the same instruction twice or see a recurring correction, encode it as a lint, flag, runtime check or script instead of more text.

## What it does

Stops prompt and rule bloat. Text is not enforcement, so a lesson that keeps being ignored becomes structure. The only meta principle in pstack.

## When it fires

Never from its description (`disable-model-invocation: true`). Meta group of the index in `skills/poteto-mode/SKILL.md:72`. Trigger: catching yourself writing the same instruction a second time, or noticing a recurring correction. Cited by `skills/poteto-mode/playbooks/authoring-a-skill.md:10` ("Point at structural sources (types, READMEs, config)"); the `correct` skill applies it across a repo (`docs/guide/08-principles.md:68`).

## How it works

1. **Core rule (description only):** encode the repeated lesson as a lint, metadata flag, runtime check or script.
2. If the lesson needs judgment and cannot be encoded, make the instruction more prominent and add an example of the failure.
3. Corollary: once the fix is structural, delete the text. Keep only the structure.

## Notable ideas

- "If the fix is structural, only use the structural fix. The instruction is the symptom." (`skills/principle-encode-lessons-in-structure/SKILL.md:11`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| "The instruction is the symptom": text next to a structural fix is noise | Body only makes sense with the description; the core rule lives in frontmatter (`analysis/05` §2.3) |
| Keeps L0 small over time | No guidance on which structure to pick (pstack `correct` carries the ladder) |

## Convergence

**Decision:** adopt (MUST, `00-SYNTHESIS.md` §4.2), with the rule restated in the body.

What goes where:
- **Rule + corollary, stated in the body** → [[mstack-principle-encode-lessons-in-structure]].
- **Operational form** → [[mstack-retro]] stage 2 ("enforce and prove"): the pstack `correct` ladder (architecture > types > lint > tests > docs last) plus Matt's "mechanical → check, judgement → doc" (`00-SYNTHESIS.md` §5 row 15).
- **Authoring rule for skills and CLAUDE.md** → [[mstack-writing-for-agents]]: a repeated instruction is a candidate lint, not a new paragraph.
- Keeps [[mstack-always-on]] small: recurring L0 lessons migrate into lints and hooks (L4), human-reviewed per InCorp_SG.

Pipeline role ([[mstack-start]]): the retro step offered at the end of any flow points here.

## Related

- Same pack: [[ps-correct]] · [[ps-reflect]] · [[ps-principle-build-the-lever]] · [[ps-playbook-authoring-a-skill]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Retro]]
- Same job elsewhere: [[mp-retro]] · [[mp-writing-for-agents]] · [[mp-setup-pre-commit]] · [[mp-git-guardrails-claude-code]] · [[ao-constraint-driven-development]]
- mstack: [[mstack-principle-encode-lessons-in-structure]] · [[mstack-retro]] · [[mstack-writing-for-agents]] · [[mstack-always-on]]
