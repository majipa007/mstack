---
id: quick
kind: quick
title: Quick — small obvious change in one or two files
when:
  - 1-2 files, the approach is obvious, but the request is more than one fully specified line
  - "tweak", "small fix", "add a flag", "rename this", "bump this constant"
not_when:
  - a decision is open or more than two files move → feature-small
  - something is broken and the cause is unknown → bugfix-wrong-output
  - structure changes across callers → refactor
  - the change is to a package version → dependency-upgrade
reply: what changed, in which files, and the command output that proves it works
---

## Define
- [ ] restate · Restate the change in one line · on when: the request allows two readings → gate: one-line restatement in the plan file

## Build
- [x] do · Make the change with the smallest diff → gate: diff touches only the files named in the plan

## Prove
- [x] prove · Run the test, build or command that exercises the change → gate: output shows the new behaviour and the suite passes
- [ ] review · Review the diff · on when: the change touches shared code → skill: review-diff · gate: no open findings, or each one answered

## Ship
- [x] commit · Write the commit message → skill: commit-and-pr · gate: commit created
