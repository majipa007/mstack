---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-prove-it-works
source_path: skills/principle-prove-it-works/SKILL.md
upstream_commit: b1fbf4b
lines: 11
phase: testing-verification
invocation: by-reference
tier: must
cluster: "[[Cluster - Definition of Done]]"
converges_into: ["[[mstack-principle-prove-it-works]]", "[[mstack-always-on]]", "[[mstack-ref-definition-of-done]]"]
tags: [skill, principle, pack/pstack, phase/testing-verification, tier/must]
updated: 26/11/2026
---

# principle-prove-it-works

> Before declaring done, verify against the real artefact; proxies, self-reports and "it compiles" do not count.

## What it does

Stops false "done" claims based on compilation, a green build, cached output, file mtimes or an agent's own report. The core "ending" principle across all three packs.

## When it fires

Never from its description (`disable-model-invocation: true`). Verification group of the index in `skills/poteto-mode/SKILL.md:59`. Trigger: after completing a task, before declaring done. Cited in `playbooks/refactoring.md:12`, `playbooks/session-pickup.md:9`, `playbooks/worktree-cleanup.md:4`; `docs/guide/06-verify-and-ship.md` is built around it. Steering phrase "prove it works" (`skills/poteto-help/SKILL.md:135`).

## How it works

1. Check the real thing: run the feature, read the actual value, inspect the diff.
2. Reject proxies (mtimes, self-reports, cached output, "it compiles").
3. When a check fails, suspect the observation method before the system.
4. Script the check when possible; a rerunnable comparison beats a one-time look.
5. Keep the output visible to the human; commit it only when the trail must be auditable.

## Notable ideas

- "Proxies (file mtimes, self-reports, cached output, "it compiles") do not count." (`skills/principle-prove-it-works/SKILL.md:9`)
- "When a check fails, suspect the observation method before the system." (`skills/principle-prove-it-works/SKILL.md:9`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Sharp, rarely stated idea: doubt the observation first | Short; leaves the how to verification skills (`create-verification-skill`) |
| Treats a prior agent's self-report as unproven | No definition of "the real thing" per project type |

## Convergence

**Decision:** adopt as the always-on definition-of-done rule (MUST; `00-SYNTHESIS.md` §4.2 and §5 row 16).

What goes where:
- **One-line L0 rule + handle "prove it"** → [[mstack-always-on]]: "Prove it works on the real artefact (run it, read the value, inspect the diff). Label claims measured / inferred / guess. Never hand the human a check you could run."
- **Full rule** → [[mstack-principle-prove-it-works]] (L3), also absorbing "script the check" from [[ps-principle-build-the-lever]].
- **Standing bar** → [[mstack-ref-definition-of-done]] pairs this with Osmani's DoD ("verified at runtime, not just compiled or typechecked").
- **Per-app verify skill** → offered by [[mstack-setup]] (from pstack `create-verification-skill`).

Pipeline role ([[mstack-start]]): every flow ends with a "prove it" step that is checked by default and should not be unticked; the initiator flags it if the user removes it.

## Related

- Same pack: [[ps-create-verification-skill]] · [[ps-principle-explain-the-number]] · [[ps-principle-build-the-lever]] · [[ps-interrogate]] · [[ps-playbook-session-pickup]] · [[ps-poteto-help]] · [[_pstack]]
- Cluster: [[Cluster - Definition of Done]]
- Same job elsewhere: [[ao-ref-definition-of-done]] · [[ao-test-driven-development]] · [[ao-browser-testing-with-devtools]] · [[ao-shipping-and-launch]] · [[mp-tdd]]
- mstack: [[mstack-principle-prove-it-works]] · [[mstack-always-on]] · [[mstack-ref-definition-of-done]] · [[mstack-setup]]
