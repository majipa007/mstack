---
type: convergence
title: Convergence Map
tags: [convergence, map]
updated: 26/11/2026
---

# Convergence Map

> Every source item from the three packs, and where it lands in mstack. Draft: target names are open to renaming (see [[Open Questions]]).

## How to read this

- **173 source items**, derived with `timeout 10 find` over the read-only clones (MP `6f7f783`, pstack `b1fbf4b`, AO `e997ac5`). A script checks that every SKILL.md, playbook, agent, command and reference file has exactly one row.
- **Phase** uses the vault phase vocabulary. **Tier** is the research verdict on the item itself (must / nice / drop). An item can be tier `drop` as a standalone skill and still have one idea grafted somewhere.
- **Decision**:
  - `adopt`: this item is the base of the target.
  - `merge`: folded in whole (alias, sibling mode or peer merge).
  - `graft`: specific parts only go into a target whose base is elsewhere.
  - `reference`: kept as a plain file the target reads by pointer.
  - `delegate`: a Claude Code built-in already covers it ([[Delegated to Built-ins]]).
  - `drop`: not adopted ([[Dropped]]).
- Each source note's **Convergence** section says exactly which parts move. Pack overviews: [[_Matt Pocock]], [[_pstack]], [[_Addy Osmani]]. Related: [[Common Ground]], [[Gaps]], [[Layers]], [[Pack Comparison]].

## Totals

| Pack | Items | adopt | merge | graft | reference | delegate | drop |
|---|---|---|---|---|---|---|---|
| Matt Pocock | 39 | 14 | 6 | 6 | 2 | 0 | 11 |
| pstack (Lauren Tan) | 86 | 27 | 16 | 25 | 5 | 0 | 13 |
| Addy Osmani | 48 | 6 | 8 | 14 | 10 | 2 | 8 |
| **All** | **173** | **47** | **30** | **45** | **17** | **2** | **32** |

## Matt Pocock

Overview: [[_Matt Pocock]]

### Matt Pocock: Skills (39)

| Source note | Pack | Phase | Tier | Decision | Target | What moves |
|---|---|---|---|---|---|---|
| [[mp-ask-matt]] | mattpocock | meta-routing | nice | merge | [[mstack-start]] | Flow map + phase-boundary tree become the initiator's flow catalogue |
| [[mp-chief-of-staff]] | mattpocock | learning-retro | drop | drop | [[Dropped]] | Beta; 'dated, commit-pinned claims' idea goes to handoff |
| [[mp-claude-handoff]] | mattpocock | learning-retro | drop | merge | [[mstack-handoff]] | Becomes `--bg` option |
| [[mp-code-review]] | mattpocock | review | must | adopt | [[mstack-review]] | Base: Standards + Spec axes in separate sub-agents |
| [[mp-codebase-design]] | mattpocock | design | must | reference | [[mstack-glossary]] | Deletion test, two-adapter rule, design-it-twice as a reference file |
| [[mp-diagnosing-bugs]] | mattpocock | debugging | must | adopt | [[mstack-root-cause-analysis]] | Base: loop-first gate |
| [[mp-domain-modeling]] | mattpocock | design | must | adopt | [[mstack-glossary]] | Base: GLOSSARY + 3-part ADR gate |
| [[mp-git-guardrails-claude-code]] | mattpocock | shipping-ops | nice | reference | [[mstack-setup]] | Optional L4 hook offered by setup; human review |
| [[mp-grill-me]] | mattpocock | ideation | must | merge | [[mstack-deep-dive]] | User alias over the primitive |
| [[mp-grill-with-docs]] | mattpocock | ideation | nice | adopt | [[mstack-grill-docs]] | Alias over grilling + domain-model |
| [[mp-grilling]] | mattpocock | ideation | must | adopt | [[mstack-deep-dive]] | Base: frontier rounds, facts vs decisions |
| [[mp-handoff]] | mattpocock | learning-retro | nice | adopt | [[mstack-handoff]] | Base handoff writer |
| [[mp-implement]] | mattpocock | implementation | nice | merge | [[mstack-build]] | One-ticket mode; fix review-findings-before-commit gap |
| [[mp-implement-spec]] | mattpocock | implementation | nice | merge | [[mstack-build]] | Whole-spec mode: frontier, worktrees, merger |
| [[mp-improve-codebase-architecture]] | mattpocock | design | nice | graft | [[mstack-glossary]] | Deepening survey as an optional mode (closest target) |
| [[mp-loop-me]] | mattpocock | ideation | drop | drop | [[Dropped]] | Beta |
| [[mp-migrate-to-shoehorn]] | mattpocock | domain-specific | drop | drop | [[Dropped]] | Single-library one-off |
| [[mp-pr]] | mattpocock | shipping-ops | must | adopt | [[mstack-commit]] | Base: evidence tiers, one-way/two-way door |
| [[mp-prototype]] | mattpocock | design | must | adopt | [[mstack-proof-of-concept]] | Base: liftable logic module, UI variants on a real route |
| [[mp-research]] | mattpocock | ideation | must | graft | [[mstack-check-docs]] | Background, cited research file (see note 1) |
| [[mp-retro]] | mattpocock | learning-retro | must | adopt | [[mstack-lessons]] | Stage 1 (find): 7 categories, mechanical -> check |
| [[mp-scaffold-exercises]] | mattpocock | domain-specific | drop | drop | [[Dropped]] | Course-specific |
| [[mp-setup-matt-pocock-skills]] | mattpocock | meta-routing | nice | merge | [[mstack-setup]] | Update-in-place pointer block |
| [[mp-setup-pre-commit]] | mattpocock | shipping-ops | drop | drop | [[Dropped]] | JS-only one-off setup |
| [[mp-setup-ts-deep-modules]] | mattpocock | design | drop | drop | [[Dropped]] | TS-only beta; 'prove the guard bites' idea kept in principle |
| [[mp-software-factory]] | mattpocock | meta-routing | drop | drop | [[Dropped]] | Beta, author-specific |
| [[mp-tdd]] | mattpocock | testing-verification | must | adopt | [[mstack-test-first]] | Base body: seams, refactor out of the loop |
| [[mp-teach]] | mattpocock | learning-retro | drop | drop | [[Dropped]] | Multi-session course tutor; personal |
| [[mp-to-questionnaire]] | mattpocock | spec-planning | nice | graft | [[mstack-deep-dive]] | 'A stakeholder can answer this' branch |
| [[mp-to-spec]] | mattpocock | spec-planning | must | adopt | [[mstack-requirements]] | Base spec template |
| [[mp-to-tickets]] | mattpocock | spec-planning | must | adopt | [[mstack-task-list]] | Base: vertical slices, blocking edges |
| [[mp-triage]] | mattpocock | spec-planning | nice | graft | [[mstack-task-list]] | `.out-of-scope/` rejection record (closest target) |
| [[mp-wait-what]] | mattpocock | writing | nice | graft | [[mstack-humanize]] | Plain re-pitch mode (closest target) |
| [[mp-wayfinder]] | mattpocock | spec-planning | nice | adopt | [[mstack-decision-map]] | Multi-session decision map |
| [[mp-wizard]] | mattpocock | shipping-ops | nice | graft | [[mstack-release-check]] | Human-only steps (closest target); credentials need human review |
| [[mp-writing-beats]] | mattpocock | writing | drop | drop | [[Dropped]] | Beta, personal writing |
| [[mp-writing-for-agents]] | mattpocock | meta-routing | nice | adopt | [[mstack-write-for-ai]] | Base |
| [[mp-writing-fragments]] | mattpocock | writing | drop | drop | [[Dropped]] | Beta, personal writing |
| [[mp-writing-shape]] | mattpocock | writing | drop | drop | [[Dropped]] | Beta, personal writing |

## pstack (Lauren Tan)

Overview: [[_pstack]]

### pstack (Lauren Tan): Skills (38)

| Source note | Pack | Phase | Tier | Decision | Target | What moves |
|---|---|---|---|---|---|---|
| [[ps-architect]] | pstack | design | nice | graft | [[mstack-glossary]] | Two shapes + three tie-breakers |
| [[ps-arena]] | pstack | design | must | adopt | [[mstack-compare-options]] | Base + graft; judge collapses to Claude in Claude Code |
| [[ps-automate-me]] | pstack | meta-routing | nice | graft | [[mstack-start]] | Learn the user's habitual pipelines; reads transcripts (PDPA) |
| [[ps-benchmark-checklist]] | pstack | testing-verification | must | adopt | [[mstack-kpi]] | Base: limiter question, A/B alternation |
| [[ps-blast-radius]] | pstack | review | must | adopt | [[mstack-impact-check]], [[mstack-review]] | Evidence ladder also grafted into review |
| [[ps-bro]] | pstack | writing | drop | drop | [[Dropped]] | Covered by wait-what graft |
| [[ps-correct]] | pstack | learning-retro | must | merge | [[mstack-lessons]] | Stage 2: enforcement ladder + proof on history |
| [[ps-create-formal-verification-skill]] | pstack | testing-verification | nice | reference | [[mstack-setup]] | Optional generator offered by setup |
| [[ps-create-verification-skill]] | pstack | testing-verification | must | graft | [[mstack-setup]] | `verify-<app>` factory offered by setup |
| [[ps-figure-it-out]] | pstack | implementation | nice | adopt | [[mstack-figure-it-out]] | Custom playbook generator |
| [[ps-how]] | pstack | learning-retro | nice | graft | [[mstack-check-docs]] | Small 'understand' extra (G8) |
| [[ps-in-your-own-words]] | pstack | ideation | drop | merge | [[mstack-always-on]] | Restate-the-goal L0 line |
| [[ps-interrogate]] | pstack | review | must | adopt | [[mstack-stress-test]], [[mstack-review]] | Run-proof also becomes review's Correctness axis |
| [[ps-ketchup]] | pstack | writing | nice | graft | [[mstack-flow-autonomous-run]] | Catch-up reply after long runs (closest target) |
| [[ps-ketchup-video]] | pstack | writing | drop | drop | [[Dropped]] | Video rendering; Cursor tooling |
| [[ps-maintain-formal-verification-skill]] | pstack | testing-verification | nice | reference | [[mstack-setup]] | Optional |
| [[ps-maintain-verification-skill]] | pstack | testing-verification | nice | reference | [[mstack-setup]] | Optional |
| [[ps-make-bot-ui]] | pstack | domain-specific | drop | drop | [[Dropped]] | Cursor bot UI only |
| [[ps-no-comments]] | pstack | review | drop | drop | [[Dropped]] | Opinionated; one review rule at most |
| [[ps-poteto-help]] | pstack | meta-routing | drop | graft | [[mstack-start]] | 'Answer and hand back'; read before quoting |
| [[ps-poteto-mode]] | pstack | meta-routing | must | merge | [[mstack-start]], [[mstack-always-on]] | Task-type routing -> initiator; principle index -> L0 |
| [[ps-recall]] | pstack | learning-retro | nice | adopt | [[mstack-catch-up]] | PDPA-flagged: reads transcripts |
| [[ps-reflect]] | pstack | learning-retro | nice | merge | [[mstack-lessons]] | Six-month filter step |
| [[ps-reframe]] | pstack | ideation | nice | graft | [[mstack-improve-prompt]] | Vocabulary rewrite (closest target) |
| [[ps-reproduce-and-fix-issues]] | pstack | debugging | drop | drop | [[Dropped]] | Cursor-only benny automation |
| [[ps-setup-benny]] | pstack | meta-routing | drop | drop | [[Dropped]] | Cursor-only benny automation |
| [[ps-setup-pstack]] | pstack | meta-routing | drop | drop | [[Dropped]] | Model slugs rot |
| [[ps-sharpen]] | pstack | ideation | nice | adopt | [[mstack-improve-prompt]] | Also 'deepen' round in grilling |
| [[ps-show-me-your-work]] | pstack | implementation | nice | graft | [[mstack-figure-it-out]] | Decision trail format |
| [[ps-statechart]] | pstack | design | nice | drop | [[Dropped]] | Heavy external tool; optional later |
| [[ps-swarm]] | pstack | implementation | nice | adopt | [[mstack-herd]] | Costly fan-out |
| [[ps-tdd]] | pstack | testing-verification | nice | graft | [[mstack-test-first]] | 'Fail for the intended reason', 'no new test over a bad test' |
| [[ps-teach]] | pstack | learning-retro | nice | graft | [[mstack-check-docs]] | Explain-this-code extra (closest target, G8) |
| [[ps-technical-writing]] | pstack | writing | nice | merge | [[mstack-humanize]] | Human-facing writing |
| [[ps-triage-issue-reports]] | pstack | spec-planning | drop | drop | [[Dropped]] | Cursor-only benny automation |
| [[ps-typescript-best-practices]] | pstack | domain-specific | drop | drop | [[Dropped]] | Could return as a path-scoped rule |
| [[ps-unslop]] | pstack | writing | nice | adopt | [[mstack-humanize]] | Base |
| [[ps-why]] | pstack | learning-retro | nice | graft | [[mstack-check-docs]], [[mstack-root-cause-analysis]] | Regression history from the record |

### pstack (Lauren Tan): Principles (24)

| Source note | Pack | Phase | Tier | Decision | Target | What moves |
|---|---|---|---|---|---|---|
| [[ps-principle-attack-the-premise]] | pstack | principle | must | adopt | [[mstack-principle-attack-the-premise]] |  |
| [[ps-principle-boundary-discipline]] | pstack | principle | nice | merge | [[mstack-principle-data-shape-and-boundaries]] |  |
| [[ps-principle-build-the-lever]] | pstack | principle | must | merge | [[mstack-principle-encode-lessons-in-structure]] | Closest target; see note 2 |
| [[ps-principle-encode-lessons-in-structure]] | pstack | principle | must | adopt | [[mstack-principle-encode-lessons-in-structure]] | Rule must move into the body |
| [[ps-principle-exhaust-the-design-space]] | pstack | principle | nice | graft | [[mstack-proof-of-concept]] | 2-3 competing prototypes |
| [[ps-principle-experience-first]] | pstack | principle | nice | graft | [[mstack-proof-of-concept]] | Closest target |
| [[ps-principle-explain-the-number]] | pstack | principle | must | adopt | [[mstack-principle-explain-the-number]], [[mstack-kpi]] |  |
| [[ps-principle-fix-root-causes]] | pstack | principle | must | adopt | [[mstack-principle-fix-root-causes]] |  |
| [[ps-principle-foundational-thinking]] | pstack | principle | nice | merge | [[mstack-principle-data-shape-and-boundaries]] |  |
| [[ps-principle-guard-the-context-window]] | pstack | principle | nice | merge | [[mstack-ref-orchestration]] | Route bulk to subagents |
| [[ps-principle-laziness-protocol]] | pstack | principle | nice | merge | [[mstack-principle-subtract-first]] |  |
| [[ps-principle-make-operations-idempotent]] | pstack | principle | nice | graft | [[mstack-ref-idempotency]] |  |
| [[ps-principle-migrate-callers-then-delete-legacy-apis]] | pstack | principle | nice | merge | [[mstack-principle-subtract-first]] |  |
| [[ps-principle-minimize-reader-load]] | pstack | principle | must | adopt | [[mstack-principle-minimize-reader-load]] |  |
| [[ps-principle-model-the-domain]] | pstack | principle | must | adopt | [[mstack-principle-data-shape-and-boundaries]] | Base of the merged leaf |
| [[ps-principle-never-block-on-the-human]] | pstack | principle | nice | merge | [[mstack-always-on]], [[mstack-ref-worker]] | Ask-vs-proceed by phase |
| [[ps-principle-outcome-oriented-execution]] | pstack | principle | nice | merge | [[mstack-principle-sequence-verifiable-units]] | Carve-out for planned rewrites |
| [[ps-principle-prove-it-works]] | pstack | principle | must | adopt | [[mstack-principle-prove-it-works]], [[mstack-always-on]] |  |
| [[ps-principle-redesign-from-first-principles]] | pstack | principle | nice | merge | [[mstack-principle-data-shape-and-boundaries]] | Closest target |
| [[ps-principle-separate-before-serializing-shared-state]] | pstack | principle | must | adopt | [[mstack-principle-separate-before-serializing]] |  |
| [[ps-principle-sequence-verifiable-units]] | pstack | principle | must | adopt | [[mstack-principle-sequence-verifiable-units]] |  |
| [[ps-principle-subtract-before-you-add]] | pstack | principle | must | adopt | [[mstack-principle-subtract-first]] | Base of the merged leaf |
| [[ps-principle-test-behavior-not-implementation]] | pstack | principle | must | adopt | [[mstack-principle-test-behavior]] |  |
| [[ps-principle-type-system-discipline]] | pstack | principle | nice | merge | [[mstack-principle-data-shape-and-boundaries]] |  |

### pstack (Lauren Tan): Playbooks (22)

| Source note | Pack | Phase | Tier | Decision | Target | What moves |
|---|---|---|---|---|---|---|
| [[ps-playbook-authoring-a-skill]] | pstack | meta-routing | nice | merge | [[mstack-write-for-ai]] |  |
| [[ps-playbook-autonomous-run]] | pstack | implementation | nice | adopt | [[mstack-flow-autonomous-run]] | Exit predicate; never relax it |
| [[ps-playbook-autopilot-full]] | pstack | shipping-ops | drop | graft | [[mstack-flow-autonomous-run]] | Principles only: one owner per PR, independent verifier |
| [[ps-playbook-autopilot-stack]] | pstack | shipping-ops | drop | graft | [[mstack-flow-autonomous-run]] | Principles only |
| [[ps-playbook-babysit]] | pstack | shipping-ops | nice | graft | [[mstack-release-check]] | Closest target; overlaps the built-in PR watcher |
| [[ps-playbook-bug-fix]] | pstack | debugging | must | adopt | [[mstack-flow-bug-fix]] |  |
| [[ps-playbook-eval]] | pstack | testing-verification | nice | graft | [[mstack-kpi]] | Blinding rules (closest target) |
| [[ps-playbook-feature]] | pstack | implementation | must | adopt | [[mstack-flow-feature]] |  |
| [[ps-playbook-hillclimb]] | pstack | testing-verification | must | adopt | [[mstack-flow-hillclimb]], [[mstack-kpi]] |  |
| [[ps-playbook-investigation]] | pstack | learning-retro | nice | graft | [[mstack-check-docs]] | Output structure (closest target, G8) |
| [[ps-playbook-multi-phase-plan]] | pstack | spec-planning | nice | adopt | [[mstack-flow-multi-phase-plan]] |  |
| [[ps-playbook-opening-a-pr]] | pstack | shipping-ops | nice | graft | [[mstack-commit]] | Title format, 40-line cap, Why first |
| [[ps-playbook-pause-safely]] | pstack | learning-retro | nice | adopt | [[mstack-flow-pause-safely]], [[mstack-handoff]] | `wip:` commit step |
| [[ps-playbook-perf-issue]] | pstack | debugging | nice | graft | [[mstack-kpi]] | Seven performance mantras |
| [[ps-playbook-prototype]] | pstack | design | nice | graft | [[mstack-proof-of-concept]] | 'No decision, no prototype', switcher |
| [[ps-playbook-refactoring]] | pstack | implementation | nice | graft | [[mstack-principle-subtract-first]] | Closest target; candidate `mstack-flow-refactor` (see note 3) |
| [[ps-playbook-runtime-forensics]] | pstack | debugging | nice | reference | [[mstack-root-cause-analysis]] |  |
| [[ps-playbook-session-pickup]] | pstack | learning-retro | nice | graft | [[mstack-handoff]] | Resume side, with re-verify rule |
| [[ps-playbook-shipping]] | pstack | shipping-ops | nice | graft | [[mstack-release-check]] | Verification separation, patch-id rule |
| [[ps-playbook-trace-forensics]] | pstack | debugging | nice | reference | [[mstack-root-cause-analysis]], [[mstack-kpi]] |  |
| [[ps-playbook-visual-parity]] | pstack | testing-verification | nice | adopt | [[mstack-flow-visual-parity]] | Only if doing frontend work |
| [[ps-playbook-worktree-cleanup]] | pstack | shipping-ops | drop | drop | [[Dropped]] | Deletes user state; macOS-specific |

### pstack (Lauren Tan): Agents (2)

| Source note | Pack | Phase | Tier | Decision | Target | What moves |
|---|---|---|---|---|---|---|
| [[ps-agent-comment-sicko]] | pstack | review | drop | drop | [[Dropped]] | Persona voice |
| [[ps-agent-poteto-agent]] | pstack | meta-routing | drop | drop | [[Dropped]] | Idea survives as the worker.md kickoff line |

## Addy Osmani

Overview: [[_Addy Osmani]]

### Addy Osmani: Skills (26)

| Source note | Pack | Phase | Tier | Decision | Target | What moves |
|---|---|---|---|---|---|---|
| [[ao-accessibility-engineering]] | osmani | domain-specific | nice | drop | [[Dropped]] | Optional web bundle (Q8) |
| [[ao-api-and-interface-design]] | osmani | design | nice | reference | [[mstack-glossary]], [[mstack-ref-idempotency]] | Hyrum's law, idempotency |
| [[ao-browser-testing-with-devtools]] | osmani | testing-verification | nice | drop | [[Dropped]] | Optional web bundle (Q8) |
| [[ao-ci-cd-and-automation]] | osmani | shipping-ops | drop | reference | [[mstack-release-check]] | Folded into ship; GitHub Actions only (G2) |
| [[ao-code-review-and-quality]] | osmani | review | must | graft | [[mstack-review]] | Mutation probe, false-positive filter, severity, pre-existing labels |
| [[ao-code-simplification]] | osmani | review | nice | delegate | [[Delegated to Built-ins]] | Built-in /simplify |
| [[ao-constraint-driven-development]] | osmani | spec-planning | must | adopt | [[mstack-quality-bar]] | Guard + ratchets; guard also used by review-diff |
| [[ao-context-engineering]] | osmani | meta-routing | nice | graft | [[mstack-handoff]], [[mstack-setup]] | Restartable boundary (5 items) |
| [[ao-debugging-and-error-recovery]] | osmani | debugging | nice | graft | [[mstack-root-cause-analysis]] | Untrusted error output, non-repro tree |
| [[ao-deprecation-and-migration]] | osmani | shipping-ops | nice | reference | [[mstack-task-list]] | Expand/contract, strangler |
| [[ao-documentation-and-adrs]] | osmani | writing | nice | graft | [[mstack-glossary]] | Match existing convention; supersede, don't delete |
| [[ao-doubt-driven-development]] | osmani | review | must | graft | [[mstack-review]] | Withhold the claim; doubt-theater flag |
| [[ao-frontend-ui-engineering]] | osmani | domain-specific | nice | drop | [[Dropped]] | Optional web bundle (Q8) |
| [[ao-git-workflow-and-versioning]] | osmani | shipping-ops | nice | graft | [[mstack-commit]] | Commit discipline, DIDN'T TOUCH list |
| [[ao-idea-refine]] | osmani | ideation | nice | graft | [[mstack-deep-dive]] | 'Not Doing' list (optional) |
| [[ao-incremental-implementation]] | osmani | implementation | nice | graft | [[mstack-build]], [[mstack-always-on]] | NOTICED BUT NOT TOUCHING |
| [[ao-interview-me]] | osmani | ideation | nice | graft | [[mstack-deep-dive]] | Fake-yes list, stop test, Out-of-scope restate |
| [[ao-observability-and-instrumentation]] | osmani | shipping-ops | nice | reference | [[mstack-release-check]] | Anchor for G6 |
| [[ao-performance-optimization]] | osmani | testing-verification | nice | graft | [[mstack-kpi]] | Keep/revert ledger, 'Neutral is a revert' |
| [[ao-planning-and-task-breakdown]] | osmani | spec-planning | nice | graft | [[mstack-task-list]] | Never overwrite plan, 'and'-in-title split, risk-first |
| [[ao-security-and-hardening]] | osmani | review | must | adopt | [[mstack-ref-security]] | Plus InCorp_SG overlay |
| [[ao-shipping-and-launch]] | osmani | shipping-ops | nice | graft | [[mstack-release-check]] | Rollback thresholds, staged rollout |
| [[ao-source-driven-development]] | osmani | implementation | must | adopt | [[mstack-check-docs]] | Base (see note 1) |
| [[ao-spec-driven-development]] | osmani | spec-planning | nice | graft | [[mstack-requirements]] | Assumptions, Always/Ask first/Never, delta specs |
| [[ao-test-driven-development]] | osmani | testing-verification | must | graft | [[mstack-test-first]] | Eval-tuned description, Prove-It, Discover the Stack |
| [[ao-using-agent-skills]] | osmani | meta-routing | nice | merge | [[mstack-always-on]] | Six core behaviours; router part dropped |

### Addy Osmani: Agents (5)

| Source note | Pack | Phase | Tier | Decision | Target | What moves |
|---|---|---|---|---|---|---|
| [[ao-agent-accessibility-auditor]] | osmani | review | drop | drop | [[Dropped]] | Web bundle |
| [[ao-agent-code-reviewer]] | osmani | review | nice | reference | [[mstack-release-check]] | Leaf reviewer in ship fan-out |
| [[ao-agent-security-auditor]] | osmani | review | nice | reference | [[mstack-release-check]] | Leaf reviewer in ship fan-out |
| [[ao-agent-test-engineer]] | osmani | testing-verification | nice | reference | [[mstack-release-check]] | Leaf reviewer in ship fan-out |
| [[ao-agent-web-performance-auditor]] | osmani | review | drop | drop | [[Dropped]] | Web bundle |

### Addy Osmani: Slash commands (10)

| Source note | Pack | Phase | Tier | Decision | Target | What moves |
|---|---|---|---|---|---|---|
| [[ao-command-a11y]] | osmani | review | drop | drop | [[Dropped]] | Web bundle |
| [[ao-command-build]] | osmani | implementation | must | merge | [[mstack-build]], [[mstack-flow-autonomous-run]] | `/build auto` contract |
| [[ao-command-code-simplify]] | osmani | review | nice | delegate | [[Delegated to Built-ins]] | Built-in /simplify |
| [[ao-command-constraints]] | osmani | spec-planning | must | merge | [[mstack-quality-bar]] |  |
| [[ao-command-plan]] | osmani | spec-planning | nice | merge | [[mstack-task-list]] |  |
| [[ao-command-review]] | osmani | review | nice | merge | [[mstack-review]] | Name clashes with built-in |
| [[ao-command-ship]] | osmani | shipping-ops | must | adopt | [[mstack-release-check]] | Base: fan-out to GO/NO-GO |
| [[ao-command-spec]] | osmani | spec-planning | nice | merge | [[mstack-requirements]] |  |
| [[ao-command-test]] | osmani | testing-verification | nice | merge | [[mstack-test-first]] |  |
| [[ao-command-webperf]] | osmani | review | drop | drop | [[Dropped]] | Web bundle |

### Addy Osmani: References (7)

| Source note | Pack | Phase | Tier | Decision | Target | What moves |
|---|---|---|---|---|---|---|
| [[ao-ref-accessibility-checklist]] | osmani | review | drop | drop | [[Dropped]] | Web bundle |
| [[ao-ref-definition-of-done]] | osmani | testing-verification | must | adopt | [[mstack-ref-definition-of-done]] |  |
| [[ao-ref-observability-checklist]] | osmani | shipping-ops | nice | reference | [[mstack-release-check]] |  |
| [[ao-ref-orchestration-patterns]] | osmani | meta-routing | must | adopt | [[mstack-ref-orchestration]] |  |
| [[ao-ref-performance-checklist]] | osmani | testing-verification | nice | reference | [[mstack-kpi]] |  |
| [[ao-ref-security-checklist]] | osmani | review | must | merge | [[mstack-ref-security]] |  |
| [[ao-ref-testing-patterns]] | osmani | testing-verification | nice | reference | [[mstack-test-first]], [[mstack-principle-test-behavior]] |  |

## Reverse index: what feeds each mstack target

| Target | Fed by (decision: source) |
|---|---|
| [[mstack-always-on]] | adopt: [[ps-principle-prove-it-works]]; merge: [[ao-using-agent-skills]]; merge: [[ps-in-your-own-words]]; merge: [[ps-poteto-mode]]; merge: [[ps-principle-never-block-on-the-human]]; graft: [[ao-incremental-implementation]] |
| [[mstack-compare-options]] | adopt: [[ps-arena]] |
| [[mstack-impact-check]] | adopt: [[ps-blast-radius]] |
| [[mstack-commit]] | adopt: [[mp-pr]]; graft: [[ao-git-workflow-and-versioning]]; graft: [[ps-playbook-opening-a-pr]] |
| [[mstack-quality-bar]] | adopt: [[ao-constraint-driven-development]]; merge: [[ao-command-constraints]] |
| [[mstack-root-cause-analysis]] | adopt: [[mp-diagnosing-bugs]]; graft: [[ao-debugging-and-error-recovery]]; graft: [[ps-why]]; reference: [[ps-playbook-runtime-forensics]]; reference: [[ps-playbook-trace-forensics]] |
| [[mstack-glossary]] | adopt: [[mp-domain-modeling]]; graft: [[ao-documentation-and-adrs]]; graft: [[mp-improve-codebase-architecture]]; graft: [[ps-architect]]; reference: [[ao-api-and-interface-design]]; reference: [[mp-codebase-design]] |
| [[mstack-figure-it-out]] | adopt: [[ps-figure-it-out]]; graft: [[ps-show-me-your-work]] |
| [[mstack-flow-autonomous-run]] | adopt: [[ps-playbook-autonomous-run]]; merge: [[ao-command-build]]; graft: [[ps-ketchup]]; graft: [[ps-playbook-autopilot-full]]; graft: [[ps-playbook-autopilot-stack]] |
| [[mstack-flow-bug-fix]] | adopt: [[ps-playbook-bug-fix]] |
| [[mstack-flow-feature]] | adopt: [[ps-playbook-feature]] |
| [[mstack-flow-hillclimb]] | adopt: [[ps-playbook-hillclimb]] |
| [[mstack-flow-multi-phase-plan]] | adopt: [[ps-playbook-multi-phase-plan]] |
| [[mstack-flow-pause-safely]] | adopt: [[ps-playbook-pause-safely]] |
| [[mstack-flow-visual-parity]] | adopt: [[ps-playbook-visual-parity]] |
| [[mstack-grill-docs]] | adopt: [[mp-grill-with-docs]] |
| [[mstack-deep-dive]] | adopt: [[mp-grilling]]; merge: [[mp-grill-me]]; graft: [[ao-idea-refine]]; graft: [[ao-interview-me]]; graft: [[mp-to-questionnaire]] |
| [[mstack-handoff]] | adopt: [[mp-handoff]]; adopt: [[ps-playbook-pause-safely]]; merge: [[mp-claude-handoff]]; graft: [[ao-context-engineering]]; graft: [[ps-playbook-session-pickup]] |
| [[mstack-build]] | merge: [[ao-command-build]]; merge: [[mp-implement]]; merge: [[mp-implement-spec]]; graft: [[ao-incremental-implementation]] |
| [[mstack-start]] | merge: [[mp-ask-matt]]; merge: [[ps-poteto-mode]]; graft: [[ps-automate-me]]; graft: [[ps-poteto-help]] |
| [[mstack-stress-test]] | adopt: [[ps-interrogate]] |
| [[mstack-kpi]] | adopt: [[ps-benchmark-checklist]]; adopt: [[ps-playbook-hillclimb]]; adopt: [[ps-principle-explain-the-number]]; graft: [[ao-performance-optimization]]; graft: [[ps-playbook-eval]]; graft: [[ps-playbook-perf-issue]]; reference: [[ao-ref-performance-checklist]]; reference: [[ps-playbook-trace-forensics]] |
| [[mstack-principle-attack-the-premise]] | adopt: [[ps-principle-attack-the-premise]] |
| [[mstack-principle-data-shape-and-boundaries]] | adopt: [[ps-principle-model-the-domain]]; merge: [[ps-principle-boundary-discipline]]; merge: [[ps-principle-foundational-thinking]]; merge: [[ps-principle-redesign-from-first-principles]]; merge: [[ps-principle-type-system-discipline]] |
| [[mstack-principle-encode-lessons-in-structure]] | adopt: [[ps-principle-encode-lessons-in-structure]]; merge: [[ps-principle-build-the-lever]] |
| [[mstack-principle-explain-the-number]] | adopt: [[ps-principle-explain-the-number]] |
| [[mstack-principle-fix-root-causes]] | adopt: [[ps-principle-fix-root-causes]] |
| [[mstack-principle-minimize-reader-load]] | adopt: [[ps-principle-minimize-reader-load]] |
| [[mstack-principle-prove-it-works]] | adopt: [[ps-principle-prove-it-works]] |
| [[mstack-principle-separate-before-serializing]] | adopt: [[ps-principle-separate-before-serializing-shared-state]] |
| [[mstack-principle-sequence-verifiable-units]] | adopt: [[ps-principle-sequence-verifiable-units]]; merge: [[ps-principle-outcome-oriented-execution]] |
| [[mstack-principle-subtract-first]] | adopt: [[ps-principle-subtract-before-you-add]]; merge: [[ps-principle-laziness-protocol]]; merge: [[ps-principle-migrate-callers-then-delete-legacy-apis]]; graft: [[ps-playbook-refactoring]] |
| [[mstack-principle-test-behavior]] | adopt: [[ps-principle-test-behavior-not-implementation]]; reference: [[ao-ref-testing-patterns]] |
| [[mstack-proof-of-concept]] | adopt: [[mp-prototype]]; graft: [[ps-playbook-prototype]]; graft: [[ps-principle-exhaust-the-design-space]]; graft: [[ps-principle-experience-first]] |
| [[mstack-catch-up]] | adopt: [[ps-recall]] |
| [[mstack-ref-definition-of-done]] | adopt: [[ao-ref-definition-of-done]] |
| [[mstack-ref-idempotency]] | graft: [[ps-principle-make-operations-idempotent]]; reference: [[ao-api-and-interface-design]] |
| [[mstack-ref-orchestration]] | adopt: [[ao-ref-orchestration-patterns]]; merge: [[ps-principle-guard-the-context-window]] |
| [[mstack-ref-security]] | adopt: [[ao-security-and-hardening]]; merge: [[ao-ref-security-checklist]] |
| [[mstack-ref-worker]] | merge: [[ps-principle-never-block-on-the-human]] |
| [[mstack-lessons]] | adopt: [[mp-retro]]; merge: [[ps-correct]]; merge: [[ps-reflect]] |
| [[mstack-review]] | adopt: [[mp-code-review]]; adopt: [[ps-blast-radius]]; adopt: [[ps-interrogate]]; merge: [[ao-command-review]]; graft: [[ao-code-review-and-quality]]; graft: [[ao-doubt-driven-development]] |
| [[mstack-setup]] | merge: [[mp-setup-matt-pocock-skills]]; graft: [[ao-context-engineering]]; graft: [[ps-create-verification-skill]]; reference: [[mp-git-guardrails-claude-code]]; reference: [[ps-create-formal-verification-skill]]; reference: [[ps-maintain-formal-verification-skill]]; reference: [[ps-maintain-verification-skill]] |
| [[mstack-improve-prompt]] | adopt: [[ps-sharpen]]; graft: [[ps-reframe]] |
| [[mstack-release-check]] | adopt: [[ao-command-ship]]; graft: [[ao-shipping-and-launch]]; graft: [[mp-wizard]]; graft: [[ps-playbook-babysit]]; graft: [[ps-playbook-shipping]]; reference: [[ao-agent-code-reviewer]]; reference: [[ao-agent-security-auditor]]; reference: [[ao-agent-test-engineer]]; reference: [[ao-ci-cd-and-automation]]; reference: [[ao-observability-and-instrumentation]]; reference: [[ao-ref-observability-checklist]] |
| [[mstack-check-docs]] | adopt: [[ao-source-driven-development]]; graft: [[mp-research]]; graft: [[ps-how]]; graft: [[ps-playbook-investigation]]; graft: [[ps-teach]]; graft: [[ps-why]] |
| [[mstack-requirements]] | adopt: [[mp-to-spec]]; merge: [[ao-command-spec]]; graft: [[ao-spec-driven-development]] |
| [[mstack-herd]] | adopt: [[ps-swarm]] |
| [[mstack-test-first]] | adopt: [[mp-tdd]]; merge: [[ao-command-test]]; graft: [[ao-test-driven-development]]; graft: [[ps-tdd]]; reference: [[ao-ref-testing-patterns]] |
| [[mstack-task-list]] | adopt: [[mp-to-tickets]]; merge: [[ao-command-plan]]; graft: [[ao-planning-and-task-breakdown]]; graft: [[mp-triage]]; reference: [[ao-deprecation-and-migration]] |
| [[mstack-humanize]] | adopt: [[ps-unslop]]; merge: [[ps-technical-writing]]; graft: [[mp-wait-what]] |
| [[mstack-decision-map]] | adopt: [[mp-wayfinder]] |
| [[mstack-write-for-ai]] | adopt: [[mp-writing-for-agents]]; merge: [[ps-playbook-authoring-a-skill]] |
| [[Delegated to Built-ins]] | delegate: [[ao-code-simplification]]; delegate: [[ao-command-code-simplify]] |
| [[Dropped]] | drop: [[ao-accessibility-engineering]]; drop: [[ao-agent-accessibility-auditor]]; drop: [[ao-agent-web-performance-auditor]]; drop: [[ao-browser-testing-with-devtools]]; drop: [[ao-command-a11y]]; drop: [[ao-command-webperf]]; drop: [[ao-frontend-ui-engineering]]; drop: [[ao-ref-accessibility-checklist]]; drop: [[mp-chief-of-staff]]; drop: [[mp-loop-me]]; drop: [[mp-migrate-to-shoehorn]]; drop: [[mp-scaffold-exercises]]; drop: [[mp-setup-pre-commit]]; drop: [[mp-setup-ts-deep-modules]]; drop: [[mp-software-factory]]; drop: [[mp-teach]]; drop: [[mp-writing-beats]]; drop: [[mp-writing-fragments]]; drop: [[mp-writing-shape]]; drop: [[ps-agent-comment-sicko]]; drop: [[ps-agent-poteto-agent]]; drop: [[ps-bro]]; drop: [[ps-ketchup-video]]; drop: [[ps-make-bot-ui]]; drop: [[ps-no-comments]]; drop: [[ps-playbook-worktree-cleanup]]; drop: [[ps-reproduce-and-fix-issues]]; drop: [[ps-setup-benny]]; drop: [[ps-setup-pstack]]; drop: [[ps-statechart]]; drop: [[ps-triage-issue-reports]]; drop: [[ps-typescript-best-practices]] |

Every one of the 53 draft mstack targets has at least one source row. [[mstack-start]] and [[mstack-always-on]] are mostly new design; their source rows supply patterns, not bodies.

## Non-skill source material (no separate note)

These files are not SKILL.md, playbook, agent, command or reference files, so they have no source note. They still shape mstack.

| Source file | Pack | Decision | Target |
|---|---|---|---|
| `skills/poteto-mode/worker.md` | pstack | adopt (rewrite stop list for InCorp_SG) | [[mstack-ref-worker]] |
| `skills/poteto-mode/references/bugbot-triage.md` | pstack | graft (fix / dismiss / ask shape) | [[mstack-review]] |
| `skills/poteto-help/references/prompting.md`, `recipes.md` | pstack | graft (done check that can pass or fail) | [[mstack-start]], [[mstack-improve-prompt]] |
| `docs/guide/10-recipes-and-pitfalls.md` (steering handles) | pstack | graft | [[mstack-always-on]] |
| `skills/poteto-mode/scripts/*` (bootstrap, watch-pr, worktree-audit) | pstack | drop | [[Dropped]] |
| `.agents/invocation.md` (user- vs model-invoked test) | mattpocock | adopt as authoring rule | [[mstack-write-for-ai]] |
| `skills/engineering/ask-matt/PHASE-BOUNDARIES.md` | mattpocock | merge | [[mstack-start]], [[mstack-handoff]] |
| `.out-of-scope/` and `SCOPE` bar | mattpocock | adopt as governance | [[mstack-setup]] |
| `evals/` (3 tiers, fires / stays-quiet pairs) | osmani | graft (pairs only) | [[mstack-write-for-ai]] |
| `hooks/session-start.sh`, `hooks/simplify-ignore.sh`, `hooks/sdd-cache-*` | osmani | drop | [[Dropped]] |
| `.claude/rules/skills-contributing.md` (path-scoped rule) | osmani | graft (anti-duplication guard) | [[mstack-write-for-ai]] |
| `commands/*.toml`, `.gemini/`, `.opencode/` dialects | osmani | drop | [[Dropped]] |
| `AGENTS.md` OpenCode 'MUST / even 1% chance' wording | osmani | drop | [[Dropped]] |

## Notes on disagreements

1. **source-check base.** `00-SYNTHESIS.md` §5 row 12 names MP `research` as the base; §8.3 and `analysis/06` §8 put AO `source-driven-development` first. Per the vault rule (synthesis §8 and analysis/06 win), AO is the base and MP `research` is grafted in as the background, cited-file mode.
2. **build-the-lever.** Synthesis §4.2 lists it as MUST, but the §8.5 principle list has no slot for it. It is parked in [[mstack-principle-encode-lessons-in-structure]] (structure over manual work) until [[Open Questions]] settles whether it gets its own leaf.
3. **Task types without a flow.** `refactoring`, `investigation` and `perf-issue` playbooks have no `mstack-flow-*` target in the draft list. The initiator needs a path for each task type it classifies, so these are listed in [[Gaps]] (initiator section) and [[Open Questions]].
4. **Shipping and babysitting PRs.** The harness has a built-in PR watcher (`steward`) and `ship` skill. Only `/simplify` and `security-review` are formally delegated today; whether PR babysitting is also delegated is an open question.
