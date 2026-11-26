---
id: feature-standard
kind: feature
title: Standard feature — one session, a few decisions open
when:
  - adds new behaviour across several files or one module
  - a few design decisions are still open (data shape, interface, edge cases)
  - fits one session and one PR, or one ticket from an existing spec
not_when:
  - one or two files with an obvious approach → feature-small
  - several sessions or PRs, or the destination is unclear → feature-large
  - the change is mainly screens, layout or interaction → feature-ui
  - the goal is to learn whether something works, with no intent to ship it → spike
  - behaviour stays the same and only the structure changes → refactor
reply: what was built, each decision and why (a table for rejected alternatives), the throughput checkpoint, test and real-surface evidence, the Noticed-not-touching list, and open decisions
---

## Define
- [x] restate · Restate the goal, the user, the smallest change that meets it, and one Out of scope line → gate: restatement in the plan file
- [x] grilling · Find the facts in the code yourself, then ask the open decisions in numbered rounds, each with a recommended answer → skill: grilling · gate: restate block confirmed by an unhedged user reply
- [ ] personal-data · List personal data the feature collects, stores, retains, sends cross-border or shares with a third party · on when: the feature reads or writes user or customer records → gate: list in the plan file, or `none` with the tables or fields checked
- [ ] domain-model · Add new or contested terms to the glossary and record a hard-to-reverse decision as an ADR · on when: grilling surfaced a new domain term or a decision worth an ADR → skill: domain-model · gate: glossary entry or ADR file in the diff
- [ ] source-check · Cite the docs for each version-dependent framework or API call · on when: the change relies on a library or API new to the repo → skill: source-check · gate: every API claim cited or marked `UNVERIFIED:`
- [ ] prototype · Settle a design fork by building throwaway variants instead of asking · on when: an open decision could be settled by running something → skill: prototype · gate: decision and its evidence recorded in the plan file; prototype code absent from the feature branch

## Build
- [x] implement · Run the change as one ticket: write the throughput checkpoint (blocking first steps, independent workstreams, shared mutable state, smallest safe decomposition; `n/a: reason` allowed) and name the data shape → skill: implement · gate: four checkpoint items and the data shape written in the plan file
- [x] tdd · Build slice by slice, each test-first at the agreed seam, one commit per slice; log out-of-scope finds as Noticed, not touching → skill: tdd · gate: each slice red then green and committed alone
- [ ] migration · Write the schema or data change as a reversible migration with up and down; expand first, contract in a later change · on when: the feature changes the schema or stored data → gate: up, down, up run clean against a local copy of the schema, output shown
- [ ] arena · Build competing implementations from one brief and score them on a hidden rubric · on when: two or more valid implementation shapes survive grilling → skill: arena · gate: rubric scores recorded and a base picked
- [ ] constraints · Check the diff for bar-lowering moves (skipped tests, loosened asserts, widened types) · on when: a test was hard to make pass → skill: constraints · gate: none of the moves present in the diff

## Prove
- [x] prove · Run typecheck and the full suite, then exercise the feature on its matching surface → gate: suite passes and output from the matching surface is shown, or the surface gap is logged as unproven
- [ ] blast-radius · Check callers and neighbours of changed shared code · on when: the change touches a shared module or public interface → skill: blast-radius · gate: each caller listed with a verdict and the one fact it is safe because of
- [ ] security-review · Run a security review of the pending changes · on when: the change touches auth, input parsing, file access or stored data → skill: security-review · gate: each finding fixed or answered
- [ ] simplify · Run a cleanup pass over the diff · on when: the diff grew past the files named in the checkpoint → skill: simplify · gate: behaviour unchanged and tests green
- [ ] interrogate · Run an adversarial review where every finding must be reproduced by a run · on when: the design was contested during grilling → skill: interrogate · gate: every kept finding backed by a run

## Ship
- [x] review · Review the commit range on Standards, Spec and Correctness; fix findings before the final commit → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Order the commits and write the PR body: Why first, real output under Verification → skill: commit-and-pr · gate: commits created and PR body written
- [ ] retro · Turn a lesson from this session into a check (type, lint or test) · on when: a mistake repeated in this session → skill: retro · gate: new check fails on the old mistake
