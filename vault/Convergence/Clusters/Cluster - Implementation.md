---
type: cluster
name: Implementation
cluster_no: 6
members: ["[[mp-implement]]", "[[mp-implement-spec]]", "[[ao-incremental-implementation]]", "[[ao-command-build]]", "[[ps-playbook-feature]]", "[[ps-principle-sequence-verifiable-units]]", "[[ps-principle-outcome-oriented-execution]]", "[[ps-principle-never-block-on-the-human]]", "[[ps-playbook-autonomous-run]]"]
base: "[[ao-command-build]] (contract) + [[ps-playbook-feature]] (discipline)"
target: ["[[mstack-implement]]", "[[mstack-flow-feature]]", "[[mstack-flow-autonomous-run]]", "[[mstack-principle-sequence-verifiable-units]]", "[[mstack-ref-worker]]"]
tags: [cluster, cluster/implementation, phase/implementation]
updated: 26/11/2026
---

# Cluster - Implementation

> Turn tickets into committed, verified code. No single skill wins: Osmani supplies the autonomy **contract**, pstack the **execution discipline**, Matt the cadence line and whole-spec orchestration.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-implement]] | 17 lines. Fetch ticket, tdd at agreed seams, typecheck often, review, commit |
| Matt Pocock | [[mp-implement-spec]] | 42 lines. Work the ticket frontier: fresh implementer subagent per ticket in its own worktree, merger subagent, fixer after review |
| Addy Osmani | [[ao-incremental-implementation]] | 249 lines. Implement → test → verify → commit per slice; "Keep It Compilable"; NOTICED BUT NOT TOUCHING |
| Addy Osmani | [[ao-command-build]] | 45 lines. `/build` and `/build auto`: spec at known path, `Source spec:` stamp, one approval checkpoint, stop at anything `git revert` cannot undo |
| pstack | [[ps-playbook-feature]] | 21 lines. Own the design, delegate code-writing, throughput checkpoint, verify on the matching surface, small ordered commits |
| pstack | [[ps-principle-sequence-verifiable-units]] | Known-good state, one change, run the check, proceed; deliver in the order that proves the work |
| pstack | [[ps-principle-outcome-oriented-execution]] | Planned intermediate breakage is acceptable inside declared phase boundaries |
| pstack | [[ps-principle-never-block-on-the-human]] | Proceed on reversible work, present after; irreversible actions still confirm |
| pstack | [[ps-playbook-autonomous-run]] | "You own the exit condition": state a checkable predicate first, then drive to it without stopping |

The pstack delegate contract `worker.md` (pack root) also belongs here; it converges into [[mstack-ref-worker]].

## Side-by-side procedure

| Element | [[mp-implement]] | [[ao-command-build]] (`auto`) | [[ps-playbook-feature]] + [[ps-principle-sequence-verifiable-units]] |
|---|---|---|---|
| Entry | Fetch ticket, state its title | Spec at known path; plan carries `Source spec:`; mismatch stops | Trace subsystem, `architect` for shape |
| Approval | None | One checkpoint; hedged replies are **not** approval | Never block on reversible work |
| Cadence | Typecheck and single tests regularly, full suite once at the end | RED → GREEN → regression → build → commit per task | Known-good, one change, check, proceed |
| Commits | "Commit your work to the current branch" | One commit per task, never `git add -A` blindly | Rebase into small, ordered commits |
| Review | Calls code-review **before** commit | Separate `/review` | Review separation via delegation and `interrogate` |

Quotes:

- "Run typechecking regularly, single test files regularly, and the full test suite once at the end." (`skills/engineering/implement/SKILL.md:13`, Matt)
- "Treat hedged responses ("looks reasonable", "I guess") as **not** approved" (`.claude/commands/build.md:35`, Osmani)
- "known-good state, one change, run the check, proceed" (`skills/principle-sequence-verifiable-units/SKILL.md:11`, pstack)

Defect in the base candidate: [[mp-implement]] calls code-review before "Commit your work", but code-review diffs `<fixed-point>...HEAD` and fails on an empty diff. Fix: commit per slice first, review the range, fix findings, then make the final commit.

## Best base

Not one skill (resolution C4 in analysis/06). One user-only [[mstack-implement]] where:

- [[ao-command-build]] supplies the **contract**: Source-spec stamp, hedged-is-not-approval, stop at the `git revert` limit, stage only touched files.
- [[ps-playbook-feature]] + [[ps-principle-sequence-verifiable-units]] supply the **execution discipline**: verifiable units, review separation, delegation via [[mstack-ref-worker]].

## Grafts

| Element | Source | Lands in |
|---|---|---|
| Cadence line (typecheck/single tests often, full suite at end) | [[mp-implement]] | [[mstack-implement]] single-ticket mode |
| Per-task commit, stage only touched files | [[ao-command-build]] | [[mstack-implement]] |
| `NOTICED BUT NOT TOUCHING` block for out-of-scope findings | [[ao-incremental-implementation]] (Rule 0.5) | [[mstack-implement]] reply; L0 line in [[mstack-always-on]] |
| Whole-spec mode: frontier orchestration, worktree per ticket, merger subagent, one fresh fixer after review | [[mp-implement-spec]] | [[mstack-implement]] whole-spec mode |
| `Source spec:` stamp; hedged answers are not approval; stop on anything `git revert` cannot undo | [[ao-command-build]] | [[mstack-implement]] whole-spec mode; [[mstack-flow-autonomous-run]] |
| Throughput checkpoint (blocking steps, independent streams, shared state, smallest decomposition) | [[ps-playbook-feature]] | [[mstack-flow-feature]] |
| Verify on the matching surface; "Inconclusive" is not a pass | [[ps-playbook-feature]] | [[mstack-flow-feature]]; [[mstack-principle-prove-it-works]] |
| Per-unit bracket and proving delivery order | [[ps-principle-sequence-verifiable-units]] | [[mstack-principle-sequence-verifiable-units]] |
| Fenced intermediate breakage, only inside an expand-contract ticket sequence | [[ps-principle-outcome-oriented-execution]] | carve-out in [[mstack-principle-sequence-verifiable-units]] |
| Delegate contract ("The bar in your kickoff is the whole bar") | pstack `worker.md` | [[mstack-ref-worker]] |

## Rejected elements and why

- Review-before-commit order from [[mp-implement]]: produces an empty review diff.
- Fenced breakage as a default ([[ps-principle-outcome-oriented-execution]]): conflicts with Osmani's Rule 2 "Keep It Compilable". Default to Osmani; allow breakage only inside expand-contract, which already promises green only at the integrate ticket.
- Hard-coded model slugs in [[ps-playbook-feature]] (for example a default feature model): vendor churn; see [[Dropped]].
- Pure never-block autonomy during planning ([[ps-principle-never-block-on-the-human]]): resolved by phase. Planning asks, execution proceeds on reversible work, requirement ambiguity stops, and the InCorp_SG list always pauses (production credentials, API keys, live firewall/network rules, PDPA data handling).

## Converges into

- [[mstack-implement]] (L2, user-only), two modes: one ticket, whole spec.
- [[mstack-flow-feature]] and [[mstack-flow-autonomous-run]] (L3 flows the initiator instantiates).
- [[mstack-principle-sequence-verifiable-units]], [[mstack-ref-worker]], [[mstack-ref-definition-of-done]] (L3).

Initiator role ([[mstack-start]]): supplies `- [ ] Implement (one ticket | whole spec)` and `- [ ] Commit per slice`. Mode is pre-selected from what the earlier ticked steps produced (no tickets means one-ticket mode). For an overnight run, the initiator proposes [[mstack-flow-autonomous-run]] and lists the stop conditions as their own checkboxes.

## Open questions

1. Q5: pstack-style "don't ask before committing" autonomy for overnight runs, or always one approval checkpoint?
2. Should [[mstack-implement]] auto-call [[mstack-review-diff]] at the end, or leave review as a separate ticked step in the initiator's pipeline? Lean: separate step, pre-ticked.
3. Where does the executor plan (with file paths) live, and is it deleted after the run?

## Related

[[Cluster - Tickets]] · [[Cluster - TDD]] · [[Cluster - Code Review]] · [[Cluster - Definition of Done]] · [[Cluster - Handoff and Resume]] · [[_Matt Pocock]] · [[_pstack]] · [[_Addy Osmani]]
