---
id: bugfix-flaky
kind: bug
title: Flaky — fails intermittently, passes on retry
when:
  - passes on retry, fails "sometimes", "randomly" or "only in CI now and then"
  - fails depending on test order, parallelism, load or time of day
not_when:
  - fails every time → bugfix-crash or bugfix-wrong-output
  - fails every time, but only in one environment → bugfix-config
  - fails consistently since a known change → bugfix-regression
  - slow rather than failing → bugfix-perf
reply: the failure, the repro rate before and after with the run counts, the mechanism (timing, shared state, order, randomness or environment), the fix, and the repeat-run proof
---

## Define
- [x] restate · Restate the failing test or behaviour, its failure message and where it fails (local, CI, which runner) → gate: one-line restatement in the plan file
- [ ] history · Read CI history for the first failure and how often it fails · on when: CI logs or retry records exist → gate: first-seen date or commit and failure frequency recorded

## Build
- [x] loop · Wrap the failing case in a repeat-run command that prints failures out of N → skill: diagnose · gate: the command prints k/N with k above zero
- [x] raise-rate · Raise the repro rate before any fix: add delay, load or a CPU limit (timing); shuffle order or isolate (state); pin or vary the seed (randomness); match CI's env (environment); keep each knob that raises the rate → skill: diagnose · gate: rate at 50% or higher, or deterministic, with the knobs named
- [ ] shared-state · Find state shared between tests or threads: globals, database rows, temp files, ports, clocks, caches · on when: it fails only alongside other tests or in parallel → skill: diagnose · gate: shared resource named and shown to flip the result
- [ ] timeline · Add timestamped tagged logs around awaits, callbacks and timers and compare a passing and a failing run · on when: the case involves async work, network calls or timers → skill: diagnose · gate: two log timelines show the ordering that breaks
- [x] root-cause · Name the mechanism and prove it by forcing it → skill: diagnose · gate: forcing the mechanism fails the case N/N
- [x] failing-test · Turn the forced mechanism into a test that fails every run without the fix → skill: tdd · gate: test is red on every run
- [x] fix · Fix the race or the shared state itself; use a retry or longer timeout only for a legitimate external wait; record the red test output in the plan Log before the fix → gate: test goes green

## Prove
- [x] repeat-run · Re-run the loop with the rate-raising knobs on, with N large enough that the old rate would show at least 5 failures, then run the full suite → gate: 0/N failures with N and the old rate shown, and the suite passes
- [ ] ci-runs · Re-run the CI job several times on the fix · on when: the flake appeared only in CI → gate: consecutive green CI runs linked
- [ ] unquarantine · Remove the test from any skip, quarantine or auto-retry list · on when: the test was quarantined or retried → gate: test runs once, unretried, and passes in the suite

## Ship
- [x] review · Review the diff against the spec and the repo's standards → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Write the commit message and PR body with the mechanism and the before and after rates → skill: commit-and-pr · gate: commit created
- [ ] retro · Turn the mechanism into a check (lint for sleeps in tests, isolated fixtures, seeded randomness) · on when: another test flaked from the same mechanism → skill: retro · gate: new check fails on the old code
