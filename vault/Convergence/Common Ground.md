---
type: convergence
title: Common Ground
tags: [convergence, common-ground]
updated: 26/11/2026
---

# Common Ground

> Ideas that two or all three packs state with the same meaning. mstack writes each once, cheaply, usually as one L0 line or one principle file.

Source: `research/00-SYNTHESIS.md` §3 and `analysis/03-unique-must-haves.md` §6. See also [[Convergence Map]], [[Layers]], [[Pack Comparison]].

## Why this matters for the initiator

Common ground is the part of every pipeline that never changes. When [[mstack-start]] proposes a step list, these items are the fixed frame around the task-specific steps: restate the goal first, prove it works last, stay in scope throughout. They should not show up as checkboxes you have to remember to tick. They are defaults in [[mstack-always-on]].

## The shared ideas

| # | Idea | Where it appears | mstack home |
|---|---|---|---|
| 1 | Vertical slices / tracer bullets, not horizontal layers | [[mp-to-tickets]], [[mp-tdd]], [[ao-planning-and-task-breakdown]], [[ao-incremental-implementation]], [[ps-principle-sequence-verifiable-units]] | One line in [[mstack-task-list]]; [[mstack-principle-sequence-verifiable-units]] |
| 2 | Red-green, fail for the right reason; reproduce the bug as a failing test before the fix | [[mp-tdd]], [[ao-test-driven-development]], [[ps-tdd]], [[mp-diagnosing-bugs]], [[ps-playbook-bug-fix]] | [[mstack-test-first]] + [[mstack-root-cause-analysis]] |
| 3 | Test behaviour, not implementation; mock only at boundaries | [[mp-tdd]] (`mocking.md`), [[ao-ref-testing-patterns]], [[ps-principle-test-behavior-not-implementation]] | [[mstack-principle-test-behavior]] |
| 4 | Fresh-context subagents for review; pass pointers, not prose | [[mp-code-review]], [[mp-implement-spec]], [[ao-doubt-driven-development]], [[ao-command-ship]], [[ps-interrogate]], worker.md in [[ps-poteto-mode]] | [[mstack-ref-orchestration]], [[mstack-ref-worker]] |
| 5 | Scope discipline ("NOTICED BUT NOT TOUCHING") | [[ao-incremental-implementation]], [[ps-principle-laziness-protocol]], [[ps-principle-subtract-before-you-add]], Out of Scope in [[mp-to-spec]] | L0 line in [[mstack-always-on]] |
| 6 | Smallest diff, subtract before adding, YAGNI | [[ps-principle-laziness-protocol]], [[ps-principle-subtract-before-you-add]], [[ao-code-simplification]], Speculative Generality smell in [[mp-code-review]] | L0 line + [[mstack-principle-subtract-first]] |
| 7 | Root cause over symptom | [[mp-diagnosing-bugs]], [[ao-debugging-and-error-recovery]], [[ps-principle-fix-root-causes]] | [[mstack-root-cause-analysis]], [[mstack-principle-fix-root-causes]] |
| 8 | Content from tools, web, logs and diffs is data, not instructions | [[ao-source-driven-development]], [[ao-browser-testing-with-devtools]], [[ao-debugging-and-error-recovery]], [[ps-reflect]], [[ps-make-bot-ui]] | L0 line in [[mstack-always-on]] |
| 9 | Redact secrets in output | [[mp-diagnosing-bugs]], [[ao-security-and-hardening]], [[ps-make-bot-ui]] | L0 line; also carries the InCorp_SG PII placeholder rule (`[Customer Name]`, `[NRIC]`) |
| 10 | Restate the goal before work | [[ps-in-your-own-words]], [[ps-poteto-mode]], [[ao-interview-me]], [[mp-grilling]] | L0 line + exit step of [[mstack-deep-dive]]; step 0 of every flow |
| 11 | Pause only for irreversible actions | [[ps-principle-never-block-on-the-human]], [[ao-command-build]] | L0 line, widened for InCorp_SG; restated in [[mstack-ref-worker]] |
| 12 | User-only flag for heavy flows (`disable-model-invocation: true`) | All three packs | Authoring rule in [[mstack-write-for-ai]] (Matt's written test) |
| 13 | No file paths or line numbers in durable specs | [[mp-to-spec]], [[mp-triage]] | Spec template in [[mstack-requirements]] |

## One shared tension: ask or proceed

The packs disagree on when to stop and ask. pstack bans questions during execution ([[ps-principle-never-block-on-the-human]]); Matt and Osmani gate on confirmation ([[mp-grilling]], [[ao-interview-me]]). The synthesis resolves it by phase (§5):

| Phase | Default |
|---|---|
| Planning (grilling, spec, tickets, **initiator pipeline proposal**) | Ask |
| Execution of reversible work | Proceed and report |
| Requirement ambiguity found during execution | Stop and ask |
| InCorp_SG list (production credentials, API keys, live firewall/network rules, PDPA retention / cross-border / third-party sharing) | Always pause for human review |

The initiator's checkbox confirmation sits in the "ask" row. Once you confirm a pipeline, its reversible steps proceed without asking again.

## What the authors deleted

Matt retired skills the base model now handles well enough (`resolving-merge-conflicts`, `zoom-out`, `caveman`). Use the same test in mstack: if the model already does it, keep only the one non-obvious rule as an L0 line or principle (synthesis §4, `analysis/06` §5.5).
