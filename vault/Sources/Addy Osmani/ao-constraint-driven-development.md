---
type: source-skill
author: Addy Osmani
pack: osmani
name: constraint-driven-development
source_path: skills/constraint-driven-development/SKILL.md
upstream_commit: e997ac5
lines: 319
phase: testing-verification
invocation: model
tier: must
cluster: "[[Cluster - Definition of Done]]"
converges_into: ["[[mstack-constraints]]", "[[mstack-review-diff]]", "[[mstack-flow-autonomous-run]]", "[[mstack-retro]]"]
tags: [skill, pack/osmani, phase/testing-verification, tier/must]
updated: 26/11/2026
---

# constraint-driven-development

> Writes the quality bar down as `CONSTRAINTS.md` (number + command per dimension) and guards the diff against agents quietly lowering it.

## What it does

Treats agent reward hacking (the cheapest road to green) as a first-class threat. Sets up the bar once, wires checks by cost to the lifecycle, and watches every diff for five bar-lowering moves. Supporting files: `references/floor-guard.md` (~170-line Node reference guard: diff from merge base, includes untracked files, exit 0/1/2, never prints matched text) and `scripts/quality-gate.mjs` (Semgrep/axe report gate, because those scanners "can exit 0 on findings").

## When it fires

Model-invoked: no written quality bar; "set up constraints" / "define our standards"; an agent keeps silencing checks or skipping tests; a threshold number is needed; before `/build auto` or any autonomous loop. Also `/constraints` with `check`, `guard`, `ratchet` ([[ao-command-constraints]]). Non-interactive: apply only the Floor and flag the rest for a human.

## How it works

1. **Detect before asking.** Stack, test runner, linters, coverage, CI; report in two lines.
2. **Four questions, each with a default** ("I don't know" is a complete answer): dimensions, block or warn, target or measure-and-hold, check-time budget. "Stop at four."
3. **Write `CONSTRAINTS.md`:** Floor; Enforced with numbers (Dimension | Rule | Checked by | Runs at); Measured, not yet enforced; Exceptions with owner and expiry. One line into AGENTS.md / CLAUDE.md.
4. **Install the de facto tool per dimension**; wire `check:fast` / `check:task` / `check:full`; prove each gate with a known violation, a clean control and a scanner error.
5. **Wire by cost:** BUILD <5 s changed files; VERIFY <90 s; REVIEW minutes; SHIP in CI. Scope to the diff.
6. **Guard the bar.** Watch for: threshold moved; test made easier; checker silenced; unfinished work; new exception.
7. **Ratchet** when there is no number: record today's value, refuse to get worse (default tolerance 0.5%).

## Notable ideas

- "Agents don't craft clever loopholes. They hit a red check and take the cheapest road to green." (`skills/constraint-driven-development/SKILL.md:213`)
- "Tightening the bar should be silent; loosening it should be loud." (`skills/constraint-driven-development/SKILL.md:221`)
- Circularity ranking External > Project > Suite: "Check that at least one external constraint is present." (`skills/constraint-driven-development/SKILL.md:231`)
- "A ratchet is the missing penalty, written down where the build can see it." (`skills/constraint-driven-development/SKILL.md:239`)
- "A threshold without a rationale gets deleted by the next person who hits it." (`skills/constraint-driven-development/SKILL.md:257`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Only systematic anti-reward-hacking defence in any pack (pstack has one-line guards only) | JS/TS heavy; long, opinionated toolchain |
| Guard needs nothing beyond `git diff` | Floor guard is regex-shallow (admitted) |
| Ratchets instead of aspirational thresholds; every default has a reason | A project-setup skill more than an every-session one |
| Checks placed by cost; exit 2 never read as 0 | Example hardcodes `@addy`; "Runs at" maps to Osmani's own `/build /test /review /ship` |

## Convergence

**Decision:** MUST (`00-SYNTHESIS.md` §4.3; `analysis/03` "the guard is cheap and belongs in review and in autonomous runs"). Split into a setup flow and a guard that runs even when no `CONSTRAINTS.md` exists.

What goes where:
- **Detect → four questions with defaults → `CONSTRAINTS.md` → install and prove gates → ratchet** → [[mstack-constraints]] (user-only `/constraints`, with `check` / `guard` / `ratchet`).
- **Five bar-lowering moves** → [[mstack-review-diff]] Standards axis (always checked on the diff) and [[mstack-retro]] (recurring moves become lints).
- **Guard before and during autonomous loops; "never relax the predicate"** → [[mstack-flow-autonomous-run]] and [[mstack-flow-hillclimb]].
- **Floor-guard contract** (merge base, untracked files, exit 0/1/2, never print matched text) → [[mstack-constraints]] reference; matched-text redaction also satisfies the InCorp_SG secret/PII rule.
- **External > Project > Suite ranking** → [[mstack-ref-definition-of-done]] note on what counts as evidence.
- **Gap:** non-JS stacks and Bicep/Terraform gates (e.g. `bicep lint`, `terraform validate`, `tflint`, `checkov`) have no defaults; logged in [[Gaps]] (G2, G9).

Pipeline role ([[mstack-start]]): "guard the bar" is a fixed, non-removable final check on every pipeline that touches tests or config; "set up constraints" is offered once per repo when no `CONSTRAINTS.md` exists and before any autonomous-run flow.

## Related

- Same pack: [[ao-command-constraints]] · [[ao-command-build]] · [[ao-ref-definition-of-done]] · [[ao-code-review-and-quality]] · [[ao-test-driven-development]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Definition of Done]] · [[Cluster - Code Review]]
- Same job elsewhere: [[ps-correct]] · [[ps-principle-prove-it-works]] · [[ps-create-verification-skill]] · [[ps-playbook-autonomous-run]] · [[ps-playbook-hillclimb]] · [[mp-retro]] · [[mp-code-review]]
- mstack: [[mstack-constraints]] · [[mstack-review-diff]] · [[mstack-flow-autonomous-run]] · [[mstack-retro]] · [[mstack-principle-encode-lessons-in-structure]]
