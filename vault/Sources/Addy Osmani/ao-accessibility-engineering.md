---
type: source-skill
author: Addy Osmani
pack: osmani
name: accessibility-engineering
source_path: skills/accessibility-engineering/SKILL.md
upstream_commit: e997ac5
lines: 133
phase: domain-specific
invocation: model
tier: nice
converges_into: ["[[mstack-release-check]]", "[[mstack-principle-prove-it-works]]"]
tags: [skill, pack/osmani, phase/domain-specific, tier/nice]
updated: 26/11/2026
---

# accessibility-engineering

> Audits existing web interfaces for WCAG 2.2 AA, separates tool-verifiable findings from manual-only ones, and fixes root causes first.

## What it does

A four-phase audit-and-remediate workflow with pinned tools and a fail-closed audit script (`scripts/audit-a11y.sh`, 233 lines, not run during research). Most depth lives in [[ao-agent-accessibility-auditor]] and [[ao-ref-accessibility-checklist]].

## When it fires

Model-invoked for auditing: "Use when auditing a page or component for accessibility, running axe-core or pa11y, triaging a11y violations" (`skills/accessibility-engineering/SKILL.md:3`). Explicit routing exclusion: "**Do NOT use** for building new UI components from scratch" (`:20`). Also reached through `/a11y`, which spawns the persona.

## How it works

1. **Route new UI work away** to `frontend-ui-engineering`.
2. **Automated audit** with pinned `@axe-core/cli` and `pa11y`; verify each violation in the browser to remove false positives.
3. **Manual testing**: keyboard, screen reader (VoiceOver / NVDA keystrokes given), contrast, 200% zoom, forced colours, reduced motion.
4. **Fix** in order: semantic HTML (root cause), then ARIA as a bridge, then re-test.

## Notable ideas

- Pinned versions with a correction: "the axe-core package ships no CLI" (`skills/accessibility-engineering/SKILL.md:33`).
- Fail-closed tooling: the script refuses to report a clean result when a tool produced no valid report (`:43`).
- Manual honesty: "recorded as `manual` and untested — never reported as verified" (`:126`).
- WCAG 2.2 precision: 24×24 target size is AA (SC 2.5.8), 44×44 is AAA.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Separates what tools can verify from what needs a human with assistive tech | Web-only, no native mobile |
| Fail-closed script and pinned versions | Script needs `npx` and network access |
| Clear routing exclusion avoids firing on new UI work | Thin alone (133 lines); depth is in persona and checklist |

## Convergence

**Decision: NICE, optional web bundle (user-only), pending open question Q8.** No canonical mstack target owns accessibility; the closest is [[mstack-release-check]], which can offer an a11y audit step for web projects only. Skip by default unless org policy work builds UIs.

| Part | Goes into |
|---|---|
| "Never report manual-only checks as verified" | [[mstack-principle-prove-it-works]] (label measured / inferred / untested) |
| Fail-closed tooling (no total from a partial run) | [[mstack-principle-prove-it-works]] |
| Audit workflow, pinned tools, WCAG specifics | Optional web bundle, linked from [[mstack-release-check]] pre-launch checklist |
| Script `audit-a11y.sh` | Not adopted ([[Dropped]] unless the web bundle is built) |

**Initiator step:** [[mstack-start]] offers an unticked "a11y audit" checkbox in [[mstack-flow-feature]] only when the repo has a UI; it never appears for backend or CLI tasks.

## Related

- Same pack: [[ao-agent-accessibility-auditor]] · [[ao-ref-accessibility-checklist]] · [[ao-command-a11y]] · [[ao-frontend-ui-engineering]] · [[ao-browser-testing-with-devtools]] · [[ao-shipping-and-launch]] · [[_Addy Osmani]]
- Cluster: none (single-pack domain skill)
- Other packs, same job: none. Closest: [[ps-playbook-visual-parity]] (UI verification by image diff)
