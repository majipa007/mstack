---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-fix-root-causes
source_path: skills/principle-fix-root-causes/SKILL.md
upstream_commit: b1fbf4b
lines: 14
phase: debugging
invocation: by-reference
tier: must
cluster: "[[Cluster - Debugging]]"
converges_into: ["[[mstack-principle-fix-root-causes]]", "[[mstack-root-cause-analysis]]", "[[mstack-always-on]]"]
tags: [skill, principle, pack/pstack, phase/debugging, tier/must]
updated: 26/11/2026
---

# principle-fix-root-causes

> Fix the fault, not the place where it surfaced; a guard is a fix only when the state it handles is legitimate.

## What it does

Stops symptom patches: guards, retries, swallowed errors, clamped values and discarded state that hide a bug. Defines the root cause as the first place the system did something it should not do.

## When it fires

Never from its description (`disable-model-invocation: true`). Verification group of the index in `skills/poteto-mode/SKILL.md:60`. Trigger: "Apply when debugging." Cited in `skills/no-comments/SKILL.md:22`.

## How it works

1. Reproduce first.
2. Ask "why" until the answer is a wrong decision in the code; when stuck, instrument and read the actual state.
3. Legitimacy test: if the triggering state is legitimate, handle it where the code broke. If it should never exist, find what produced it.
4. Fix the pattern, not the instance: find every place with the same fault.
5. If the deciding fact took a deep dig, propose a cheap always-on signal that would have shown it at first look.

## Notable ideas

- "A guard is a fix only when the state it handles is legitimate." (`skills/principle-fix-root-causes/SKILL.md:3`, description)
- "Guards, retries, swallowed errors, clamped values, and discarded state are the usual ways to hide a bug." (`skills/principle-fix-root-causes/SKILL.md:12`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Legitimacy test for guards is precise and portable | Not a full loop; `figure-it-out` and the bug-fix playbook carry the procedure |
| "Cheap always-on signal" links debugging to observability | |

## Convergence

**Decision:** adopt (MUST, `00-SYNTHESIS.md` §4.2) and graft into the debugging base.

What goes where:
- **Full rule** → [[mstack-principle-fix-root-causes]] (L3).
- **Legitimacy test + "fix the pattern" + always-on signal step** → [[mstack-root-cause-analysis]], grafted onto Matt's `diagnosing-bugs` loop. Rejects Osmani's "Safe Fallback" except for legitimate states (`00-SYNTHESIS.md` §5 row 8).
- **One-line L0 rule + handle "root cause"** → [[mstack-always-on]] ("fix the first wrong decision, not the symptom").

Pipeline role ([[mstack-start]]): every [[mstack-flow-bug-fix]] variant includes diagnose with this gate; the "propose a signal" step can be offered as an optional checkbox for production bugs.

## Related

- Same pack: [[ps-principle-attack-the-premise]] · [[ps-principle-prove-it-works]] · [[ps-figure-it-out]] · [[ps-playbook-bug-fix]] · [[ps-no-comments]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Debugging]]
- Same job elsewhere: [[mp-diagnosing-bugs]] · [[ao-debugging-and-error-recovery]] · [[ao-observability-and-instrumentation]]
- mstack: [[mstack-principle-fix-root-causes]] · [[mstack-root-cause-analysis]] · [[mstack-always-on]] · [[mstack-flow-bug-fix]]
