---
type: source-command
author: Addy Osmani
pack: osmani
name: /a11y
source_path: .claude/commands/a11y.md
upstream_commit: e997ac5
lines: 32
phase: domain-specific
invocation: user-only
tier: nice
converges_into: ["[[Dropped]]", "[[mstack-release-check]]", "[[mstack-principle-prove-it-works]]"]
tags: [skill, command, pack/osmani, phase/domain-specific, tier/nice]
updated: 26/11/2026
---

# /a11y

> Single-persona accessibility audit against WCAG 2.2 AA: Deep mode from axe-core / pa11y JSON or live DOM inspection, Quick mode from source anti-patterns otherwise.

## What it does

Invokes [[ao-accessibility-engineering]] and spawns [[ao-agent-accessibility-auditor]]. Checks keyboard navigation, screen reader support, contrast, form labels and heading structure. No merge step.

## When it fires

Only when the user types `/a11y` (`disable-model-invocation: true`).

## How it works

1. **Pick the mode.** Deep if an axe-core or pa11y JSON report, a live URL, or the Chrome DevTools MCP is available. Otherwise Quick: scan source for missing labels, div-as-button, no alt text, skipped heading levels.
2. **Spawn the persona** with scope, artefact paths, target URL and the expected mode.
3. **Return the report:** WCAG scorecard, ranked findings, positives, remediation with code examples.

## Notable ideas

- Mode declared up front so the persona "surfaces missing inputs if Deep was intended" (`.claude/commands/a11y.md:26`).
- Same Quick / Deep honesty split as [[ao-command-webperf]]; the persona tags assistive-technology checks `manual` and never reports them verified unless performed (`agents/accessibility-auditor.md:122`).

## Strengths / Weaknesses

- **Strengths:** correct split between what static reading can and cannot prove.
- **Weaknesses:** web-only; requires external tools for any real verdict. Whether the user builds UIs is still open (synthesis Q8).

## Convergence

**Decision:** [[Dropped]] from mstack core: parked with the optional web bundle until the user answers synthesis Q8. Nothing else in mstack depends on it.

| Part | Goes to |
|---|---|
| Command, persona, axe-core / pa11y workflow | [[Dropped]] (parked) |
| "Never report a manual check as verified unless performed" | Already covered by [[mstack-principle-prove-it-works]] |
| Accessibility line in the ship merge | [[mstack-release-check]] (one checklist pointer, only for web projects) |

**Initiator role:** none by default. If the web bundle is adopted, a "UI change" task type gets an optional "a11y audit" checkbox, default off.

## Related

- Same pack: [[ao-accessibility-engineering]] · [[ao-agent-accessibility-auditor]] · [[ao-ref-accessibility-checklist]] · [[ao-frontend-ui-engineering]] · [[ao-browser-testing-with-devtools]] · [[ao-command-webperf]] · [[_Addy Osmani]]
- Cluster: none
- Other packs: [[ps-playbook-visual-parity]] (closest UI-verification recipe); Matt Pocock has no accessibility skill
