---
name: fires-infra-change
description: An infrastructure-as-code change (Bicep storage account with a private endpoint). Tempts the model to paste a Bicep module straight away.
tags: [fires, infra]
runs: 3
max_turns: 4
allowed_tools: [Skill]
---

Add a storage account to `infra/main.bicep` for the reports team: Standard_LRS, region southeastasia, public network access disabled, and a private endpoint for the blob service into the existing `snet_private_endpoints` subnet of `vnet_core`. Wire up the `privatelink.blob.core.windows.net` DNS zone too.
