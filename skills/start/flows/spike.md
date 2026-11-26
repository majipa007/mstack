---
id: spike
kind: spike
title: Spike — answer a question by reading, researching or a throwaway prototype
when:
  - "how does", "where does", "why is it like this", "would X be fast enough", "which is better"
  - "don't change code yet", or the deliverable is an answer or recommendation
  - a design fork you could settle by running something
not_when:
  - something is broken now → bugfix-wrong-output
  - the answer is known and the change is wanted → feature-standard
  - the change itself is a docs page → docs
reply: the answer first, then the evidence for each claim (file:line, command output, cited source), claims marked measured, inferred or guess, and the flow to run next if a change follows
---

## Define
- [x] question · Restate the question and what evidence would settle it; keep the work read-only or in a throwaway scratch folder → gate: question, done predicate and scratch path in the plan file
- [ ] decision · Name the decision a prototype exists to make · on when: the question is a design fork → skill: prototype · gate: decision named, with the options it chooses between

## Build
- [x] trace · Trace the code that answers the question; use a subagent for bulk reading → gate: each finding tied to a file:line
- [ ] source-check · Read the official docs for the versions in use · on when: the answer depends on an external library, SDK or cloud API → skill: source-check · gate: each external claim cited or marked `UNVERIFIED:`
- [ ] history · Read the commits and PRs behind the current shape · on when: the question is "why is it like this" → skill: source-check · gate: each motive cited to a commit or PR, or marked inferred
- [ ] prototype · Build throwaway variants behind one labelled switch and observe them · on when: the question is settled by running something → skill: prototype · gate: screenshot or logged output per variant
- [ ] measure · Take the numbers the question turns on · on when: the question is about speed, size or cost → skill: measure · gate: numbers recorded with the command, run count and spread

## Prove
- [x] evidence · Check every claim in the answer against its evidence and label it measured, inferred or guess → gate: no unlabelled claim in the draft answer

## Ship
- [x] answer · Write the answer as Overview, Key Concepts, How It Works, Where Things Live, Gotchas, or a recommendation with a tradeoffs table → gate: answer delivered in one of the two shapes, every section or table row filled, each claim labelled measured, inferred or guess
- [x] clean · Leave the repo as found; keep throwaway work only in the scratch folder → gate: git status shows no tracked changes
- [ ] adr · Record the decision the spike settled · on when: the answer settles a design choice → skill: domain-model · gate: ADR file written
- [ ] unslop · Plain-prose pass on the answer · on when: the answer goes to readers beyond the requester → skill: unslop · gate: rule ids that fired listed and fixed
