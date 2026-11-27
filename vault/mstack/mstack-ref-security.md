---
type: mstack-target
layer: L3
kind: reference
status: draft
name: ref-security
planned_path: references/security.md
merged_from: ["[[ao-security-and-hardening]]", "[[ao-ref-security-checklist]]", "[[ao-agent-security-auditor]]"]
cluster: "[[Cluster - Code Review]]"
tags: [mstack, layer/L3, kind/reference, status/draft, incorp-sg]
updated: 26/11/2026
---

# reference: security

> Osmani's security material (the best in any pack) plus an InCorp_SG overlay for Azure, Entra ID, Zero Trust and PDPA. Read by pointer, never model-invoked.

## How it is reached

- The **trigger moment** belongs to the built-in `security-review` skill ([[Delegated to Built-ins]]). mstack does not ship a competing description.
- [[mstack-review]] and [[mstack-release-check]] read this file whenever a diff touches auth, input handling, secrets, data storage, IaC or network config.
- Flows add it as a conditional step (security route in [[mstack-flow-bug-fix]]; ship-readiness in [[mstack-ref-definition-of-done]]).

## Base (from Osmani, summarised)

1. **Threat model first** (`skills/security-and-hardening/SKILL.md:21`): assets, entry points, trust boundaries, then controls.
2. **Three-tier boundaries:** Always do / Ask first (human approval) / Never do (`:42-74`).
3. **Hardening controls:** injection and access control, auth and sessions, headers and CORS, input validation and uploads, SSRF, destructive operations on derived paths, rate limiting, secrets, supply chain (install-script gate), personal data, AI/LLM features (`:75-163`).
4. Checklist and OWASP Top 10 (web and LLM) quick references in `references/security-checklist.md`.

## InCorp_SG overlay (new)

| Area | Rule |
|---|---|
| Identity | Entra ID for all auth. Managed identity over client secrets or connection strings. Conditional Access and MFA assumed, never bypassed in code. |
| Secrets | Azure Key Vault with RBAC authorization; no secrets in code, pipelines, app settings or logs. Rotation owner named. |
| Least privilege | Scoped role assignments (resource group or resource, not subscription); PIM for elevated roles; no `Owner` for workloads. |
| Zero Trust | Verify explicitly, least privilege, assume breach: private endpoints over public network access; deny by default on NSGs. |
| Detection | Defender for Cloud recommendations reviewed for changed resources. |
| PDPA gate | Retention, cross-border transfer or third-party sharing of personal data: **stop and flag for compliance review** (G5). Customer PII never in examples, logs or fixtures; use [Customer Name], [NRIC]. |
| Human review | Production credentials, API keys and live firewall/network rules: never executed by the agent, always flagged for human review. |

Read-only spot checks a reviewer can paste (no changes made):

```bash
# Key Vault uses RBAC and blocks public network access
az keyvault show --name <kv_name> --query "{rbac:properties.enableRbacAuthorization, public:properties.publicNetworkAccess}" -o table

# Role assignments held by a workload identity (look for subscription-wide or Owner scopes)
az role assignment list --assignee <principal_id> --all --query "[].{role:roleDefinitionName, scope:scope}" -o table
```

## Merged from

| Source | What it contributes |
|---|---|
| [[ao-security-and-hardening]] (base) | Process, boundaries, hardening controls, rationalizations |
| [[ao-ref-security-checklist]] | Checklist, OWASP quick references |
| [[ao-agent-security-auditor]] | Leaf reviewer persona used in the [[mstack-release-check]] fan-out |

Gap: Osmani has 0 Azure/Entra content and names only GDPR/CCPA (analysis/06 §5.4); the overlay is new authoring, see [[Gaps]] G2 and G5.

## Related

[[mstack-ref-definition-of-done]] · [[mstack-ref-idempotency]] · [[Cluster - Code Review]]
