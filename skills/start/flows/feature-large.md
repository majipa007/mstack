---
id: feature-large
kind: feature
title: Large feature — several sessions, a spec and tickets
when:
  - spans several sessions, several PRs or more than one module
  - an epic, release or migration that adds behaviour
  - an approved spec exists and the whole of it is to be built
not_when:
  - fits one session and one PR → feature-standard
  - the change is mainly screens, layout or interaction in one session → feature-ui
  - the goal is to learn or estimate, with no intent to ship yet → spike
  - behaviour stays the same and only the structure changes → refactor
  - the change is cloud resources, pipelines or IaC → infra-change
reply: the spec path, tickets in landing order with their status, what shipped with evidence per ticket, the GO / NO-GO with rollback plan, open decisions, and lessons encoded by retro
---

## Define
- [x] restate · Restate the goal, the user, why now, and one Out of scope line → gate: restatement in the plan file
- [ ] wayfinder · Chart a map of decision tickets toward a named destination and resolve one per session · on when: the destination cannot yet be stated in one sentence → skill: wayfinder · gate: map file written and the destination stated in one sentence
- [x] grilling · Find the facts in the code yourself, then ask the open decisions in numbered rounds, each with a recommended answer → skill: grilling · gate: restate block confirmed by an unhedged user reply
- [x] domain-model · Add new terms to the glossary and record hard-to-reverse decisions as ADRs → skill: domain-model · gate: glossary and ADR changes in the diff, or `n/a: reason` in the plan file
- [ ] source-check · Cite the docs for each version-dependent framework or API the spec relies on · on when: the feature depends on a library or API new to the repo → skill: source-check · gate: every API claim cited or marked `UNVERIFIED:`
- [ ] prototype · Settle a design fork by building throwaway variants instead of asking · on when: an open decision could be settled by running something → skill: prototype · gate: decision and its evidence recorded in the plan file
- [ ] arena · Build competing architectures from one brief and score them on a hidden rubric · on when: two or more valid shapes survive grilling → skill: arena · gate: rubric scores recorded and a base picked
- [x] spec · Write the spec: assumptions, Always / Ask first / Never boundaries (personal-data collection, retention, cross-border transfer and third-party sharing under Ask first), success criteria as numbers each naming its signal, agreed test seams → skill: spec · gate: spec saved at one path and approved by an unhedged user reply
- [x] tickets · Split the spec into vertical slices with blocking edges and unit / live / perf boxes, one markdown file per ticket, ordered risk-first → skill: tickets · gate: every ticket is end-to-end with a check, and the open frontier is listed

## Build
- [x] implement · Work the ticket frontier in dependency order: throughput checkpoint first, then each ticket test-first with one commit per ticket; log out-of-scope finds as Noticed, not touching → skill: implement · gate: each ticket red then green, committed alone, and ticked in its file
- [ ] swarm · Run independent frontier tickets in parallel worktrees, one fresh worker per ticket · on when: the frontier holds three or more tickets with no shared files → skill: swarm · gate: no two workers wrote the same file and each merge is green
- [ ] constraints · Check the diff for bar-lowering moves (skipped tests, loosened asserts, widened types) · on when: a test was hard to make pass → skill: constraints · gate: none of the moves present in the diff
- [ ] handoff · Write a handoff note at each session boundary · on when: work stops with tickets still open → skill: handoff · gate: handoff file names the next ticket and the plan file path

## Prove
- [x] prove · Run the full suite and each ticket's live box on the real surface, then check every spec success criterion → gate: each criterion marked met with evidence, or listed as unproven
- [ ] blast-radius · Check callers and neighbours of changed shared code · on when: a ticket touches a shared module or public interface → skill: blast-radius · gate: each caller listed with a verdict and the one fact it is safe because of
- [ ] security-review · Run a security review of the pending changes · on when: the feature touches auth, input parsing, secrets or stored data → skill: security-review · gate: each finding fixed or answered
- [ ] interrogate · Run an adversarial review where every finding must be reproduced by a run · on when: the design was contested during grilling → skill: interrogate · gate: every kept finding backed by a run
- [ ] simplify · Run a cleanup pass over the whole range · on when: tickets were built by several workers → skill: simplify · gate: behaviour unchanged and tests green

## Ship
- [x] review · Review the commit range against the spec on Standards, Spec and Correctness → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Order the commits and write one PR body per ticket or safe batch: Why first, real output under Verification → skill: commit-and-pr · gate: commits created and PR bodies written
- [x] ship · Write the release gate: GO / NO-GO, rollback plan (trigger, procedure, recovery time), rollout thresholds, and a check that each success criterion's signal exists → skill: ship · gate: GO / NO-GO written with a rollback plan
- [x] retro · Turn this feature's lessons into checks at the highest level that works (types, lint, test, docs last) → skill: retro · gate: each accepted lesson has a check that fails on the old mistake, or a rejection reason
