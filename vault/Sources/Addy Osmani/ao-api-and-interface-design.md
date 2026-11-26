---
type: source-skill
author: Addy Osmani
pack: osmani
name: api-and-interface-design
source_path: skills/api-and-interface-design/SKILL.md
upstream_commit: e997ac5
lines: 369
phase: design
invocation: model
tier: nice
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[mstack-domain-model]]", "[[mstack-ref-idempotency]]", "[[mstack-principle-data-shape-and-boundaries]]"]
tags: [skill, pack/osmani, phase/design, tier/nice]
updated: 26/11/2026
---

# api-and-interface-design

> Reference-style guide to stable, hard-to-misuse interfaces: Hyrum's Law, one-version rule, contract first, boundary validation, and a standout idempotency-key section.

## What it does

Covers REST, GraphQL (barely), module boundaries, component props and types. Principles plus patterns rather than a procedure: there are no numbered steps or gate.

## When it fires

Model-invoked when designing APIs, module boundaries or any public interface; creating REST/GraphQL endpoints; defining type contracts between modules or front/back ends. Router position: "Implementing code? → API work?" ([[ao-using-agent-skills]]).

## How it works

1. **Hyrum's Law + One-Version Rule.** Every observable behaviour becomes a contract; avoid parallel versions.
2. **Contract first.** Define the interface before implementing.
3. **Consistent errors.** One error shape, a status-code map.
4. **Validate at boundaries only.** Third-party responses are untrusted.
5. **Prefer addition over modification;** predictable naming.
6. **Honour an idempotency key.** Derive from intent not attempt; claim atomically via a unique constraint; guard the payload hash (422 `IDEMPOTENCY_KEY_REUSED`); pick an in-flight strategy (409 / wait / 202); retain for the longest retry chain incl. DLQ replay.
7. **Patterns.** REST resources, pagination, filtering, PATCH; TS discriminated unions, input/output separation, branded IDs.

## Notable ideas

- "`${orderId}:${Date.now()}` // ✗ a timestamp is randomUUID() wearing a hat" (`skills/api-and-interface-design/SKILL.md:165`)
- "**Every call has three outcomes, not two: success, failure, and _unknown_.**" (`skills/api-and-interface-design/SKILL.md:215`)
- "They're *correlated*. Retries spike exactly when a dependency is degraded" (`skills/api-and-interface-design/SKILL.md:338`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Idempotency section is the strongest material on the subject in any pack | TS/REST-centric; opinionated naming (camelCase, UPPER_SNAKE enums) |
| Hyrum's Law + One-Version Rule: compact framing | Idempotency section out of proportion; reads like one incident written up |
| Adversarial, failure-mode-grounded rationalizations table | No procedure or gate; a reference, not a skill |
| | Little on deep modules and seams compared with [[mp-codebase-design]] |

## Convergence

**Decision:** reference, not a skill (`00-SYNTHESIS.md` §5 row 4 "AO api-design as reference (Hyrum, idempotency)"; `analysis/06`: "Reference from `domain-model` / codebase-design").

What goes where:
- **Hyrum's Law, One-Version Rule, contract first, addition over modification, consistent error shape** → interface-design reference file loaded by [[mstack-domain-model]], beside Matt's `codebase-design` vocabulary (deep modules, deletion test, two-adapter rule).
- **Idempotency-key checklist (intent-derived key, atomic claim, payload hash, in-flight strategy, three outcomes, retention)** → [[mstack-ref-idempotency]], also pointed to from [[mstack-review-diff]] when a diff adds retries, webhooks or payment calls.
- **Validate at boundaries; third-party responses untrusted** → [[mstack-principle-data-shape-and-boundaries]].
- **Dropped** ([[Dropped]]): REST naming opinions as rules (kept only as examples), the GraphQL mention, TS-only patterns as mandatory.

Pipeline role ([[mstack-start]]): an "interface check" step the initiator adds when a feature or refactor changes a public API, schema or module contract; a "breaking change?" sub-check feeds [[mstack-blast-radius]].

## Related

- Same pack: [[ao-deprecation-and-migration]] · [[ao-spec-driven-development]] · [[ao-source-driven-development]] · [[ao-security-and-hardening]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Architecture]]
- Same job elsewhere: [[mp-codebase-design]] · [[mp-improve-codebase-architecture]] · [[mp-domain-modeling]] · [[ps-architect]] · [[ps-arena]] · [[ps-principle-make-operations-idempotent]] · [[ps-principle-boundary-discipline]] · [[ps-principle-type-system-discipline]]
- mstack: [[mstack-domain-model]] · [[mstack-ref-idempotency]] · [[mstack-principle-data-shape-and-boundaries]] · [[mstack-blast-radius]]
