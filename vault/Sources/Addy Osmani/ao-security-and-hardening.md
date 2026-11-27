---
type: source-skill
author: Addy Osmani
pack: osmani
name: security-and-hardening
source_path: skills/security-and-hardening/SKILL.md
upstream_commit: e997ac5
lines: 216
phase: review
invocation: model
tier: must
converges_into: ["[[mstack-ref-security]]", "[[Delegated to Built-ins]]"]
tags: [skill, pack/osmani, phase/review, tier/must]
updated: 26/11/2026
---

# security-and-hardening

> Security-first development: threat model first, a three-tier Always / Ask First / Never boundary, hardening controls by area, then a checklist sign-off.

## What it does

Treats security as a cross-cutting constraint for implementation and review. SKILL.md states the rules; worked code lives in `references/hardening-patterns.md` (336 lines) and the shared [[ao-ref-security-checklist]] (250 lines). Covers OWASP Top 10:2025, the OWASP LLM Top 10 (2025), supply chain, secrets and privacy.

## When it fires

Model-invoked from a wide description: input handlers, auth, sessions, OWASP checks, third-party integrations, dependency audits, supply-chain risk, and "personal data or privacy compliance (GDPR, CCPA)" (`skills/security-and-hardening/SKILL.md:3`). Also feeds `/ship` through [[ao-agent-security-auditor]].

## How it works

1. **Threat model first** (about 5 minutes): map trust boundaries, name assets, run STRIDE per boundary, write abuse cases as the first tests.
2. **Apply the three-tier boundary**: Always Do / Ask First (human approval) / Never Do.
3. **Harden by area**, opening the matching pattern only when reaching that code: injection/XSS/IDOR, sessions, headers/CORS, input and uploads, SSRF, destructive paths, rate limiting, secrets, supply chain, privacy, LLM features.
4. **Sign off** against the review checklist and the Verification block.

## Notable ideas

- "If you can't name the trust boundaries for a feature, you're not ready to secure it." (`skills/security-and-hardening/SKILL.md:40`)
- Trust follows the author, not the channel: LLM output, argv/env and shared-volume filenames count as untrusted (`:25`).
- Progressive disclosure: "Open the section you need when you reach that code, not before." (`:77`)
- "A secret that reaches a remote is compromised the moment it lands: rotate it first" (`:129`); staged-diff secret scan prints filenames only.
- Privacy as minimisation: "treat personal data as a liability to minimize." (`:144`)
- "The system prompt is not a security boundary; enforce permissions in code." (`:159`)
- Supply chain: block install scripts before first execution, reachability-based audit triage, never auto-run `npm audit fix --force`.
- Honest limits on its own snippets (SSRF snippet labelled incomplete; destructive-path marker is "self-attestation").

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Most current and rigorous security material in any of the three packs | Web/Node-centric (Express, helmet, Prisma); 0 Azure / Entra ID hits |
| Threat-model-first and three-tier boundary are reusable gates | Package-manager matrix is a point-in-time snapshot that will rot |
| LLM threats and prompt-injection rules apply to the agent itself | Names GDPR/CCPA only; no cross-border transfer review; privacy is a section, not a gate |
| Admits where its snippets fall short | "Ask First" tier has no enforcement mechanism; drift (`hardening-patterns.md:9` says 2021 ordering, table is 2025) |

## Convergence

**Decision: MUST, as a reference file, not an L1 skill.** The trigger moment ("security pass on pending changes") is already covered by the built-in `security-review`, so the model-invoked part goes to [[Delegated to Built-ins]]. The content becomes [[mstack-ref-security]], read by [[mstack-review]] and [[mstack-release-check]] whenever a diff touches auth, input, secrets or data storage.

| Part | Goes into |
|---|---|
| Threat model first, STRIDE per boundary, abuse cases as first tests | [[mstack-ref-security]] opening section |
| Always / Ask First / Never tiers | [[mstack-ref-security]]; "Ask First" also seeds the spec boundaries in [[mstack-requirements]] |
| Trust follows the author; system prompt not a boundary | [[mstack-always-on]] untrusted-content line + [[mstack-ref-security]] |
| Secret scan by filename only, rotate-then-purge | [[mstack-ref-security]] + [[mstack-commit]] pre-commit check |
| Destructive operations on derived paths | [[mstack-ref-security]] (also agent `rm -rf` safety) |
| Privacy minimisation, retention, DPAs | [[mstack-ref-security]] PDPA section, extended by the PDPA gate in [[Gaps]] (G5) |
| Install-script matrix, Express/helmet code dumps | [[Dropped]] inline; link to official docs instead |

**InCorp_SG overlay to add (new authoring):** Entra ID and managed identity over stored secrets, Key Vault, least-privilege RBAC, Zero Trust defaults, and a PDPA gate for retention, cross-border transfer and third-party sharing (flag for compliance review). Production credentials, API keys and live firewall rules always pause for human review.

**Initiator step:** [[mstack-start]] pre-ticks a "security pass (built-in `security-review` + [[mstack-ref-security]])" step in [[mstack-flow-feature]] when the classified task touches auth, input, secrets, data storage or personal data.

## Related

- Same pack: [[ao-agent-security-auditor]] · [[ao-ref-security-checklist]] · [[ao-code-review-and-quality]] · [[ao-shipping-and-launch]] · [[ao-ci-cd-and-automation]] · [[ao-browser-testing-with-devtools]] · [[_Addy Osmani]]
- Cluster: none (single-pack domain skill)
- Other packs, same job: [[ps-principle-boundary-discipline]] · [[mp-git-guardrails-claude-code]]
