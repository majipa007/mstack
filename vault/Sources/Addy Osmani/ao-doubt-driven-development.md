---
type: source-skill
author: Addy Osmani
pack: osmani
name: doubt-driven-development
source_path: skills/doubt-driven-development/SKILL.md
upstream_commit: e997ac5
lines: 245
phase: review
invocation: model
tier: must
cluster: "[[Cluster - Code Review]]"
converges_into: ["[[mstack-review-diff]]", "[[mstack-ref-orchestration]]", "[[mstack-flow-autonomous-run]]"]
tags: [skill, pack/osmani, phase/review, tier/must]
updated: 26/11/2026
---

# doubt-driven-development

> In-flight adversarial review: each non-trivial decision goes to a fresh-context reviewer that gets the artefact and contract, never the author's claim.

## What it does

A posture for high-stakes work. Before a decision stands, a fresh subagent biased to disprove reviews the smallest reviewable unit. Bounded to three cycles. Supporting file: `references/shared/orchestration-patterns.md` (endorsed fan-out patterns, persona anti-patterns, Claude Code subagent limits).

## When it fires

Model-invoked on high stakes: production auth, security logic, migrations, irreversible operations, unfamiliar code, "correctness matters more than speed". `/build auto` routes high-risk or irreversible tasks to it (auth/permissions, destructive migrations, payments, deletions, deploys, secrets, anything `git revert` cannot undo) and requires explicit sign-off ([[ao-command-build]]). Designed for the main session; never put it in a persona's `skills:`. Inside a subagent it should escalate to the user, with a flagged "degraded" self-questioning fallback as last resort. "Non-trivial" = adds branching, crosses a module boundary, asserts a property the compiler cannot check, depends on unseen context, or has irreversible blast radius.

## How it works

1. **CLAIM.** State it and why it matters in 2-3 lines.
2. **EXTRACT.** Smallest reviewable unit: artefact + contract; strip reasoning, keep contradicting evidence; decompose a 500-line PR first.
3. **DOUBT.** Spawn a fresh-context reviewer with a verbatim adversarial prompt; pass artefact + contract only. Offer a cross-model second opinion (Gemini / Codex CLI via stdin, read-only sandbox) every interactive cycle.
4. **RECONCILE** in order: contract misread → valid and actionable → valid trade-off (document) → noise (should the contract have said more?).
5. **STOP** when only trivial findings remain, after 3 cycles (escalate), or the user says ship. Too big for 3 cycles → back to step 2 and decompose.

## Notable ideas

- "**Pass ARTIFACT + CONTRACT only. Do NOT pass the CLAIM.** Handing the reviewer your conclusion biases it toward agreement." (`skills/doubt-driven-development/SKILL.md:108`)
- "If you can't write the claim that compactly, you have a vibe, not a decision." (`skills/doubt-driven-development/SKILL.md:73`)
- "**Doubt theater (checkable signal)**: ... zero findings were classified as actionable. You are validating, not doubting." (`skills/doubt-driven-development/SKILL.md:217`)
- "TDD's RED step is doubt made concrete — a failing test is a disproof attempt." (`skills/doubt-driven-development/SKILL.md:229`)
- "the user (or a slash command) is the orchestrator. Personas do not invoke other personas." (`skills/doubt-driven-development/references/shared/orchestration-patterns.md:5`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Claim withholding: unique bias control | Mandatory cross-model offer every cycle is friction; re-confirms the CLI each time |
| Contract-misread-first reconcile; doubt theater is checkable | Claude Code-centric (`agents/`, subagent rules) |
| Bounded loop that decomposes instead of extending | Overlaps post-hoc code review |
| Safe cross-model mechanics (stdin, read-only sandbox) | Costly if "non-trivial" is read loosely; branching covers most code |

## Convergence

**Decision:** MUST, merged into review rather than kept as its own skill (`00-SYNTHESIS.md` §4.3, §5 row 9; `analysis/03`: "merge with interrogate. Withhold the claim, and require a run for each finding").

What goes where:
- **Withhold the claim; artefact + contract only; contract-misread-first reconcile; doubt-theater flag; 3-cycle cap then decompose** → [[mstack-review-diff]] Correctness axis (with pstack `interrogate` run-proof and the AO mutation probe).
- **Orchestration doctrine** (user is the orchestrator, personas don't call personas, depth ≤ 1, parallel fan-out = several Agent calls in one turn) → [[mstack-ref-orchestration]].
- **"Can't undo with `git revert`" → doubt before proceeding** → [[mstack-flow-autonomous-run]] stop list, alongside the InCorp_SG pause list.
- **Cross-model second opinion** → opt-in only, never asked every cycle. Sending code to a non-Claude vendor is **third-party sharing: flag for PDPA / compliance review** (synthesis Q9).
- **Gap:** no in-flight (pre-commit, per-decision) doubt step survives as its own trigger; it now lives only at review time and in autonomous runs. Noted in [[Gaps]].

Pipeline role ([[mstack-start]]): a "doubt this decision" checkbox the initiator pre-checks on auth, migration, data-deletion and IaC/network pipelines; off by default elsewhere.

## Related

- Same pack: [[ao-code-review-and-quality]] · [[ao-agent-code-reviewer]] · [[ao-ref-orchestration-patterns]] · [[ao-command-build]] · [[ao-test-driven-development]] · [[ao-constraint-driven-development]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Code Review]]
- Same job elsewhere: [[ps-interrogate]] · [[ps-blast-radius]] · [[ps-show-me-your-work]] · [[ps-arena]] · [[mp-code-review]] · [[mp-implement-spec]]
- mstack: [[mstack-review-diff]] · [[mstack-interrogate]] · [[mstack-ref-orchestration]] · [[mstack-ref-worker]] · [[mstack-flow-autonomous-run]]
