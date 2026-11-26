---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-subtract-before-you-add
source_path: skills/principle-subtract-before-you-add/SKILL.md
upstream_commit: b1fbf4b
lines: 18
phase: implementation
invocation: by-reference
tier: must
cluster: "[[Cluster - Simplification]]"
converges_into: ["[[mstack-principle-subtract-first]]", "[[mstack-always-on]]"]
tags: [skill, principle, pack/pstack, phase/implementation, tier/must]
updated: 26/11/2026
---

# principle-subtract-before-you-add

> When evolving a system, remove complexity first, then build; default to subtraction.

## What it does

Prevents new code layered on dead code, stubs, speculative validators and bloated prompts. Applies to code and to prompts and skills.

## When it fires

Never from its description (`disable-model-invocation: true`). Core group of the index in `skills/poteto-mode/SKILL.md:41`. Trigger: sequencing an addition, refactor or rewrite. Step in `playbooks/refactoring.md:10`; steering phrase in `docs/guide/08-principles.md:12`.

## How it works

1. Sequence removal before construction.
2. Cut before you polish: reach the minimum before investing in quality.
3. Design for observed usage, not speculative edge cases.
4. No speculative validators, parsers or guards beyond what the spec demands.
5. Simplify prompts: remove redundant instructions and excessive templates.
6. Delete a reference with no novel content rather than leaving a stub.

## Notable ideas

- "Leave the design slightly simpler and more capable behind the same or smaller surface than you found it." (`skills/principle-subtract-before-you-add/SKILL.md:11`)
- "Simplify prompts (remove redundant instructions, excessive templates)" (`skills/principle-subtract-before-you-add/SKILL.md:17`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Explicitly covers prompts and skills, not just code | Overlaps laziness-protocol and migrate-callers ("delete first" said three ways) |
| Rule stated in the body; ports cleanly | |

## Convergence

**Decision:** adopt as the base of the merged subtract principle (shipped as a principle file per `analysis/06` C6).

What goes where:
- **Base + bullets** → [[mstack-principle-subtract-first]], bullet 2 "delete before build", with [[ps-principle-laziness-protocol]] (smallest diff) and [[ps-principle-migrate-callers-then-delete-legacy-apis]] (internal APIs in one wave).
- **L0 line** → [[mstack-always-on]]: "Subtract before you add; smallest diff that solves it. Out-of-scope findings → 'Noticed, not touching'."
- **Prompt half** → authoring rule in [[mstack-writing-for-agents]].
- Cleanup passes are [[Delegated to Built-ins]] (`/simplify`).

## Related

- Same pack: [[ps-principle-laziness-protocol]] · [[ps-principle-migrate-callers-then-delete-legacy-apis]] · [[ps-principle-minimize-reader-load]] · [[ps-playbook-refactoring]] · [[ps-playbook-authoring-a-skill]] · [[_pstack]]
- Cluster: [[Cluster - Simplification]]
- Same job elsewhere: [[ao-code-simplification]] · [[ao-deprecation-and-migration]] · [[ao-incremental-implementation]]
- mstack: [[mstack-principle-subtract-first]] · [[mstack-always-on]] · [[mstack-writing-for-agents]] · [[Delegated to Built-ins]]
