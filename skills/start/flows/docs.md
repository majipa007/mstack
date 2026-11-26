---
id: docs
kind: docs
title: Docs — README, guide, ADR, runbook or agent instructions
when:
  - the deliverable is prose: README, how-to, reference page, ADR, runbook, changelog
  - agent-facing text: SKILL.md, CLAUDE.md, AGENTS.md, prompts
not_when:
  - the docs page needs research before it can be written → spike
  - a typo or one-line wording fix the user fully specified → quick
  - code comments alongside a code change → feature-small
reply: the files written, the audience and mode of each, which commands or samples were run to check them, and the writing pass applied
---

## Define
- [x] audience · Name the reader (human or agent) and the one mode (tutorial, how-to, reference, explanation) per page → gate: reader and mode written in the plan file
- [ ] terms · Check terms against the glossary and add new ones · on when: the doc introduces or redefines domain terms → skill: domain-model · gate: every term used is in the glossary
- [ ] grill · Settle the decision the ADR records · on when: the doc is an ADR and the decision is still open → skill: grilling · gate: decision and rejected options stated

## Build
- [x] facts · Read the code, config or commands the doc describes → gate: each fact in the outline tied to a file:line or command
- [x] draft · Write the doc in the chosen mode, short sentences, one mode per page → gate: draft file written with every outline fact from `facts` present, and one mode per page

## Prove
- [x] run · Run every command and code sample in the doc and check every link and path → gate: each sample's output matches what the doc says
- [ ] agent-pass · Tighten agent-facing text: positive prompts, front-loaded leading words, checkable gates · on when: the reader is an agent → skill: writing-for-agents · gate: every instruction ends on a checkable condition
- [ ] human-pass · Plain-prose pass for human readers · on when: the reader is a human → skill: unslop · gate: rule ids that fired listed and fixed

## Ship
- [x] review · Review the diff against the reader and mode named in Define → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Write the commit message and PR body → skill: commit-and-pr · gate: commit created
