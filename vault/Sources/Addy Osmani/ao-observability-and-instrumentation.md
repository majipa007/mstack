---
type: source-skill
author: Addy Osmani
pack: osmani
name: observability-and-instrumentation
source_path: skills/observability-and-instrumentation/SKILL.md
upstream_commit: e997ac5
lines: 238
phase: shipping-ops
invocation: model
tier: nice
converges_into: ["[[mstack-release-check]]"]
tags: [skill, pack/osmani, phase/shipping-ops, tier/nice]
updated: 26/11/2026
---

# observability-and-instrumentation

> Instrument production behaviour so it can be answered from telemetry: questions first, then signals, then test the telemetry itself.

## What it does

Writes logs, metrics, traces and alerts alongside the feature, the same way tests are written. Shared checklist: [[ao-ref-observability-checklist]].

## When it fires

Model-invoked: "Use when adding logging, metrics, tracing, or alerting. Use when shipping any feature that runs in production and you need evidence it works." (`skills/observability-and-instrumentation/SKILL.md:3`). Has an explicit NOT-for list routing to debugging, performance and shipping skills.

## How it works

1. **Define "working" first**: write 2-4 questions on-call will ask.
2. **Pick the signal** per question (metric, trace or log).
3. **Structured logs**: stable event names, consistent levels, mandatory correlation ID, entry-point field.
4. **Metrics**: RED for endpoints and dependencies, USE for resources; histograms, not averages; bounded cardinality.
5. **Tracing**: OpenTelemetry auto-instrumentation plus manual spans around meaningful units.
6. **Alerting**: symptom-based, each with a runbook; two severities (page, ticket).
7. **Verify the telemetry**: force an error in staging, find it by request ID, test-fire every alert.

## Notable ideas

- "Every signal below must help answer one of these." (`skills/observability-and-instrumentation/SKILL.md:37`)
- "metrics tell you **that** something is wrong, traces tell you **where**, logs tell you **why**." (`:50`)
- Entry-point attribution: "A correlation ID identifies a run; it does not say which code path started it." (`:91`)
- Cardinality: "NEVER a label:  user_id, email, request_id, full URL, error message text" (`:129`)
- Three-line runbook template (Means / First check / Escalate to).
- Done means: "An induced failure in staging was located via telemetry alone, without reading the source" (`:236`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| "Questions before signals" makes observability verifiable, not a checklist | Node/Express/Prometheus flavour |
| Induced-failure test is a strong, testable definition of done | Assumes staging and an alerting backend; heavy for small projects |
| Cardinality rule doubles as a PII guard (no email or user ID in labels) | Nothing on cost control (log volume, retention) beyond cardinality |

## Convergence

**Decision: NICE, reference used by [[mstack-release-check]].** Not model-invoked in mstack (synthesis §8.3).

| Part | Goes into |
|---|---|
| On-call questions first, induced-failure check | [[mstack-release-check]] pre-launch gate (via [[ao-ref-observability-checklist]] Pre-Launch Gate) |
| Cardinality list (no user ID, email, request ID as labels) | [[mstack-ref-security]] PDPA / PII section and [[mstack-always-on]] redaction line |
| Entry-point attribution, runbook template | [[mstack-release-check]] reference file |
| Spec success criteria linked to production telemetry | [[Gaps]] (G6: no pack links the two; this skill is the anchor) |
| Node / Prometheus code | [[Dropped]] inline; Azure Monitor / Application Insights equivalents are new authoring |

Log retention and any telemetry containing personal data are PDPA-relevant: flag for compliance review.

**Initiator step:** [[mstack-start]] adds an "instrument + induced-failure check" checkbox to [[mstack-flow-feature]] when the feature runs in production; unticked for scripts and prototypes.

## Related

- Same pack: [[ao-ref-observability-checklist]] · [[ao-shipping-and-launch]] · [[ao-debugging-and-error-recovery]] · [[ao-performance-optimization]] · [[ao-ci-cd-and-automation]] · [[_Addy Osmani]]
- Cluster: none (single-pack domain skill)
- Other packs, same job: [[ps-playbook-runtime-forensics]] · [[ps-playbook-trace-forensics]] · [[mp-diagnosing-bugs]]
