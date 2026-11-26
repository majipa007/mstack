---
id: bugfix-security
kind: bug
title: Security — a vulnerability report or auth bypass
when:
  - a vulnerability report, pen-test finding or advisory against this code
  - auth bypass, missing authorisation, injection, XSS, SSRF, IDOR, or a secret committed to code
not_when:
  - a CVE in a dependency, fixed by a version bump → dependency-upgrade
  - a misconfigured network rule, role or Key Vault defined in IaC → infra-change
  - the flaw is being exploited in production now → bugfix-incident
  - a security review of a change with no known flaw → review
reply: the vulnerability class and affected surface (no exploit steps), the root cause, the fix, the failing-then-passing security test, the security-review result, and the human review outcome
---

## Define
- [x] restate · Restate the flaw as class, entry point, asset at risk and who can reach it; keep exploit payloads out of the plan file, commits and PR text → gate: one-line restatement naming class, entry point and asset
- [x] threat-model · Read the security reference and map the assets, entry points and trust boundaries around the flaw → gate: the trust boundary the flaw crosses named in the plan file
- [ ] exposure · Check logs for signs the flaw was used, recording counts only · on when: the flaw has been reachable in production → gate: log query and result count recorded, with no customer PII
- [ ] secrets-list · List each exposed secret or key by name and owner for rotation, never by value · on when: a secret, key or token was exposed → gate: names and owners listed, each marked rotated (confirmed by its owner) or with a rotation owner and date (DD/MM/YYYY); history rewrite decided and noted

## Build
- [x] repro · Reproduce the flaw with a minimal request or input against a local or non-production build → skill: diagnose · gate: the command shows the unsafe result on demand
- [x] failing-test · Write a test that asserts the safe behaviour (denied, escaped, rejected) → skill: tdd · gate: test is red with the unsafe result in the output
- [x] root-cause · Find the missing control at the trust boundary: validation, authorisation, encoding or parameterisation → skill: diagnose · gate: missing control named with its line
- [x] fix · Add the standard control at the boundary (parameterised query, framework authorisation, output encoding, allowlist); record the red test output in the plan Log before the fix → gate: test goes green

## Prove
- [x] prove · Re-run the repro command and the full test suite → gate: repro shows the safe result and the suite passes
- [x] variants · Search for the same sink or missing check across the codebase → skill: blast-radius · gate: each match listed with verdict, unsafe ones fixed
- [x] security-review · Run the built-in security review on the diff → skill: security-review · gate: no open findings, or each one answered
- [ ] bypass · Attack the fix with bypass attempts: alternate encodings, case, routes and methods · on when: the fix is a filter or denylist, or an earlier fix was bypassed → skill: interrogate · gate: each attempt run and shown blocked

## Ship
- [x] review · Review the diff against the spec, the repo's standards and the security reference → skill: review-diff · gate: no open findings, or each one answered
- [x] human-review · Hand the diff, the security test and the security-review result to a named human reviewer before merge → gate: reviewer's approval recorded in the plan file log
- [x] commit · Write the commit message and PR body naming the class and the fix, without exploit steps → skill: commit-and-pr · gate: commit created and its text free of payloads and secrets
- [ ] retro · Turn the vulnerability class into a check (lint rule, framework default, test) · on when: the same class appeared before → skill: retro · gate: new check fails on the old code
