---
type: source-agent
author: Addy Osmani
pack: osmani
name: accessibility-auditor
source_path: agents/accessibility-auditor.md
upstream_commit: e997ac5
lines: 135
phase: domain-specific
invocation: user-only
tier: nice
converges_into: ["[[mstack-release-check]]", "[[mstack-principle-prove-it-works]]"]
tags: [skill, agent, pack/osmani, phase/domain-specific, tier/nice]
updated: 26/11/2026
---

# accessibility-auditor

> Accessibility engineer persona: every finding maps to a WCAG 2.2 SC, carries user impact by assistive technology, and manual-only checks are never reported as verified.

## What it does

A leaf persona for WCAG audits. Six scope areas: keyboard, screen reader, colour and contrast, forms and errors, content and structure, and "Static Analysis Anti-Patterns (AI-Generated Code)" (div-as-button, `outline: none`, missing labels, no `aria-live`). Outputs a Pass/Fail/Partial scorecard per criterion.

## When it fires

User-driven via `/a11y` ([[ao-command-a11y]]) or a direct request. Not part of the `/ship` fan-out.

## How it works

1. Walk the six scope areas, including AI-code anti-patterns.
2. Map each finding to a WCAG 2.2 Success Criterion; label non-mapping items as preferences / recommendations, not violations.
3. Rate Critical / High / Medium / Low / Info by real user impact.
4. For assistive-technology findings, name the browser + screen reader pair and tag `manual`.
5. Report scorecard, findings with "how to reproduce with [tool]", positive observations, recommendations.

## Notable ideas

- "If a finding doesn't map to a SC, it's a preference, not a violation." (`agents/accessibility-auditor.md:121`)
- AT-dependent findings are tagged `manual` and never reported as verified (`agents/accessibility-auditor.md:122`).
- "Never suggest `tabindex > 0`." (`agents/accessibility-auditor.md:127`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Standards mapping filters opinion from violation | Web-only |
| Explicit AI-generated-code anti-pattern list | Overlaps the skill and checklist |
| Honest `manual` tag | No `tools`/`model` frontmatter |

## Convergence

**Decision: NICE, optional web bundle (pending Q8).** No canonical mstack target owns accessibility; closest is an optional a11y leaf offered by [[mstack-release-check]] for UI projects.

| Part | Goes into |
|---|---|
| "Map to a standard or it's a preference" | Pattern for every mstack audit brief (review severity must cite the rule) |
| `manual` / never-verified tag | [[mstack-principle-prove-it-works]] |
| AI-code anti-pattern list, scorecard | Optional web bundle via [[mstack-release-check]] |

**Initiator step:** [[mstack-start]] shows an unticked "a11y leaf" option under [[mstack-release-check]] only for repos with a UI.

## Related

- Same pack: [[ao-accessibility-engineering]] · [[ao-ref-accessibility-checklist]] · [[ao-command-a11y]] · [[ao-frontend-ui-engineering]] · [[ao-agent-web-performance-auditor]] · [[_Addy Osmani]]
- Cluster: none (single-pack domain persona)
- Other packs, same job: none. Closest: [[ps-playbook-visual-parity]]
