---
id: infra-change
kind: infra
title: Infra change — Bicep, Terraform or Azure CLI change to cloud resources
when:
  - edits to *.bicep, *.tf, ARM templates, pipeline YAML that provisions, or Azure CLI/PowerShell provisioning scripts
  - "add a resource", "change the SKU", "grant access", "new environment", "network rule"
not_when:
  - works locally, fails in one environment, cause unknown → bugfix-config
  - production is down now → bugfix-incident
  - only the app's package versions change → dependency-upgrade
  - deciding between designs before writing any IaC → spike
reply: the resources changed per environment, the what-if or plan summary (adds, changes, deletes), who reviewed it, the rollback, and apply output if applied
---

## Define
- [x] restate · Restate the end state: resources, environment, subscription or workspace, and the IaC tool in use → gate: one-line restatement in the plan file
- [x] rollback · State the rollback: previous template version, state snapshot or reverse command → gate: rollback written in the plan file
- [ ] source-check · Read the resource provider docs for the API version or provider version in use · on when: a new resource type, API version or provider version is introduced → skill: source-check · gate: each property used cited or marked `UNVERIFIED:`

## Build
- [x] edit · Make the change in the IaC files, with the portal used only to read → gate: az bicep build or terraform validate and fmt pass
- [ ] identity · Use managed identity and role assignments scoped to the narrowest resource · on when: the change creates identities, grants roles or adds secrets → gate: each role assignment listed with its scope and why it is the narrowest
- [ ] lint · Run the repo's IaC policy checks (PSRule, tflint, checkov) · on when: the repo configures one → gate: no new high findings

## Prove
- [x] plan · Run az deployment what-if or terraform plan (`-out tfplan`) against the target environment, save the output to a file and record its path → gate: every add, change and delete matches the restatement, with no unexpected replace or delete
- [x] human-review · Show the plan output to a human reviewer → gate: reviewer's yes recorded in the plan Log with the date
- [ ] security-review · Review exposure: public endpoints, network rules, Key Vault access, diagnostic settings · on when: the change touches networking, identity or secrets → skill: security-review · gate: each finding fixed or answered

## Ship
- [x] review · Review the IaC diff → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Commit and write the PR body with the plan summary and the rollback → skill: commit-and-pr · gate: commit created with plan summary and rollback in the body
- [ ] apply · Re-run what-if or plan and compare it with the approved output, repeating human-review on any difference; then apply that plan (`terraform apply tfplan` for Terraform) and re-run what-if or plan · on when: the task includes applying, not only a PR → gate: apply output matches the approved plan and the re-run shows no drift
