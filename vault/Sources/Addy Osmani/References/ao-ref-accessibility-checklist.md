---
type: source-reference
author: Addy Osmani
pack: osmani
name: accessibility-checklist
source_path: references/accessibility-checklist.md
upstream_commit: e997ac5
lines: 160
phase: domain-specific
invocation: by-reference
tier: nice
converges_into: ["[[mstack-release-check]]", "[[mstack-principle-explain-the-number]]"]
tags: [skill, reference, pack/osmani, phase/domain-specific, tier/nice]
updated: 26/11/2026
---

# accessibility-checklist

> WCAG 2.2 AA essentials, HTML patterns, pinned audit tools, an `aria-live` quick reference and an anti-pattern table.

## What it does

The checklist behind [[ao-accessibility-engineering]] and [[ao-agent-accessibility-auditor]], also pulled into `shipping-and-launch`.

## When it fires

By reference, during an a11y audit or a pre-launch check of a UI.

## How it works

1. Essential checks: keyboard, screen readers, visual, forms, content.
2. HTML patterns: button vs link, form labels, ARIA roles, accessible lists.
3. Testing tools (pinned versions) and screen-reader shortcuts per OS.
4. `aria-live` quick reference.
5. Anti-pattern table.

## Notable ideas

- "Do not round a failing contrast ratio up to the threshold." (`references/accessibility-checklist.md:34`)
- Tool versions pinned "for repeatable browser-driver behavior" (`:126`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Concise, standards-anchored | Web-only |
| Honest rounding rule | Duplicates content in the skill and persona |

## Convergence

**Decision: NICE, optional web bundle (Q8).** Closest canonical target: [[mstack-release-check]], which links it as an optional pre-launch item for UI projects. No other mstack target owns accessibility.

| Part | Goes into |
|---|---|
| Whole checklist | Optional web bundle, linked from [[mstack-release-check]] |
| "Don't round a failing number up" | [[mstack-principle-explain-the-number]] (generalised) |

**Initiator step:** only offered (unticked) for repos with a UI.

## Related

- Same pack: [[ao-accessibility-engineering]] · [[ao-agent-accessibility-auditor]] · [[ao-command-a11y]] · [[ao-frontend-ui-engineering]] · [[ao-shipping-and-launch]] · [[_Addy Osmani]]
- Cluster: none (single-pack domain reference)
- Other packs, same job: none. Closest: [[ps-playbook-visual-parity]]
