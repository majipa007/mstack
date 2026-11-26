---
id: bugfix-config
kind: bug
title: Config or environment — works locally, fails in another environment
when:
  - "works on my machine", passes locally but fails in CI, staging or production
  - missing env var, wrong connection string, secret or role missing, runtime version or IaC drift between environments
not_when:
  - production is down or users are affected now → bugfix-incident
  - fails in every environment → bugfix-crash or bugfix-wrong-output
  - fails only sometimes, passes on retry → bugfix-flaky
  - a planned infra change, not a fault → infra-change
  - started after a known change in every environment → bugfix-regression
reply: where it fails and where it works, the difference that causes it, the fix at its source of truth, and proof from the failing environment
---

## Define
- [x] restate · Restate what fails, in which environment, where it works, and the exact error from the failing environment with secrets and customer PII redacted ([Customer Name], [NRIC]) → gate: one-line restatement in the plan file
- [x] sources · Find where each environment is defined: IaC (Bicep, Terraform), pipeline variables, app settings, config files, container images → gate: source of truth listed per environment

## Build
- [x] env-diff · Diff the working and failing environments layer by layer: runtime and OS versions, lockfile, env var names, config files, feature flags, secret names, identity and role assignments, network reach, data shape (schema, row counts, encodings; never copy production rows) → gate: diff table in the plan file with each layer marked same or different
- [ ] drift · Compare the deployed state with IaC using `az deployment group what-if` or `terraform plan` against the failing environment · on when: the environment is defined in Bicep or Terraform → gate: what-if or plan output recorded, showing drift or none
- [ ] probe · Run a read-only probe inside the failing environment: versions, DNS, connectivity, config key names · on when: applying the differences locally does not reproduce it → gate: probe output recorded with secrets redacted
- [x] repro · Reproduce locally by applying the differing layer (same variable, version, image or config); for a data difference, use synthetic rows of the same shape → skill: diagnose · gate: local command fails with the environment's error
- [x] root-cause · Name the one difference that causes the failure and prove it by toggling it → skill: diagnose · gate: toggling the difference flips the result
- [ ] failing-test · Write a startup or config-validation test that fails on the bad setting · on when: code reads the setting → skill: tdd · gate: test is red on the bad setting
- [x] fix · Fix at the source of truth (IaC, pipeline definition, checked-in config); make missing config fail fast at startup with a clear message → gate: diff to the source of truth, and the failing test or local repro goes green

## Prove
- [ ] iac-plan · Validate the IaC change with `az bicep build` and `what-if`, or `terraform validate` and `plan` · on when: the fix changes Bicep or Terraform → gate: plan output shows only the intended changes
- [ ] security-review · Check the change against the security reference: managed identity over secrets, Key Vault references, least-privilege role scope · on when: the fix touches identity, secrets, roles or network config → skill: security-review · gate: no open findings, or each one answered
- [x] prove · Run the original failing command or request in the failing environment, or an identical pre-production one → gate: it succeeds, output shown
- [x] parity · Check the other environments for the same difference → gate: each environment listed with verdict

## Ship
- [x] review · Review the diff against the spec and the repo's standards → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Write the commit message and PR body naming the environment difference → skill: commit-and-pr · gate: commit created
- [ ] retro · Add a parity check (required-config list validated in the pipeline, pinned runtime version) · on when: environments drifted the same way before → skill: retro · gate: new check fails on the old configuration
