---
id: bugfix-regression
kind: bug
title: Regression — worked before, broke after a change
when:
  - "it used to work", or a known-good commit, tag or version exists
  - started failing after a merge, dependency upgrade, config change or deploy
not_when:
  - never worked → bugfix-wrong-output
  - fails only sometimes → bugfix-flaky
  - got slower rather than wrong → bugfix-perf
reply: what broke, the offending change, the root cause, the fix, and the failing-then-passing test output
---

## Define
- [x] restate · Restate expected vs actual behaviour and the last known-good state → gate: one-line restatement in the plan file

## Build
- [x] repro · Reproduce with one command that goes red on demand → skill: diagnose · gate: the command fails on demand
- [ ] bisect · Bisect between the known-good and bad states · on when: a known-good commit or tag exists → gate: first bad commit named
- [x] failing-test · Write a test that fails for the reason the bug fails → skill: tdd · gate: test is red with the bug's symptom in the output
- [x] root-cause · Find the first wrong decision in the offending change → skill: diagnose · gate: root cause stated with the line or commit it lives in
- [x] fix · Fix the root cause with the smallest diff; record the red test output in the plan Log before the fix → gate: test goes green
- [ ] migration · Write the schema or data change as a reversible migration with up and down; expand first, contract in a later change · on when: the fix changes the schema or stored data → gate: up, down, up run clean against a local copy of the schema, output shown

## Prove
- [x] prove · Re-run the original repro command and the full test suite → gate: repro command and suite pass
- [ ] blast-radius · Check callers and neighbours of the changed code for the same flaw · on when: the change touches shared code → skill: blast-radius · gate: each caller listed with verdict

## Ship
- [x] review · Review the diff against the spec and the repo's standards → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Write the commit message and PR body, naming the offending change → skill: commit-and-pr · gate: commit created
- [ ] retro · Turn the lesson into a check (test, lint or type) so this regression cannot return · on when: the same area regressed before → skill: retro · gate: new check fails on the old bug
