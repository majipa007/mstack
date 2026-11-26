---
id: bugfix-perf
kind: bug
title: Performance regression — it got slower
when:
  - "got slow", "takes N seconds now", timeouts, rising p95 or memory growth
  - a timing, profile or benchmark number that got worse
not_when:
  - returns the wrong result → bugfix-wrong-output
  - production is down or timing out for users now → bugfix-incident
  - slow only in one environment → bugfix-config
  - a speed target for new work, with no regression → feature-standard
reply: the metric, baseline and post-fix medians with run count and range, the delta, the limiter, each kept change, and the ledger path
---

## Define
- [x] restate · Restate the slowdown as a number: metric, workload, current value and the known-good or expected value → gate: one-line restatement with both numbers in the plan file
- [x] target · Set the target from the known-good number, or ask the user for it → gate: target number in the plan file

## Build
- [x] baseline · Build one benchmark command on a workload that reproduces the complaint; check machine load; run it at least 5 times → skill: measure · gate: baseline median and range recorded with the command
- [ ] bisect · Bisect on the measured number between the fast and slow states · on when: a known-fast commit, tag or version exists → skill: measure · gate: first slow commit named with medians either side
- [ ] profile · Capture a profile or trace and query it for the limiter · on when: no known-fast state, or the bisected change alone does not explain the cost → skill: diagnose · gate: limiter named from profile data with its share of the run
- [x] ledger · Open a keep/revert ledger: attempt, hypothesis, change, before, after, delta, tests, verdict → skill: measure · gate: ledger file holds the baseline row
- [x] attempts · Try one change at a time in mantra order (don't do it, don't do it again, do less, do it later, do it when nobody is looking, do it concurrently, do it cheaper); keep a change only if it beats noise with tests green, and fully revert the rest → skill: measure · gate: one ledger row per attempt, neutral rows reverted

## Prove
- [x] remeasure · Run baseline and fix at least 5 times each, alternating; name the limiter and check the delta against its share of the run → skill: measure · gate: medians, ranges and delta recorded with verdict confirmed
- [x] suite · Run the full test suite → gate: suite passes
- [ ] end-to-end · Measure the user-visible path on the real surface · on when: the benchmark is a micro-benchmark → skill: measure · gate: end-to-end number moves the same direction
- [ ] guard · Add a performance budget or benchmark assertion to CI · on when: this path regressed before or is user-facing → skill: constraints · gate: guard fails on the slow commit and passes on the fix

## Ship
- [x] review · Review the diff against the spec and the repo's standards → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Write the commit message and PR body citing baseline, post-fix, delta, run count and ledger path → skill: commit-and-pr · gate: commit created
