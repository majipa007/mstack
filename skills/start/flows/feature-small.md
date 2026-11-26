---
id: feature-small
kind: feature
title: Small feature — one or two files, obvious approach
when:
  - adds new behaviour in one or two files
  - the approach is obvious; no design decision is open
not_when:
  - a design decision is open, or the change spans a module → feature-standard
  - the work spans several sessions or PRs → feature-large
  - new screens or a layout redesign → feature-ui
  - existing behaviour is broken rather than missing → bugfix-wrong-output
  - a one-line edit the user fully specified → quick
reply: what was added, the test that pins it with its red-then-green output, and the real-surface output that proves it works
---

## Define
- [x] restate · Restate the goal, the smallest change that meets it, and one Out of scope line → gate: restatement in the plan file
- [ ] personal-data · List personal data the feature collects, stores, retains, sends cross-border or shares with a third party · on when: the feature reads or writes user or customer records → gate: list in the plan file, or `none` with the tables or fields checked
- [ ] source-check · Cite the docs for each framework or API call this change relies on · on when: the change calls a library or API new to the repo or version-dependent → skill: source-check · gate: every API claim cited or marked `UNVERIFIED:`

## Build
- [x] tdd · Write one behaviour test at the public seam, watch it fail, then write the code that makes it pass → skill: tdd · gate: test output shows red, then green

## Prove
- [x] prove · Run the full test suite, then exercise the new behaviour on its real surface (command, endpoint or page) → gate: suite passes and the real output is shown
- [ ] simplify · Run a cleanup pass over the diff · on when: the code took more than one attempt to get green → skill: simplify · gate: diff is smaller or unchanged and tests stay green

## Ship
- [x] review · Review the diff against the restated goal and the repo's standards → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Write the commit message and PR body with the test output under Verification → skill: commit-and-pr · gate: commit created
