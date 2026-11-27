---
type: mstack-target
name: mstack-grill-docs
layer: L2
status: retired
invocation: user-only
sources: ["[[mp-grill-with-docs]]"]
cluster: "[[Cluster - Grilling and Intent]]"
tags: [mstack, layer/L2, status/retired, phase/ideation]
updated: 26/11/2026
---

# mstack-grill-docs

> [!warning] Retired 27/11/2026
> Dropped: when a task needs both, [[mstack-start]] plans [[mstack-deep-dive]] and [[mstack-glossary]] as two steps.

> A thin user-typed alias: grill the plan and update the glossary and ADRs as decisions land. It is [[mstack-deep-dive]] plus [[mstack-glossary]], in one window.

## Purpose

The opening step of a large feature. Matt's version is two lines: call the Skill tool for "grilling" and for "domain-modeling". Decisions made while grilling go straight into persistent vocabulary, so [[mstack-requirements]] and [[mstack-task-list]] use the same terms.

## Typed as / offered when

- Typed: `/mstack:grill-docs <idea or plan>`.
- Offered by [[mstack-start]] as step 1 for L and XL features.
- Keep it, [[mstack-requirements]] and [[mstack-task-list]] in **one unbroken context window**: "Keep steps 1–3 in one unbroken context window" (`MP/skills/engineering/ask-matt/SKILL.md:38`).

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-grill-with-docs]] | Alias shape; stateful interview that writes the glossary and ADRs |
| Calls | [[mstack-deep-dive]], [[mstack-glossary]] | Both are L1, so a user-only skill may call them |

## Steps sketch

1. Load `GLOSSARY.md` and ADRs (silently skip if missing).
2. Run [[mstack-deep-dive]] rounds; use glossary terms in every question.
3. When a term settles, update the glossary in place. When a decision passes the three-part gate, write an ADR.
4. End with the grilling restate block, confirmed.
5. Suggest the next step: [[mstack-requirements]] (multi-session) or [[mstack-build]] (same window).

## Open questions

1. Is a separate alias worth a command once the [[mstack-start]] offers grilling + glossary as two ticked steps?
2. Name: `grill-docs` vs `grill-with-docs` (Matt's name; would collide with the installed plugin until it is uninstalled).

## Related

[[Cluster - Grilling and Intent]] · [[mstack-deep-dive]] · [[mstack-glossary]] · [[mstack-requirements]] · [[mstack-flow-feature]] · [[mp-grill-me]]
