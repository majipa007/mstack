---
id: bugfix-wrong-output
kind: bug
title: Wrong output — returns X, should be Y, and never worked
when:
  - "returns X, should be Y", a wrong total, filter, mapping, format or rendered value
  - no error is raised and no known-good state exists
not_when:
  - it used to work, or a known-good commit exists → bugfix-regression
  - an exception or stack trace → bugfix-crash
  - wrong only sometimes → bugfix-flaky
  - wrong only in one environment → bugfix-config
  - the expected behaviour was never specified and is new → feature-small
reply: the input, the wrong and the expected output with the expected value's source, the first wrong stage, the fix, and the failing-then-passing test output
---

## Define
- [x] restate · Restate one concrete example: input, actual output, expected output → gate: one-line example in the plan file
- [x] expected · Source the expected value from the requirement, spec, docs or the user's words, never from the current code → gate: expected value cited with its source
- [ ] grill · Settle the expected behaviour with the user · on when: sources are silent, ambiguous or disagree → skill: grilling · gate: agreed behaviour written in the plan file
- [ ] domain · Correct the term or rule the code misread in the glossary · on when: the bug comes from a misnamed or misunderstood domain concept → skill: domain-model · gate: glossary entry added or corrected

## Build
- [x] failing-test · Write a test that asserts the expected output for the restated example → skill: tdd · gate: test is red with actual vs expected in the output
- [ ] edge-cases · Add table cases around the example: empty, zero, negative, maximum, rounding, timezone, locale · on when: the logic is a calculation, parse, date or number format → skill: tdd · gate: each case's red or green predicted and matched before the fix
- [x] root-cause · Binary-search the path from input to output, printing the intermediate value at each stage, to the first stage where it goes wrong → skill: diagnose · gate: first wrong stage named with its line and the value seen there
- [x] fix · Fix the rule at that stage with the smallest diff, and every other place the same rule is applied; record the red test output in the plan Log before the fix → gate: test goes green
- [ ] migration · Write the schema or data change as a reversible migration with up and down; expand first, contract in a later change · on when: the fix changes the schema or stored data → gate: up, down, up run clean against a local copy of the schema, output shown

## Prove
- [x] prove · Run the original example on the real surface (CLI, endpoint, page) and the full test suite → gate: output equals the expected value and the suite passes
- [ ] blast-radius · Check consumers that may rely on the old wrong output · on when: other code, reports or integrations read this output → skill: blast-radius · gate: each consumer listed with verdict
- [ ] data-impact · Count stored or sent records that carry the wrong value, by query, without copying them · on when: wrong values were persisted or sent → gate: query and count recorded in the plan file

## Ship
- [x] review · Review the diff against the spec and the repo's standards → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Write the commit message and PR body, citing the expected value's source → skill: commit-and-pr · gate: commit created
- [ ] retro · Turn the lesson into a check so the rule cannot drift again · on when: the same rule was wrong elsewhere before → skill: retro · gate: new check fails on the old bug
