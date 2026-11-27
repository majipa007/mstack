---
type: source-agent
author: Addy Osmani
pack: osmani
name: security-auditor
source_path: agents/security-auditor.md
upstream_commit: e997ac5
lines: 112
phase: review
invocation: user-only
tier: nice
converges_into: ["[[mstack-release-check]]", "[[mstack-ref-security]]", "[[Delegated to Built-ins]]"]
tags: [skill, agent, pack/osmani, phase/review, tier/nice]
updated: 26/11/2026
---

# security-auditor

> Security engineer persona: start from trust boundaries, reason with STRIDE, report exploitable issues with a proof of concept for Critical and High.

## What it does

A leaf persona for a security-focused pass. Scope: input handling, authentication and authorisation (IDOR, reset tokens, PKCE), data protection, infrastructure, third-party integrations (SRI, webhook signatures, SSRF) and AI/LLM features.

## When it fires

User-driven. Spawned by `/ship` ([[ao-command-ship]]) in parallel with [[ao-agent-code-reviewer]] and [[ao-agent-test-engineer]], or invoked directly for a security pass on a change or component.

## How it works

1. Map trust boundaries (where untrusted data enters) and apply STRIDE to each.
2. Walk the six scope areas.
3. Rate each finding Critical / High / Medium / Low / Info, each with an action (Critical blocks release).
4. Attach a proof of concept or exploitation scenario to Critical and High findings.
5. Report: summary, findings, positive observations, recommendations.

## Notable ideas

- "Focus on exploitable vulnerabilities, not theoretical risks" (`agents/security-auditor.md:99`)
- "Provide proof of concept or exploitation scenario for Critical/High findings" (`agents/security-auditor.md:101`)
- "Never suggest disabling security controls as a \"fix\"" (`agents/security-auditor.md:105`)
- "Start from trust boundaries — where untrusted data enters — and reason about each with STRIDE before enumerating findings" (`agents/security-auditor.md:106`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| PoC requirement kills speculative security noise (same spirit as [[ps-interrogate]]) | Thinner than [[ao-security-and-hardening]] and its checklist |
| Clear severity-to-action mapping | Web/Node scope; no cloud identity (Entra ID, managed identity, Key Vault) |
| Covers LLM features | Overlaps with Claude Code's built-in `security-review` |

## Convergence

**Decision: NICE, as a leaf reviewer inside [[mstack-release-check]].** The general "security pass on pending changes" moment is handled by the built-in `security-review` ([[Delegated to Built-ins]]); this persona's rules become the brief for a security leaf when [[mstack-release-check]] fans out on a non-trivial diff.

| Part | Goes into |
|---|---|
| Trust boundaries + STRIDE first | [[mstack-ref-security]] (shared with the skill) |
| PoC for Critical/High; exploitable over theoretical | [[mstack-release-check]] security leaf brief + [[mstack-review]] run-proof rule |
| Never disable controls as a fix | [[mstack-ref-security]] Never tier |
| Severity table | [[mstack-release-check]] merge (Critical = NO-GO) |
| InCorp_SG overlay (Entra ID, managed identity, Key Vault, PDPA) | [[mstack-ref-security]] (new authoring) |

A PoC must never be run against production systems or real customer data; findings that involve production credentials or live firewall rules go to human review.

**Initiator step:** [[mstack-start]] pre-ticks the security leaf in [[mstack-release-check]] when the diff touches auth, payments, data access or config/env (the `/ship` skip-heuristic triggers).

## Related

- Same pack: [[ao-security-and-hardening]] · [[ao-ref-security-checklist]] · [[ao-command-ship]] · [[ao-agent-code-reviewer]] · [[ao-agent-test-engineer]] · [[ao-ref-orchestration-patterns]] · [[_Addy Osmani]]
- Cluster: none (single-pack domain persona)
- Other packs, same job: [[ps-interrogate]] · [[ps-blast-radius]] · [[ps-principle-boundary-discipline]]
