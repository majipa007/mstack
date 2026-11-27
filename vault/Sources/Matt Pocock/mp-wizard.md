---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: wizard
source_path: skills/engineering/wizard/SKILL.md
upstream_commit: 6f7f783
lines: 44
phase: shipping-ops
invocation: model
tier: nice
converges_into: ["[[mstack-release-check]]", "[[mstack-setup]]"]
tags: [skill, pack/mattpocock, phase/shipping-ops, tier/nice]
updated: 26/11/2026
---

# wizard

> Generates an interactive bash script that walks a human through steps only a human can do (dashboards, credentials, CI secrets, cutovers), capturing values into `.env` and GitHub secrets.

## What it does

Turns the agent's "please go click X" moment into a reusable, statically checked artifact. The agent only scopes the procedure and writes `stage` blocks; a fixed library in `wizard/template.sh` (223 lines) supplies progress, confirmations, URL opening (incl. WSL), hidden secret entry, idempotent `.env` upserts, `gh secret`/`gh variable` writes and a closing summary.

## When it fires

Model-invoked. Description lists provisioning, credentials/CI secrets, unfamiliar third-party dashboards, one-off migrations/cutovers, and says "Don't invoke this for steps the agent can perform itself."

## How it works

1. **Scope**: read `.env*`, README, docker-compose, framework config, `.github/workflows/*` (every `secrets.*`/`vars.*` is a value to produce). Confirm ordered stages with the user. Done when each value has a source, destination and secret/public flag.
2. **Map each journey**: concrete click-path per stage; never invent UI steps, ask or check docs.
3. **Author**: copy `template.sh`, write only stages below the `STAGES` marker, set `TOTAL_STAGES`; open URL before asking, `ask_secret` for secrets, `confirm` before irreversible actions.
4. **Verify statically**: `bash -n`, `shellcheck` if available, `chmod +x`; do not run end-to-end; trace every `set_secret` name to a `secrets.*` reference in CI.

## Notable ideas

- "The library above the `STAGES` marker is identical in every wizard; that consistency is the point" (`skills/engineering/wizard/SKILL.md:10`)
- "never invent steps that may not exist." (`skills/engineering/wizard/SKILL.md:29`)
- Template hygiene: `.env` created under `umask 077` (`skills/engineering/wizard/template.sh:142`); `set_secret` degrades to a SKIPPED list when `gh` is missing; whole file parsed before the first prompt so mid-run edits cannot break it.
- Ephemeral by default; commit only when it is a repeatable setup path.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Reusable, checked artifact instead of a chat message | Bash + GitHub only: no PowerShell, Azure Key Vault, Entra app registration, `gh secret set --env` |
| Idempotent, 0600 `.env`, hidden input, skipped-items summary | Secrets land in plaintext `.env`; no nudge toward a vault for production values |
| "Done when" exit criteria on scoping and mapping | Specialised; most sessions never need it |

## Convergence

**Decision:** NICE. No L1/L2 target is a direct match; **closest targets** are [[mstack-release-check]] (human-only stages during rollout/cutover) and [[mstack-setup]] (repo bootstrap that needs credentials). Kept as a support procedure + template, not a separate model-invoked skill (it is not in the L1 list, `00-SYNTHESIS.md` §8.3).

What goes where:
- **Scope → map → author → verify-statically procedure and `template.sh` library** → support file used by [[mstack-release-check]] and [[mstack-setup]] when a step needs a human.
- **"Pause only for irreversible actions" / `confirm` before irreversible** → consistent with the pause list in [[mstack-always-on]].
- **Gaps:** PowerShell variant, Azure Key Vault / Entra app-registration helpers, Azure DevOps variable groups, and IaC (Bicep/Terraform) instead of click-paths → [[Gaps]] (G2).
- **InCorp_SG flag:** any wizard stage touching production credentials, API keys, CI secrets or live firewall/network rules must be **routed for human review before execution**; production values belong in Key Vault, not `.env`.

Pipeline role ([[mstack-start]]): when a planned step is "human-only" (dashboard, secret, cutover), the initiator proposes "generate wizard for steps N-M" as an optional checkbox instead of leaving instructions in chat.

## Related

- Same pack: [[mp-setup-matt-pocock-skills]] · [[mp-diagnosing-bugs]] (shares the HITL `step`/`capture` pattern) · [[mp-implement]] · [[_Matt Pocock]]
- Cluster: none (closest phase cluster: [[Cluster - PR and Commit]] for ship steps)
- Same job elsewhere: [[ao-shipping-and-launch]] · [[ao-ci-cd-and-automation]] · [[ao-ref-security-checklist]] · [[ps-playbook-shipping]] · [[ps-automate-me]]
- mstack: [[mstack-release-check]] · [[mstack-setup]] · [[mstack-ref-security]] · [[Gaps]]
