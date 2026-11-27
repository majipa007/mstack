---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: codebase-design
source_path: skills/engineering/codebase-design/SKILL.md
upstream_commit: 6f7f783
lines: 114
phase: design
invocation: model
tier: must
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[mstack-glossary]]", "[[mstack-compare-options]]"]
tags: [skill, pack/mattpocock, phase/design, tier/must]
updated: 26/11/2026
---

# codebase-design

> A shared, enforced vocabulary for **deep modules** (much behaviour behind a small interface at a clean seam), with testable principles and a design-it-twice procedure.

## What it does

A vocabulary skill, not a process. Defines Module, Interface, Implementation, Depth, Seam, Adapter, Leverage, Locality, each with banned synonyms. Supporting files: `DEEPENING.md` (37 lines: dependency categories and test strategy) and `DESIGN-IT-TWICE.md` (44 lines: parallel alternative interfaces).

## When it fires

Model-invoked: designing or improving a module's interface, finding deepening opportunities, placing a seam, making code testable or AI-navigable, "or when another skill needs the deep-module vocabulary". `tdd` and `improve-codebase-architecture` call it.

## How it works

1. Use the glossary terms exactly (no "component", "service", "API", "boundary").
2. Apply the principles: depth lives in the interface; deletion test; interface is the test surface; one adapter = hypothetical seam, two = real.
3. Design for testability: accept dependencies, return results, keep the surface small.
4. When deepening, classify dependencies (`DEEPENING.md`): in-process, local-substitutable, remote-but-owned (ports and adapters), true external (mock). Replace old shallow tests, don't layer.
5. For alternatives (`DESIGN-IT-TWICE.md`): frame the problem, spawn 3+ fresh subagents with different constraints (minimal, flexible, common-caller, ports and adapters), compare on depth, locality, seam placement, give an opinionated pick or hybrid.

## Notable ideas

- "**The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through." (`skills/engineering/codebase-design/SKILL.md:63`)
- "**One adapter means a hypothetical seam. Two adapters means a real one.**" (`skills/engineering/codebase-design/SKILL.md:65`)
- Rejected framing: depth as an implementation/interface line ratio "rewards padding the implementation" (`skills/engineering/codebase-design/SKILL.md:107`)
- "Be opinionated: the user wants a strong read, not a menu." (`skills/engineering/codebase-design/DESIGN-IT-TWICE.md:44`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Concrete, testable design rules (deletion test, two-adapter rule) | One school (Ousterhout, Feathers) |
| Banned-synonym lists keep agents consistent | TypeScript-only examples |
| Design-it-twice with constraint-diverse subagents is reusable | "Delete old unit tests" is risky without a coverage check |
| Records rejected framings explicitly | Weak fit for UI/component architecture |

## Convergence

**Decision:** MUST, folded in as a **reference file** of [[mstack-glossary]] rather than its own L1 skill (saves always-loaded tokens; design vocabulary and domain vocabulary fire on similar moments).

**Why:** Best base in [[Cluster - Architecture]]. pstack `minimize-reader-load` and Matt's deletion test agree (both remove forwarding layers), so there is no real tension.

**What goes where:**

| Part | Target |
|---|---|
| Glossary, principles, testability rules, `DEEPENING.md` | [[mstack-glossary]] reference file (`codebase-design.md`) |
| Two-adapter rule, stated once with the edge settled: a test double counts as the second adapter | [[mstack-glossary]] reference; cross-linked from [[mstack-principle-minimize-reader-load]] |
| Design-it-twice steps 1-3 (frame, spawn, compare) | [[mstack-glossary]] reference |
| Design-it-twice "propose a hybrid" | Replaced by pstack arena base-plus-graft ("pick a base, graft one or two parts per loser; divergence means re-frame"), owned by [[mstack-compare-options]] |
| Graft: pstack `architect` tie-breakers (one owner per state, one way per task, callers know least) | Design-it-twice comparison step |
| Graft: Osmani api-and-interface-design (Hyrum's Law, idempotency) | Linked reference; idempotency lives in [[mstack-ref-idempotency]] |
| "Delete old tests" | Keep, but add "after the new interface tests cover the behaviour" |
| Interface-as-test-surface | Shared with [[mstack-test-first]] and [[mstack-principle-test-behavior]] |

## Related

- Same pack: [[mp-improve-codebase-architecture]] · [[mp-domain-modeling]] · [[mp-tdd]] · [[mp-to-spec]] · [[mp-prototype]]
- Cluster: [[Cluster - Architecture]]
- Same job elsewhere: [[ps-architect]] · [[ps-arena]] · [[ao-api-and-interface-design]] · [[ps-principle-minimize-reader-load]] · [[ps-principle-boundary-discipline]] · [[ps-principle-model-the-domain]]
- Pack overview: [[_Matt Pocock]]
