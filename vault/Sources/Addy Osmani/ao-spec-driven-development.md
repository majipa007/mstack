---
type: source-skill
author: Addy Osmani
pack: osmani
name: spec-driven-development
source_path: skills/spec-driven-development/SKILL.md
upstream_commit: e997ac5
lines: 307
phase: spec-planning
invocation: model
tier: nice
cluster: "[[Cluster - Spec]]"
converges_into: ["[[mstack-requirements]]", "[[mstack-task-list]]", "[[mstack-flow-multi-phase-plan]]"]
tags: [skill, pack/osmani, phase/spec-planning, tier/nice]
updated: 26/11/2026
---

# spec-driven-development

> Gated SPECIFY → PLAN → TASKS → IMPLEMENT pipeline with an assumptions block, three-tier boundaries, a capability map for bundled asks, and delta specs for change.

## What it does

Writes a structured spec before any code, as "the shared source of truth". Adds two things most spec skills lack: a **capability map** for requests that bundle several independently testable capabilities, and **spec evolution** (version labels, deferred backlog, delta specs).

## When it fires

Model-invoked. The description covers: a new project, feature or significant change with no spec, a PRD, unclear requirements, a requirement bundling several independently testable capabilities, or evolving a shipped spec. The body's "When to Use" list adds: touching multiple files or modules, an architectural decision, more than 30 minutes of work. Not for single-line fixes or typos. Also behind the `/spec` command ([[ao-command-spec]]), and `/build` requires a spec at a known path ([[ao-command-build]]).

## How it works

1. **Phase 0, scope check** (only for bundled asks). Propose a capability map: module ids, responsibilities, one-directional dependencies, build order. Human approves; recurse per module (`spec/SPEC-<module>.md`).
2. **Phase 1, specify.** Surface assumptions first ("→ Correct me now or I'll proceed with these."); cover Objective, Commands, Project Structure, Code Style, Testing Strategy, Boundaries (Always / Ask first / Never); reframe vague goals as testable success criteria; stop for approval.
3. **Phases 2-3, plan and tasks.** Short summaries that defer to [[ao-planning-and-task-breakdown]]; output `tasks/plan.md`, `tasks/todo.md`.
4. **Phase 4, implement.** Hand off to [[ao-incremental-implementation]], [[ao-test-driven-development]], [[ao-context-engineering]].
5. **Evolve.** `# Spec: X — V<N>`; **Out of Scope (Deferred)** as the V2 backlog; follow-up changes get `SPEC-<change>.md` (Status, Current Behavior, New Behavior, Success Criteria, Boundary deltas), folded back once shipped.

## Notable ideas

- "Don't silently fill in ambiguous requirements ... assumptions are the most dangerous form of misunderstanding." (`skills/spec-driven-development/SKILL.md:82`)
- "One real code snippet showing your style beats three paragraphs describing it." (`skills/spec-driven-development/SKILL.md:106`)
- Against late decomposition: "module boundaries and dependency direction must be decided before the spec is written, not after." (`skills/spec-driven-development/SKILL.md:279`)
- Format-agnostic: if the project already uses OpenSpec or similar, keep that format; the skill owns clarification, content and approval gates (`:153-157`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Capability map with stable kebab-case module ids | Template mixes product (Objective) with project setup (Commands, Structure, Code Style) that belongs in CLAUDE.md |
| Delta specs keep the base spec describing current state | A human gate on every phase is heavy for a solo developer |
| Always / Ask first / Never doubles as agent guard rails | Inconsistent placement: `SPEC.md` root, module specs in `spec/`, deltas in root |
| Success-criteria reframing ("faster" → LCP < 2.5s) | Phases 2-3 repeat [[ao-planning-and-task-breakdown]]; no input link from [[ao-interview-me]] |

## Convergence

**Decision:** graft onto Matt's `to-spec` base (`00-SYNTHESIS.md` §5 row 2).

What goes where:
- **Assumptions block, Always / Ask first / Never boundaries, Out of Scope (Deferred), delta specs with Status, success-criteria reframing, version label** → [[mstack-requirements]]. Seed "Ask first" with the InCorp_SG list: production credentials, API keys, live firewall/network rules, PDPA personal-data handling (retention, cross-border transfer, third-party sharing).
- **Capability map (Phase 0)** → [[mstack-requirements]] scope-check step, and the opening of [[mstack-flow-multi-phase-plan]] when the initiator classifies a task as multi-capability.
- **Phases 2-3 (plan, tasks)** → [[mstack-task-list]] only; not repeated in the spec skill.
- **Rejected:** Commands, Project Structure and Code Style sections (they belong in CLAUDE.md, set up by [[mstack-setup]]); per-phase human gates for every change (the initiator's one confirmation covers the pipeline; spec approval stays a gate).
- Input contract: [[mstack-requirements]] reads the intent artefact from [[mstack-deep-dive]].

Pipeline role ([[mstack-start]]): "write spec" is pre-checked for feature tasks above a few files, offered as "delta spec" when a shipped spec exists, and unchecked for 1-2 file changes and most bug fixes.

## Related

- Same pack: [[ao-command-spec]] · [[ao-command-build]] · [[ao-planning-and-task-breakdown]] · [[ao-interview-me]] · [[ao-idea-refine]] · [[ao-context-engineering]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Spec]]
- Same job elsewhere: [[mp-to-spec]] · [[mp-grill-with-docs]] · [[mp-wayfinder]] · [[ps-playbook-multi-phase-plan]] · [[ps-playbook-feature]]
- mstack: [[mstack-requirements]] · [[mstack-task-list]] · [[mstack-flow-feature]] · [[mstack-flow-multi-phase-plan]] · [[mstack-start]]
