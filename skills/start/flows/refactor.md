---
id: refactor
kind: refactor
title: Refactor — structure changes, behaviour stays the same
when:
  - "clean up", "restructure", "extract", "rename across", "no behaviour change"
  - the goal is easier code to read or change, with the same outputs for the same inputs
not_when:
  - adds or changes behaviour → feature-small
  - corrects wrong behaviour → bugfix-wrong-output
  - goal is speed with a number to hit → bugfix-perf
  - a one- or two-file tidy-up with an obvious shape → quick
reply: the target shape, what was subtracted, the behaviour pin and its before-and-after output, and where reader load dropped
---

## Define
- [x] restate · Restate the target structure and the promise "behaviour unchanged" → gate: one-line restatement in the plan file
- [x] shape · Name the missing structure and the target shape as if built today; the reshape deletes branches or invalid states → skill: domain-model · gate: target shape written, with the branches or states it removes
- [ ] expand-contract · Plan expand, migrate callers, contract as separate changes · on when: the API is public or has callers outside this repo → skill: tickets · gate: one ticket per stage, contract last
- [ ] custom · Design a custom run for the restructure · on when: the change is large or crosses many modules → skill: figure-it-out · gate: phase list with a done predicate per phase

## Build
- [x] pin · Pin current behaviour with a characterization test, snapshot or equivalence harness; type check and lint do not count as a pin → skill: tdd · gate: pin passes on the current code and fails when the pinned behaviour is mutated
- [x] subtract · Remove dead code, one-caller wrappers, redundant validators and orphan references first → gate: subtraction committed on its own with the pin green
- [x] reshape · Move in small behaviour-preserving steps; migrate every caller and delete the old API in the same wave → skill: implement · gate: pin green after each step, and a search for the old name finds zero hits in code, strings and docs

## Prove
- [x] equivalence · Prove unchanged behaviour on the real artefact: replay the baseline, run the equivalence script or a smoke run → gate: before and after outputs match
- [x] reader-load · Check that reader load dropped somewhere; revert the reshape if it did not → gate: named file or function with fewer branches, concepts or lines
- [ ] simplify · Run a cleanup pass on the touched code · on when: small leftovers remain after the reshape → skill: simplify · gate: suite green after the pass
- [ ] blast-radius · Check code outside the diff that reads the moved structure (wire formats, reflection, config keys) · on when: names or shapes cross a boundary → skill: blast-radius · gate: each reader listed with verdict

## Ship
- [x] review · Review the diff for standards and for any behaviour change → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Commit in the order subtract, reshape, cleanup, and write the PR body → skill: commit-and-pr · gate: commits created in that order
