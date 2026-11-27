---
type: cluster
name: Definition of Done
cluster_no: 16
members: ["[[ps-principle-prove-it-works]]", "[[ao-ref-definition-of-done]]", "[[ao-using-agent-skills]]", "[[ps-create-verification-skill]]", "[[ps-maintain-verification-skill]]", "[[ps-create-formal-verification-skill]]", "[[ps-maintain-formal-verification-skill]]", "[[ao-browser-testing-with-devtools]]", "[[ps-playbook-visual-parity]]"]
base: "[[ps-principle-prove-it-works]]"
target: ["[[mstack-principle-prove-it-works]]", "[[mstack-ref-definition-of-done]]", "[[mstack-always-on]]", "[[mstack-setup]]", "[[mstack-flow-visual-parity]]"]
tags: [cluster, cluster/definition-of-done, phase/testing-verification]
updated: 26/11/2026
---

# Cluster - Definition of Done

> All three packs agree "seems right" is not done. pstack states it as a one-line rule (prove it on the real artefact), Osmani as a standing checklist, and pstack alone builds verification as infrastructure (a generated `verify-<app>` skill). mstack takes all three, at three different layers.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| pstack | [[ps-principle-prove-it-works]] | 11 lines. Check the real thing; proxies don't count; suspect the observation first |
| Addy Osmani | [[ao-ref-definition-of-done]] | 67 lines. Standing project bar, separate from per-task acceptance criteria |
| Addy Osmani | [[ao-using-agent-skills]] | Core behaviour 6 "Verify, Don't Assume" points at the DoD |
| pstack | [[ps-create-verification-skill]] | 44 lines. Generate a `verify-<app>` skill that launches, drives and evidences the app; must be run once |
| pstack | [[ps-maintain-verification-skill]] | 39 lines. Keep that skill in sync as the app changes |
| pstack | [[ps-create-formal-verification-skill]] · [[ps-maintain-formal-verification-skill]] | Same idea for properties tests rarely reach (races, invariants) |
| Addy Osmani | [[ao-browser-testing-with-devtools]] | 319 lines. Runtime checks via Chrome DevTools MCP; web only |
| pstack | [[ps-playbook-visual-parity]] | 11 lines. Image-diff gate with anti-tampering rules |

## Side by side

| Element | [[ps-principle-prove-it-works]] | [[ao-ref-definition-of-done]] | [[ps-create-verification-skill]] |
|---|---|---|---|
| Shape | Rule | Checklist | Generated tool |
| Bar | Real artefact, not a proxy | Runtime-verified, tests, no regressions, docs, human approval | A command an agent can run to drive the app |
| Scope | Every claim | Every change, plus each task's own criteria | Per project |
| Cost | ~1 line always-on | Reference file, read at gates | One-off setup |
| Self-check | "suspect the observation method before the system" | n/a | "A generated skill that was never executed is a draft" |

Quotes:

- "Proxies (file mtimes, self-reports, cached output, "it compiles") do not count." (`skills/principle-prove-it-works/SKILL.md:9`, pstack)
- "verified at runtime, not just compiled or typechecked" (`references/definition-of-done.md:23`, Osmani)
- "A generated skill that was never executed is a draft, not a deliverable." (`skills/create-verification-skill/SKILL.md:40`, pstack)
- "Of everything in this guide, the verification skill pays off the most." (`docs/guide/01-setup.md:39`, pstack)

## Best base

[[ps-principle-prove-it-works]] as the always-on rule (short, no distinct trigger moment, so it is L0, not an L1 skill; analysis 06 C2). [[ao-ref-definition-of-done]] as the standing checklist that flows and PRs read at their final gate.

## Grafts

| Element | Source | Lands in |
|---|---|---|
| "Prove it works on the real artefact ... Label claims measured / inferred / guess. Never hand the human a check you could run." | [[ps-principle-prove-it-works]] + poteto-mode reply rules | [[mstack-always-on]] L0 line + [[mstack-principle-prove-it-works]] |
| AC vs DoD split: a task is done only when both pass | [[ao-ref-definition-of-done]] | [[mstack-ref-definition-of-done]] |
| "The human has reviewed and approved before merge or deploy" | [[ao-ref-definition-of-done]] | [[mstack-ref-definition-of-done]] + [[mstack-release-check]] |
| Offer to generate a `verify-<app>` skill; run it once before calling it done | [[ps-create-verification-skill]] | [[mstack-setup]] |
| Maintenance pass when the app drifts | [[ps-maintain-verification-skill]] | [[mstack-setup]] (re-run offer) |
| Formal verification offer for races/invariants | [[ps-create-formal-verification-skill]] | [[mstack-setup]] optional offer (NICE) |
| Zero-diff image gate; "No baseline, no parity claim" | [[ps-playbook-visual-parity]] | [[mstack-flow-visual-parity]] |
| InCorp_SG additions to the DoD: no secrets or customer PII in logs/output; PDPA items reviewed | InCorp_SG policy | [[mstack-ref-definition-of-done]] |

## Rejected

- A model-invoked `prove-it-works` skill: no distinct trigger moment; a rule is cheaper (06 C2).
- A `Stop` hook as a DoD gate: deterministic but costly to get right, and it edits harness config (human review). Not built by default.
- [[ao-browser-testing-with-devtools]] in core: web-only and needs an MCP server. Belongs to the optional web bundle (synthesis Q8), parked in [[Gaps]].

## Converges into

- [[mstack-always-on]]: the L0 prove-it line.
- [[mstack-principle-prove-it-works]] (L3): the full rule for pointers.
- [[mstack-ref-definition-of-done]] (L3): the checklist every flow's last step reads.
- [[mstack-setup]]: verification-skill factory.
- [[mstack-flow-visual-parity]] (L3).
- Gap G6 (success criteria → production telemetry) remains open: see [[Gaps]].

Initiator role ([[mstack-start]]): every flow ends with two locked rows, `- [x] Prove it on the real artefact` and `- [x] Definition of Done check`. The user can edit other steps but these two stay (open question 1). If the repo has no `verify-*` skill, the initiator adds `- [ ] Generate verify-<app> skill (one-off)` the first time.

## Open questions

1. Should DoD rows be un-removable in the initiator's checklist, or removable with a stated reason (pstack's `n/a: <reason>` pattern from the feature playbook)?
2. Does the DoD need per-stack variants (Bicep/Terraform: `what-if` output as the "runtime" proof)? Ties to G2 in [[Gaps]].
3. Is formal verification worth offering at all outside concurrency-heavy repos?

## Related

[[Cluster - TDD]] · [[Cluster - Code Review]] · [[Cluster - Performance]] · [[Cluster - Retro]] · [[_Matt Pocock]] · [[_pstack]] · [[_Addy Osmani]]
