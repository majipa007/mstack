---
id: review
kind: review
title: Review — someone else's change, PR or branch
when:
  - "review this PR / branch / diff", "review since X", a pasted diff to check
  - "is this safe to merge", "what could this break"
not_when:
  - the change is yours and still being written → feature-standard
  - the review asks why something is broken → bugfix-wrong-output
  - the question is how existing code works, with no change under review → spike
reply: the intent restated, findings by axis (standards, spec, correctness) with severity and evidence, the dropped list, and a merge verdict
---

## Define
- [x] pin · Pin the fixed point and the head ref; confirm the diff is non-empty → gate: base and head refs named with the diff stat
- [x] intent · Restate the change's intent from the PR body, ticket or spec, quoted → gate: one-line intent with its source

## Build
- [x] review · Review standards, spec match and correctness in separate passes → skill: review-diff · gate: report with all three axes
- [ ] blast-radius · Find what the change breaks outside the diff and prove the one fact it is safe because of · on when: the change touches shared code, wire formats or config → skill: blast-radius · gate: the one fact named and proved with a run
- [ ] interrogate · Run adversaries that try to break the change, keeping only findings proved by a run · on when: the change is risky or the design is contested → skill: interrogate · gate: findings and dropped list, each finding with its command
- [ ] security-review · Review untrusted input, auth, secrets and data handling · on when: the change touches auth, input parsing, secrets or personal data → skill: security-review · gate: each finding with file:line

## Prove
- [x] filter · Check each finding against callers, guards and tests; label it regression or pre-existing, with a severity → gate: each kept finding has a run, a file:line or a failing test
- [x] run · Check out the head ref and run the suite → gate: suite output recorded

## Ship
- [x] report · Write the review report with a merge verdict: approve, approve with nits, or changes needed → gate: verdict stated with the findings that drive it
- [ ] comments · Draft one comment per kept finding, anchored to file:line · on when: the user wants comments for the PR → gate: one drafted comment per kept finding
