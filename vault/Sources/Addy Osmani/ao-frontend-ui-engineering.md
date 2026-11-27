---
type: source-skill
author: Addy Osmani
pack: osmani
name: frontend-ui-engineering
source_path: skills/frontend-ui-engineering/SKILL.md
upstream_commit: e997ac5
lines: 346
phase: domain-specific
invocation: model
tier: nice
converges_into: ["[[mstack-proof-of-concept]]", "[[mstack-flow-visual-parity]]", "[[Gaps]]"]
tags: [skill, pack/osmani, phase/domain-specific, tier/nice]
updated: 26/11/2026
---

# frontend-ui-engineering

> Production-quality, accessible, responsive UI that does not look AI-generated: reference-led design contract, anti-AI-aesthetic table, WCAG checks.

## What it does

Guides building or changing user-facing UI: component architecture, a state-management ladder, design-system adherence, accessibility, responsive layout, loading and transitions. Its distinctive part is visual quality: study references, write a short design contract, then avoid the recognisable "AI aesthetic". Ships [[ao-ref-accessibility-checklist]] as a shared copy.

## When it fires

Model-invoked. Description: building or modifying interfaces, components, layouts, state, WCAG work, "or when the output needs to look and feel production-quality rather than AI-generated." The router sends "UI work?" here as a sub-branch of "Implementing code?". Only one eval case (`evals/cases/frontend-ui-engineering.json`) and no fires / stays-quiet plugin eval, so the trigger is unmeasured.

## How it works

1. **Verify with what the project has:** run its own test/type/lint commands; never install tooling just to check work; say what could not be run.
2. **Component architecture:** colocate files, composition over configuration, container vs presentation (container owns loading, error and empty states).
3. **State ladder:** local → lifted → context → URL → server state → global store; no prop drilling past 3 levels.
4. **Reference-led quality:** study 2-3 reference screens, write a design contract, rebuild with the product's own tokens.
5. **Avoid the AI aesthetic;** use spacing scales, semantic colour tokens, WCAG AA, mobile-first, skeletons, optimistic updates.
6. **Verification:** breakpoints 320/768/1024/1440 px; loading, empty, error, success and permission states; axe-core; a final finish-gate review.

## Notable ideas

- Design contract: "Name the screen's job, primary action, required states, responsive rules, and patterns to reject." (`skills/frontend-ui-engineering/SKILL.md:128`)
- "Use references as evidence, not as templates." (`skills/frontend-ui-engineering/SKILL.md:131`)
- Anti-AI-aesthetic table, e.g. "Purple/indigo everything | Models default to visually "safe" palettes" (`skills/frontend-ui-engineering/SKILL.md:139`), plus excessive gradients, rounded-2xl everywhere, generic heroes, stock card grids, heavy shadows (`:137-146`).
- Complex widgets: "follow the WAI-ARIA APG pattern exactly" (`:184`).
- No tooling installs: "Don't install a framework, test runner, or type checker just to check your work" (`:22`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Only skill in any pack that names model-default visual tells concretely | React + Tailwind assumed throughout |
| Design contract before implementation | SKILL.md says WCAG 2.1 AA; its own reference says 2.2 AA (touch targets SC 2.5.8) |
| Explicit "say what you could not run" when no tooling exists | Focus-trap example is only a comment; "finish-gate review" and the "trusted reference catalogue" are never defined |
| Required-states checklist (loading/empty/error/success/permission) | Thin on performance and design-token setup; 1 eval case |

## Convergence

**Decision:** not in the core lineup. Part of the **optional web bundle** with [[ao-accessibility-engineering]] and [[ao-browser-testing-with-devtools]], user-only, skipped by default unless the user builds UIs (`00-SYNTHESIS.md` §4.3 NICE, `analysis/06` §5.4, open question Q8). The draft mstack target list has no web-bundle note, so the bundle itself is recorded in [[Gaps]] pending Q8; if Q8 = skip, the remainder moves to [[Dropped]].

What goes where now:
- **Design contract + "references as evidence, not templates"** → [[mstack-proof-of-concept]] UI-variant mode (each variant states job, primary action, required states, patterns rejected).
- **Anti-AI-aesthetic table** → [[mstack-proof-of-concept]] UI checklist; also usable as a standing reference if the web bundle is adopted.
- **Required-states and breakpoint checklist** → [[mstack-flow-visual-parity]] (pairs with pstack's image-diff "No baseline, no parity claim").
- **If the web bundle is adopted:** update to WCAG 2.2 AA, remove React-only assumptions, define the finish gate, keep it user-only.
- **Not carried into core:** state ladder, Tailwind spacing/typography examples (base model knows them).

Pipeline role ([[mstack-start]]): when a task is classified "UI feature" or "UI migration", the initiator offers an unchecked `design contract` step before build and a `visual parity` step after; both stay off for backend work.

## Related

- Same pack: [[ao-accessibility-engineering]] · [[ao-browser-testing-with-devtools]] · [[ao-performance-optimization]] · [[ao-ref-accessibility-checklist]] · [[ao-agent-accessibility-auditor]] · [[ao-command-a11y]] · [[ao-command-webperf]] · [[_Addy Osmani]]
- Cluster: none (single-pack domain skill); closest [[Cluster - Prototype]] and [[Cluster - Implementation]]
- Same job elsewhere: [[mp-prototype]] · [[ps-playbook-visual-parity]] · [[ps-principle-experience-first]]
- mstack: [[mstack-proof-of-concept]] · [[mstack-flow-visual-parity]] · [[Gaps]]
