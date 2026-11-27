---
type: source-reference
author: Addy Osmani
pack: osmani
name: observability-checklist
source_path: references/observability-checklist.md
upstream_commit: e997ac5
lines: 92
phase: shipping-ops
invocation: by-reference
tier: nice
converges_into: ["[[mstack-release-check]]"]
tags: [skill, reference, pack/osmani, phase/shipping-ops, tier/nice]
updated: 26/11/2026
---

# observability-checklist

> Checklist form of [[ao-observability-and-instrumentation]], plus a Dashboards section and a five-item Pre-Launch Gate.

## What it does

Mirrors the skill (on-call questions, logs, metrics, tracing, alerting, verify the telemetry) and adds two things the skill lacks: dashboards and a gate `shipping-and-launch` can reference.

## When it fires

By reference, during instrumentation work or as a pre-launch gate.

## How it works

1. Start from on-call questions.
2. Check structured logging, metrics, tracing, alerting.
3. Check dashboards.
4. Verify the telemetry (induced failure, test-fired alerts).
5. Pass the **Pre-Launch Gate**: logs flowing, RED metrics visible, one symptom alert with runbook test-fired, cross-service tracing, on-call knows the runbooks.

## Notable ideas

- Pre-Launch Gate as a five-item, all-must-be-true list (`references/observability-checklist.md:82`).
- "At least one symptom-based alert configured, with runbook, test-fired" (`:88`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Short (92 lines) and gate-shaped | Assumes an alerting backend and on-call rota |
| Gate is directly reusable by a ship flow | Vendor-neutral ("OpenTelemetry (or equivalent)") but no backend-specific guidance, e.g. Azure Monitor |

## Convergence

**Decision: NICE.** The Pre-Launch Gate goes into [[mstack-release-check]]; the rest stays a lazy reference.

| Part | Goes into |
|---|---|
| Pre-Launch Gate | [[mstack-release-check]] "full" mode (production services only) |
| Telemetry verification | [[mstack-release-check]] + link to [[Gaps]] G6 (spec success criteria → telemetry) |
| Dashboards, alerting | Reference behind [[mstack-release-check]]; Azure Monitor / Application Insights wording is new authoring |

**Initiator step:** [[mstack-start]] includes the gate under [[mstack-release-check]] only when the task is a production feature; hidden for prototypes and scripts.

## Related

- Same pack: [[ao-observability-and-instrumentation]] · [[ao-shipping-and-launch]] · [[ao-ref-definition-of-done]] · [[_Addy Osmani]]
- Cluster: none (single-pack domain reference)
- Other packs, same job: [[ps-playbook-runtime-forensics]] · [[ps-playbook-trace-forensics]]
