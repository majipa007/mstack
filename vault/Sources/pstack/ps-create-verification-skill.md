---
type: source-skill
author: Lauren Tan
pack: pstack
name: create-verification-skill
source_path: skills/create-verification-skill/SKILL.md
upstream_commit: b1fbf4b
lines: 44
phase: testing-verification
invocation: user-only
tier: must
cluster: "[[Cluster - Definition of Done]]"
converges_into: ["[[mstack-setup]]", "[[mstack-ref-definition-of-done]]", "[[mstack-principle-prove-it-works]]"]
tags: [skill, pack/pstack, phase/testing-verification, tier/must]
updated: 26/11/2026
---

# create-verification-skill

> Generate, and prove by running, a project-local `verify-<app>` skill that launches the real app, drives it like a user, captures evidence and cleans up, plus a per-feature map.

## What it does

A skill that writes another skill. It turns "prove it works on the real artefact" into infrastructure for a specific repo: Launch, Doctor, Drive, Evidence, Cleanup and Helpers sections, plus a `features/` map with one file per user-facing feature. Ships a 3-file feature-map example (`references/feature-map-example/`).

## When it fires

- `disable-model-invocation: true`. `/create-verification-skill`, "make a control skill for this repo", or when a project has no scripted way to prove UI/CLI/service behaviour.
- pstack's guide calls it the setup step that "pays off the most" (`docs/guide/01-setup.md:39`).

## How it works

1. Interview the repo, not the user: Surface, Run, Drive (existing harnesses first), Observe, Isolate. Fix a broken checkout first.
2. Generate `verify-<app>/SKILL.md` with frontmatter and sections Launch (ready = usable), Doctor (one read-only "worth driving?" check), Drive (real selectors, stable handles), Evidence (proof standards), Cleanup (kill only what you started, keep evidence), Helpers (executable, invocation shown).
3. Seed a feature map: README index plus 3-5 feature files with four fixed H2s: `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, `Gotchas`.
4. Prove it: launch → doctor → drive one feature → evidence → cleanup; confirm evidence survives cleanup. List every stand-in setup step the real target will not do.
5. Offer [[ps-maintain-verification-skill]].

## Notable ideas

- "A generated skill that was never executed is a draft, not a deliverable." (`skills/create-verification-skill/SKILL.md:40`)
- "You write the generator's output for the next agent, not for a human: it will be read cold, mid-task" (`skills/create-verification-skill/SKILL.md:9`)
- "Never weaken the journey to make it pass." (`skills/create-verification-skill/SKILL.md:36`)
- Proof standard: "exercise the real user path, not internal setters or test-only endpoints" (`skills/create-verification-skill/SKILL.md:30`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Verification as infrastructure; nobody else generates it | Hard-codes `.cursor/skills/` |
| Feature map makes "verified" mean every listed entry point | Large upfront effort |
| Doctor + "evidence survives cleanup" are sharp, reusable invariants | Quality depends on the repo having drivable surfaces |

## Convergence

**Decision: MUST. Becomes the "generate a verify skill" option of [[mstack-setup]] (L2).**

- Into [[mstack-setup]]: the five-question repo interview, the six generated sections, the feature-map contract (four H2s), and the mandatory end-to-end proof run. Output path changes to `.claude/skills/verify-<app>/`. Helpers follow InCorp_SG underscore naming (`verify_launch.sh`, `verify_doctor.sh`).
- Into [[mstack-ref-definition-of-done]]: the proof standards (real user path, action plus resulting state, side effects verified, observe what a dry-run actually skips).
- Into [[mstack-principle-prove-it-works]]: "a check never executed is a draft" and "never weaken the journey to make it pass".
- Initiator: when a project has a `verify-*` skill, every flow ends with a pre-ticked "drive the changed feature with verify-<app>" step; when it has none, the initiator offers "/mstack-setup verify" once.
- Compliance: generated skills must not embed production credentials or API keys; seed data uses placeholders ([Customer Name], [NRIC]). Flag any verify skill that targets a production instance for human review.

## Related

- pstack: [[ps-maintain-verification-skill]], [[ps-create-formal-verification-skill]], [[ps-principle-prove-it-works]], [[ps-setup-pstack]]
- Cluster: [[Cluster - Definition of Done]]
- Matt Pocock: no direct equivalent; nearest [[mp-setup-matt-pocock-skills]], [[mp-wizard]]
- Addy Osmani: [[ao-browser-testing-with-devtools]], [[ao-ref-definition-of-done]], [[ao-agent-test-engineer]]
- mstack: [[mstack-setup]], [[mstack-ref-definition-of-done]], [[mstack-principle-prove-it-works]], [[mstack-start]]
