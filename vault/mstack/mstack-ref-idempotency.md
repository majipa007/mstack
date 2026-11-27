---
type: mstack-target
layer: L3
kind: reference
status: draft
name: ref-idempotency
planned_path: references/idempotency.md
merged_from: ["[[ps-principle-make-operations-idempotent]]", "[[ao-api-and-interface-design]]"]
cluster: "[[Cluster - Architecture]]"
tags: [mstack, layer/L3, kind/reference, status/draft, incorp-sg]
updated: 26/11/2026
---

# reference: idempotency

> Every state-changing operation converges to the correct state however many times it runs and wherever the previous run stopped.

## The test

"What happens if this runs twice? What if the previous run crashed at every possible point?" (`skills/principle-make-operations-idempotent/SKILL.md:15`). If the answer depends on what was left behind, add a reconciliation step.

## Rules

1. Derive each step from the state that exists, not from what the last run meant to do: read current state, compare to goal, apply only the difference.
2. Leftovers (locks, temp files, half-written records, claimed jobs) must be recognisable as stale by the next run. Write to a temp path, then rename into place.
3. **APIs:** accepting an `Idempotency-Key` is the contract; storing the key against the result is the implementation (`skills/api-and-interface-design/SKILL.md:156-158`). Reject a reused key with a different payload.
4. **Queues and events:** design for at-least-once delivery with idempotent consumers; no broker gives exactly-once across a consumer crash.

## InCorp_SG application (new)

| Context | Idempotent form |
|---|---|
| Bicep / ARM | Declarative, incremental mode; a second deployment shows no changes. Prove it with `az deployment group what-if`. |
| Terraform | Second `terraform plan` after apply reports no changes. |
| PowerShell / Azure CLI scripts | Check-then-apply (`az ... show` before `create`), `--only-show-errors`, safe re-run after partial failure. |
| Power Automate / Logic Apps | Retries assume duplicates; dedupe on a business key. |
| Data migrations | Re-runnable with a high-water mark; never "run once" scripts against production without a human gate. |

```bash
# Re-run proof for a Bicep change: expect "no change" for every resource on the second pass
az deployment group what-if --resource-group <rg_name> --template-file main.bicep --parameters @params.json
```

Live network changes (NSG, firewall, route tables) stay on the human-review list even when idempotent.

## Merged from

| Source | What it contributes |
|---|---|
| [[ps-principle-make-operations-idempotent]] (base) | The rule, stale-leftover rule, twice-run test |
| [[ao-api-and-interface-design]] | Idempotency keys, at-least-once delivery, Hyrum's law context |

## Used by

[[mstack-build]] (scripts, migrations) · [[mstack-release-check]] (deploy and rollback) · [[mstack-glossary]] (API design) · [[mstack-flow-autonomous-run]] (resume after crash) · [[mstack-flow-pause-safely]] · data-corruption route in [[mstack-flow-bug-fix]] · [[Gaps]] G2.

## Related

[[mstack-ref-security]] · [[mstack-principle-separate-before-serializing]] · [[Cluster - Architecture]]
