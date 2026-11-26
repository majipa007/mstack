---
id: dependency-upgrade
kind: upgrade
title: Dependency upgrade — move a library, SDK or runtime to a newer version
when:
  - "upgrade", "bump", "update to vN", a Dependabot or Renovate PR, an EOL notice
  - an audit or CVE report names a vulnerable package version
not_when:
  - broke after an upgrade that already landed → bugfix-regression
  - the version moved but the real fault is environment or settings → bugfix-config
  - an exploitable vulnerability needs a code fix, not only a bump → bugfix-security
  - deciding whether to upgrade at all → spike
reply: each package with from and to versions, the breaking changes that applied and how they were handled, APIs removed or deprecated, and suite output before and after
---

## Define
- [x] restate · Restate each package with its current and target version, read from the manifest and lockfile → gate: from and to versions listed in the plan file
- [x] baseline · Run the full suite and build on the current versions → gate: suite and build output recorded before any change, with any pre-existing failures listed by name
- [x] changelog · Read the changelog, release notes and migration guide for every version between current and target → skill: source-check · gate: list of breaking changes that touch this repo, each with a source link, or "none" with the links read

## Build
- [x] bump · Upgrade one dependency, or one peer-locked group (e.g. react, react-dom, @types/react, @types/react-dom), per change; run the upstream codemod when the migration guide names one → gate: lockfile diff shows only that package or group and its transitive changes
- [x] adapt · Update call sites for each breaking change on the list; pin changed behaviour with a test first → skill: tdd · gate: every listed breaking change has a matching edit or a reason it does not apply
- [ ] expand-contract · Add the new API beside the old, migrate callers, then remove the old use · on when: a breaking change hits many call sites → skill: tickets · gate: one ticket per stage, contract last
- [ ] audit · Run the package audit for the ecosystem (npm audit, pip-audit, dotnet list package --vulnerable) · on when: the upgrade is for a CVE or adds new transitive packages → gate: audit output shows the target advisory cleared and no new high or critical findings

## Prove
- [x] prove · Run the full suite, build, type check and lint on the new versions → gate: same result as the baseline, with no new failures
- [ ] smoke · Run the app and exercise the paths that use the package · on when: the package affects runtime behaviour, rendering or I/O → gate: smoke output or screenshot shows the paths working
- [ ] measure · Compare bundle size, start-up time or a benchmark before and after · on when: the package sits on a hot path or ships to the browser → skill: measure · gate: before and after numbers recorded with the command

## Ship
- [x] review · Review the diff, including the lockfile → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Commit per package; the body links the changelog and names removed or deprecated APIs and dropped transitive packages → skill: commit-and-pr · gate: commit created with the removals listed
