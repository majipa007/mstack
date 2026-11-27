---
type: mstack-target
name: mstack-build
aliases: [build, implement, mstack-implement]
formerly: mstack-implement
layer: L2
status: built
invocation: user-only
sources: ["[[mp-implement]]", "[[mp-implement-spec]]", "[[ao-command-build]]", "[[ao-incremental-implementation]]", "[[ps-playbook-feature]]", "[[ps-principle-sequence-verifiable-units]]"]
cluster: "[[Cluster - Implementation]]"
tags: [mstack, layer/L2, status/built, phase/implementation]
updated: 27/11/2026
---

# mstack-build

> One orchestrator, two modes: one ticket in this window, or a whole spec worked frontier-first in parallel worktrees. Osmani supplies the contract, pstack the execution discipline, Matt the cadence and orchestration.

*Formerly `implement`. Origin: Matt Pocock's implement, Matt Pocock's implement-spec, Addy Osmani's command-build, Addy Osmani's incremental-implementation and others.*

> [!success] Built 27/11/2026
> A close port of `mattpocock_skills/skills/engineering/implement/SKILL.md`, in `skills/build/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

Matt's `implement` is 17 lines and reviews before committing, so the review diff is empty. Osmani's `/build auto` has the best autonomy contract. pstack's feature playbook makes review separation mandatory. This target merges them.

## Typed as / offered when

- Typed: `/mstack:build <ticket>` (one-ticket mode) or `/mstack:build --spec <path>` (whole-spec mode).
- Offered by [[mstack-start]] for M features (one ticket) and L features (whole spec).

## Built from

| Role | Source | What moves |
|---|---|---|
| Mode 1 | [[mp-implement]] | Cadence: "Run typechecking regularly, single test files regularly, and the full test suite once at the end." Fix the review-before-commit gap |
| Mode 2 | [[mp-implement-spec]] | Frontier orchestration, worktree per ticket, merger subagent, one fresh fixer after review |
| Contract | [[ao-command-build]] | Spec at a known path; `Source spec:` stamp; clean baseline; "Treat hedged responses ('looks reasonable', 'I guess') as **not** approved" (`AO/.claude/commands/build.md:35`); never `git add -A`; stop at anything `git revert` can't undo |
| Graft | [[ao-incremental-implementation]] | NOTICED BUT NOT TOUCHING (`:129`); keep it compilable |
| Graft | [[ps-playbook-feature]] | Throughput checkpoint; named data shape in every delegation |
| Principle | [[ps-principle-sequence-verifiable-units]] | Known-good state, one change, run the check → [[mstack-principle-sequence-verifiable-units]] |

## Steps sketch

1. Check the baseline: `git status` clean of unrelated work; spec at a known path (whole-spec mode).
2. One checkpoint approval. Hedged replies are not approval.
3. Per slice: [[mstack-test-first]] red → green, keep it compilable, commit touched files only.
4. Out-of-scope findings go to a NOTICED BUT NOT TOUCHING list.
5. Whole-spec mode: work the frontier, one worktree and one fresh subagent per ticket (brief starts with [[mstack-ref-worker]]), merger subagent integrates.
6. After all slices: [[mstack-review]] over the commit range; fix findings **before** the final commit.
7. Stop and ask on: a test that cannot pass, spec ambiguity, anything irreversible, or the InCorp_SG pause list.
8. Prove it on the real artefact; hand over to [[mstack-commit]].

Fenced breakage (pstack's outcome-oriented execution) is allowed only inside an expand-contract ticket sequence.

## Open questions

1. Q5: pstack-style autonomy for overnight runs, or always [[mstack-flow-autonomous-run]] for that?
2. Worktree cost and cleanup policy (pstack's worktree-cleanup playbook was dropped).
3. Does one-ticket mode really need a command, or is it just the [[mstack-start]]'s M-feature pipeline?

## Related

[[Cluster - Implementation]] · [[mstack-task-list]] · [[mstack-test-first]] · [[mstack-review]] · [[mstack-herd]] · [[mstack-flow-feature]] · [[mstack-flow-autonomous-run]] · [[mstack-ref-orchestration]]
