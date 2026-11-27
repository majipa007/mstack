---
type: source-reference
author: Addy Osmani
pack: osmani
name: security-checklist
source_path: references/security-checklist.md
upstream_commit: e997ac5
lines: 250
phase: review
invocation: by-reference
tier: must
converges_into: ["[[mstack-ref-security]]"]
tags: [skill, reference, pack/osmani, phase/review, tier/must]
updated: 26/11/2026
---

# security-checklist

> The sign-off checklist behind [[ao-security-and-hardening]]: threat model, pre-commit scan, auth, input, destructive paths, headers, CORS, privacy, supply chain, LLM, OWASP tables.

## What it does

A checklist reference shared by the security skill, `shipping-and-launch` and the code-review skill (byte-copied into each `references/shared/`).

## When it fires

By reference, at the end of a security pass or as part of the pre-launch checklist.

## How it works

1. Threat modelling first.
2. Pre-commit checks (staged-diff secret scan by filename).
3. Authentication, authorisation, input validation.
4. Destructive path operations: allowlisted root, minimum depth, ownership read before the call, with stated limits.
5. Security headers, CORS, data protection and privacy.
6. Dependency security: per-manager frozen-install/audit matrix and an install-script gate.
7. AI/LLM security, error handling.
8. OWASP Top 10 (2025) and OWASP LLM Top 10 quick-reference tables.

## Notable ideas

- Honest limits on its own control: "**The marker is self-attestation.** Anything that can write inside the root can write" (`references/security-checklist.md:99`)
- "**Returning a path leaves a check/use race.**" (`:103`)
- Install-script gate: block scripts before first execution, approve narrowly, commit the policy.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Current OWASP numbering plus LLM Top 10 | Node/npm-centric; package-manager matrix will rot |
| Destructive-path section admits its own gaps | No cloud identity, IaC or network controls (Azure, Entra ID) |
| Usable as a literal sign-off list | Privacy items are jurisdiction-neutral; nothing on PDPA or cross-border transfer review |

## Convergence

**Decision: MUST, merged into [[mstack-ref-security]]** with the skill's rules on top and this checklist as the sign-off tail.

| Part | Goes into |
|---|---|
| Threat model, auth, input, headers, CORS, error handling | [[mstack-ref-security]] checklist |
| Destructive path triple check + limits | [[mstack-ref-security]]; one-line version in [[mstack-always-on]] |
| Secret scan by filename | [[mstack-commit]] pre-commit step |
| OWASP and LLM tables | [[mstack-ref-security]] appendix |
| Package-manager matrix | [[Dropped]]; link official docs + keep the one principle |
| InCorp_SG overlay: Entra ID, managed identity, Key Vault, NSG/firewall changes via IaC with human review, PDPA retention / cross-border / third-party gate | New authoring in [[mstack-ref-security]] ([[Gaps]] G2, G5) |

**Initiator step:** referenced by the security step that [[mstack-start]] adds to [[mstack-flow-feature]] and [[mstack-release-check]] when the task touches auth, secrets, input or personal data.

## Related

- Same pack: [[ao-security-and-hardening]] · [[ao-agent-security-auditor]] · [[ao-shipping-and-launch]] · [[ao-code-review-and-quality]] · [[_Addy Osmani]]
- Cluster: none (single-pack domain reference)
- Other packs, same job: [[ps-principle-boundary-discipline]] · [[mp-git-guardrails-claude-code]]
