---
type: convergence
title: Pack Comparison
tags: [convergence, comparison]
updated: 26/11/2026
---

# Pack Comparison

> What each of the three packs focuses on, which phase each one owns, and the refined DEFINE → BUILD → PROVE → GATE/SHIP → LEARN model mstack is built on.

Source: `research/00-SYNTHESIS.md` §1-2, `analysis/01-lifecycle-coverage.md` §3-4. Pack overviews: [[_Matt Pocock]], [[_pstack]], [[_Addy Osmani]]. Item-level decisions: [[Convergence Map]].

| Pack | Author | Clone head | Version | Licence |
|---|---|---|---|---|
| mattpocock/skills | Matt Pocock | `6f7f783` (25/11/2026) | 1.3.2 | MIT, "Copyright (c) 2026 Matt Pocock" |
| pstack (in cursor/plugins) | Lauren Tan ("poteto") | `b1fbf4b` (25/11/2026) | 0.15.48 | MIT, "Copyright (c) 2026 Lauren Tan" |
| addyosmani/agent-skills | Addy Osmani | `e997ac5` (23/11/2026) | 0.6.18 | MIT, "Copyright (c) 2025 Addy Osmani" |

## 1. Your hypothesis, tested

Your starting idea was that Matt owns the beginning, pstack the middle and Osmani the end. **It mostly holds, with one refinement:** the "end" is four sub-phases with three owners, and learning belongs to pstack and Matt, not Osmani (who has no retro skill at all).

Each pack's real edge is a **mechanism**, not a phase:

| Pack | Mechanism nobody else has |
|---|---|
| Matt | Frontier-based grilling ([[mp-grilling]]) and a persistent domain language ([[mp-domain-modeling]]); a written test for user- vs model-invoked |
| pstack | Proof by running ([[ps-interrogate]], [[ps-blast-radius]], [[ps-create-verification-skill]]); short principles as a steering vocabulary |
| Osmani | Anti-reward-hacking gates ([[ao-constraint-driven-development]]), claim-withheld review ([[ao-doubt-driven-development]]), **measured trigger tuning** (evals) |

## 2. Philosophy and strongest ground

| | Matt Pocock | pstack | Addy Osmani |
|---|---|---|---|
| Self-description | "Skills For Real Engineers": small, composable, against frameworks that "own the process" | "if you want to go fast, go deep first" | Senior-engineer workflows and quality gates across a six-phase SDLC |
| Shape | 39 SKILL.md (27 promoted); tiny bodies; skills call skills | 59 SKILL.md (+3 Cursor-only); one hub, 22 playbooks, 24 one-rule principles (337 lines total) | 26 skills with a linted template (median ~300 lines); 10 commands; 5 personas; 3-tier evals |
| Signature belief | Agent failures come from misalignment, verbosity, broken feedback loops, "ball of mud" | "the best spec is code"; verification is the bottleneck | "Process, not prose"; verification is non-negotiable; anti-rationalisation tables |
| Activation | 11 model-invoked disciplines, 16 user-only orchestrators | Type `/poteto-mode`; everything else read by path | All 26 skills description-routed; commands user-only |
| Strongest at | **Define** (grilling, spec, tickets, wayfinder, glossary, ADRs) and **debugging** | **Execution discipline** and **proof** (playbooks, worker.md, interrogate, blast-radius, benchmark-checklist, correct) | **Gate and ship** (review rigour, constraints, `/build auto` guardrails, rollout/rollback thresholds, security) and **evals** |
| Weakest at | Implementation ([[mp-implement]] is 17 lines), ship/ops, always-on rules | Planning (deliberately none), activation (nothing fires unless typed) | Learning/retro (none), cost (large bodies), coercive wording in its OpenCode text |

## 3. Owner per phase

| Sub-phase | Owner | Evidence (short) |
|---|---|---|
| Ideation / spec / tickets | **Matt** (Osmani second) | "Ask the whole frontier in one round" (`MP/skills/productivity/grilling/SKILL.md:8`); [[mp-to-spec]], [[mp-to-tickets]] |
| Design | Matt (vocabulary) ≈ pstack (bake-offs) | [[mp-codebase-design]] deletion test and two-adapter rule; [[ps-arena]] base + graft |
| Implementation | **pstack** discipline; **Osmani** for autonomous runs | [[ps-playbook-feature]] makes delegation mandatory; [[ao-command-build]]: hedged answers are "**not** approved" (`AO/.claude/commands/build.md:35`) |
| Debugging | **Matt** | "**This is the skill.** Everything else is mechanical." (`MP/skills/engineering/diagnosing-bugs/SKILL.md:20`) |
| Prove it works | **pstack** | "Proxies (file mtimes, self-reports, cached output, "it compiles") do not count." (`PS/skills/principle-prove-it-works/SKILL.md:9`) |
| Review | Osmani breadth, pstack proof, Matt spec axis | [[ao-code-review-and-quality]] mutation probe; [[ps-interrogate]] run-proof; [[mp-code-review]] separate Spec sub-agent |
| Ship / ops | **Osmani**, unopposed | [[ao-shipping-and-launch]] numeric rollback triggers; [[ao-command-ship]] GO/NO-GO with rollback plan |
| Learn | **pstack + Matt** | [[ps-correct]]: prove each new check fails on a real past mistake; [[mp-retro]]: mechanical issues get a deterministic check |

### Coverage depth (0-5, `analysis/01` §3.1)

| Phase | Matt | pstack | Osmani | Leader |
|---|---|---|---|---|
| Ideation | 5 | 3 | 4 | Matt |
| Spec / planning | 5 | 2 | 4 | Matt |
| Design / architecture | 5 | 4 | 3 | Matt ≈ pstack |
| Implementation | 2 | 5 | 4 | pstack; Osmani for autonomy |
| Debugging | 5 | 4 | 4 | Matt |
| Testing / verification | 3 | 5 | 4 | pstack (proof); Osmani (gates) |
| Review | 3 | 4 | 5 | Osmani (breadth); pstack (proof) |
| Shipping / ops | 2 | 2 | 5 | Osmani |
| Learning / retro | 4 | 5 | 0 | pstack ≈ Matt |
| Writing / comms | 3 | 4 | 3 | pstack |
| Meta / routing | 4 | 4 | 5 | Osmani (evals); Matt (invocation doctrine) |
| Always-on principles | 0 | 4 | 3 | pstack (content) |

## 4. The refined model

```
DEFINE ──────────► BUILD ───────────────► PROVE ──────► GATE / SHIP ──────► LEARN
mattpocock         pstack (discipline)     pstack        osmani              pstack + mattpocock
(+AO interview     mattpocock (debugging)  (+AO TDD,     (+MP spec-axis      (retro, correct,
 stop rules,       osmani (/build auto      DoD)          review, PS          reflect)
 spec boundaries,   guardrails)                           interrogate)
 constraints)
```

### The same model in mstack targets

| Phase | mstack targets | Cluster notes |
|---|---|---|
| DEFINE | [[mstack-deep-dive]], [[mstack-grill-docs]], [[mstack-improve-prompt]], [[mstack-requirements]], [[mstack-task-list]], [[mstack-decision-map]], [[mstack-quality-bar]], [[mstack-glossary]], [[mstack-proof-of-concept]], [[mstack-compare-options]] | [[Cluster - Grilling and Intent]], [[Cluster - Spec]], [[Cluster - Tickets]], [[Cluster - Architecture]], [[Cluster - Prototype]] |
| BUILD | [[mstack-build]], [[mstack-figure-it-out]], [[mstack-herd]], [[mstack-check-docs]], [[mstack-root-cause-analysis]], [[mstack-flow-feature]], [[mstack-flow-bug-fix]], [[mstack-flow-autonomous-run]], [[mstack-flow-multi-phase-plan]] | [[Cluster - Implementation]], [[Cluster - Debugging]], [[Cluster - Research]] |
| PROVE | [[mstack-test-first]], [[mstack-kpi]], [[mstack-flow-hillclimb]], [[mstack-flow-visual-parity]], [[mstack-ref-definition-of-done]], [[mstack-principle-prove-it-works]] | [[Cluster - TDD]], [[Cluster - Performance]], [[Cluster - Definition of Done]] |
| GATE / SHIP | [[mstack-review]], [[mstack-stress-test]], [[mstack-impact-check]], [[mstack-release-check]], [[mstack-commit]], [[mstack-ref-security]] | [[Cluster - Code Review]], [[Cluster - Simplification]], [[Cluster - PR and Commit]] |
| LEARN | [[mstack-lessons]], [[mstack-handoff]], [[mstack-catch-up]], [[mstack-flow-pause-safely]] | [[Cluster - Retro]], [[Cluster - Handoff and Resume]], [[Cluster - Teach]] |
| Cross-cutting | [[mstack-always-on]], [[mstack-start]], [[mstack-write-for-ai]], [[mstack-humanize]], [[mstack-setup]] | [[Cluster - Routing]], [[Cluster - Writing]] |

For an initiator, this model is the backbone of every pipeline: most flows run DEFINE → BUILD → PROVE → GATE/SHIP → LEARN, and what changes per task type is which steps inside each phase are ticked.

## 5. Activation bets (summary)

| Pack | Bet | Always-loaded cost |
|---|---|---|
| Matt | Disciplines fire, orchestrators user-only | ~540 tokens |
| pstack | One front door; nothing fires unless typed | ~70 tokens |
| Osmani | Everything fires from tuned descriptions | ~2,570 tokens |

Detail in [[Activation]].
