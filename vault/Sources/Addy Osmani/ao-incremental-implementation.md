---
type: source-skill
author: Addy Osmani
pack: osmani
name: incremental-implementation
source_path: skills/incremental-implementation/SKILL.md
upstream_commit: e997ac5
lines: 249
phase: implementation
invocation: model
tier: nice
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[mstack-implement]]", "[[mstack-flow-feature]]", "[[mstack-always-on]]", "[[mstack-principle-sequence-verifiable-units]]", "[[mstack-principle-subtract-first]]", "[[mstack-ref-definition-of-done]]"]
tags: [skill, pack/osmani, phase/implementation, tier/nice]
updated: 26/11/2026
---

# incremental-implementation

> Build in thin vertical slices (implement, test, verify, commit, repeat) with written scope discipline and a Definition of Done as the final gate.

## What it does

The execution loop for any multi-file change. It picks a slicing strategy, applies seven implementation rules (0, 0.5, 1-5), runs a per-increment checklist and closes with the shared Definition of Done reference ([[ao-ref-definition-of-done]], shipped as a byte-identical copy in `references/shared/`).

## When it fires

Model-invoked. The description fires on "any feature or change that touches more than one file", on picking up the next task from a plan, on feature-flag rollouts and when "about to write a large amount of code at once". Soft threshold: more than ~100 lines before testing. When NOT: single-file, single-function changes. The router ([[ao-using-agent-skills]]) maps "Implementing code?" here.

## How it works

1. **Increment cycle:** Implement → Test → Verify → Commit → next slice ("carry forward, don't restart").
2. **Pick a slicing strategy:** vertical (default: DB + API + UI per slice), contract-first (Slice 0 is the types/OpenAPI contract, then backend and frontend in parallel against mocks), or risk-first (prove the riskiest piece in Slice 1).
3. **Apply the rules:** 0 Simplicity First, 0.5 Scope Discipline, 1 One Thing at a Time, 2 Keep It Compilable, 3 Feature Flags, 4 Safe Defaults, 5 Rollback-Friendly.
4. **Increment checklist** after each slice, using the repo's own commands (points to "Discover the Stack First" in [[ao-test-driven-development]]): tests, build, typecheck, lint, commit.
5. **Final gate:** the project-wide Definition of Done, separate from per-task acceptance criteria.

## Notable ideas

- Scope kept visible, not silent: "NOTICED BUT NOT TOUCHING: ... → Want me to create tasks for these?" (`skills/incremental-implementation/SKILL.md:129-132`)
- Anti-abstraction rule: "Three similar lines of code is better than a premature abstraction." (`skills/incremental-implementation/SKILL.md:113`)
- No reassurance re-runs: "After a successful run, don't repeat the same command unless the code has changed since" (`skills/incremental-implementation/SKILL.md:211`)
- Rollback hygiene: "Avoid deleting something in one commit and replacing it in the same commit — separate them" (`skills/incremental-implementation/SKILL.md:181`)
- SIMPLICITY CHECK pairs, e.g. "✗ Config-driven form builder for three forms / ✓ Three form components" (`:109-110`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Three named slicing strategies (vertical, contract-first, risk-first) | Overlaps heavily with [[ao-git-workflow-and-versioning]] (commit-per-slice and "one thing" appear in both) |
| Scope discipline as a visible output block | "~100 lines" is an unmeasured heuristic |
| Standing DoD separate from acceptance criteria, reused by planning and ship | Assumes a plan exists; no help finding slice boundaries in an existing codebase (MP seam vocabulary is stronger) |
| Rationalizations table + red flags target real agent habits (e.g. re-running a passing build) | Feature-flag example is a bare env var with no flag-removal step |

## Convergence

**Decision:** merge (graft). Not a base. [[mstack-implement]] takes its contract from [[ao-command-build]] (`/build auto`) and its execution discipline from pstack ([[ps-playbook-feature]], [[ps-principle-sequence-verifiable-units]]); this skill supplies specific rules (`00-SYNTHESIS.md` §5 row 6, `analysis/02` §6).

What goes where:
- **NOTICED BUT NOT TOUCHING** block → one-line L0 rule in [[mstack-always-on]] ("Out-of-scope findings → Noticed, not touching") and the per-slice reply format of [[mstack-implement]]. Offered tasks go to the local markdown issues.
- **Increment cycle + Keep It Compilable + one-thing-per-commit** → [[mstack-implement]] single-ticket mode and the build step of [[mstack-flow-feature]]. Keep-it-compilable is the default; fenced breakage only inside expand-contract (`analysis/06` C4).
- **Contract-first and risk-first slicing** → [[mstack-principle-sequence-verifiable-units]] as named options.
- **Rule 0 Simplicity First / SIMPLICITY CHECK** → [[mstack-principle-subtract-first]].
- **No-repeat-reassurance rule** → [[mstack-implement]] and [[mstack-tdd]] red flags.
- **Definition of Done final gate** → [[mstack-ref-definition-of-done]] (the reference itself is covered in [[ao-ref-definition-of-done]]).
- **Not carried:** the "Working with Agents" prompt template (the initiator writes the per-slice scope instead) and the bare env-var flag example.

Pipeline role ([[mstack-start]]): for a feature task the initiator proposes `implement (slice → test → verify → commit)` with the slicing strategy pre-selected (vertical by default, risk-first when a risky dependency is named); the user can switch strategy in the checklist.

## Related

- Same pack: [[ao-test-driven-development]] · [[ao-git-workflow-and-versioning]] · [[ao-planning-and-task-breakdown]] · [[ao-command-build]] · [[ao-ref-definition-of-done]] · [[ao-using-agent-skills]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Implementation]] · see also [[Cluster - Definition of Done]]
- Same job elsewhere: [[mp-implement]] · [[mp-implement-spec]] · [[ps-playbook-feature]] · [[ps-principle-sequence-verifiable-units]] · [[ps-principle-laziness-protocol]] · [[ps-principle-outcome-oriented-execution]]
- mstack: [[mstack-implement]] · [[mstack-flow-feature]] · [[mstack-always-on]] · [[mstack-ref-definition-of-done]]
