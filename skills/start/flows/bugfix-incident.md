---
id: bugfix-incident
kind: bug
title: Production incident — down or degraded, users affected now
when:
  - production is down, erroring or degraded right now
  - users or customers are affected, alerts are firing, error rate spiked after a deploy
not_when:
  - production is healthy and the bug was found in testing → bugfix-crash or bugfix-wrong-output
  - only a non-production environment is broken → bugfix-config
  - service is restored and a known change caused it → bugfix-regression
  - a vulnerability with no active impact → bugfix-security
reply: impact and timeline (DD/MM/YYYY HH:MM SGT), the mitigation and when service recovered, the root cause, the fix, its proof, and the postmortem path
---

## Define
- [x] impact · State what is broken, who is affected (counts, never customer names), since when, and severity; open a timestamped incident log in the plan file, record customer identifiers only as placeholders ([Customer Name], [NRIC]), and add every action and finding as it happens → gate: impact statement with start time, detection time and first actions in the plan file
- [x] last-change · List changes in the window before onset: deploys, config and flag changes, infra changes, traffic shifts → gate: change list with times, or "none in window"
- [ ] status-update · Draft a status update for stakeholders: impact, current action, next update time · on when: users or other teams are affected → gate: draft in the plan file

## Build
- [x] mitigate · Pick and apply the fastest safe mitigation: roll back the last change, disable the flag, fail over, scale, or block the bad traffic; state how to undo it → gate: health signal (error rate, latency, health check) back to normal, shown by its output
- [ ] forensics · Read the logs, traces or dumps captured during the incident and map them to source · on when: the fault cannot be reproduced off production → skill: diagnose · gate: cited diagnosis naming file and line, with excerpts redacted to placeholders ([Customer Name], [NRIC])
- [x] root-cause · Reproduce the fault off production and find the first wrong decision → skill: diagnose · gate: root cause stated with its commit, config or line, confirmed by a run
- [x] failing-test · Write a test that fails for the reason production failed → skill: tdd · gate: test is red with the incident's symptom in the output
- [x] fix · Fix the root cause with the smallest diff; record the red test output in the plan Log before the fix → gate: test goes green
- [ ] migration · Write the schema or data change as a reversible migration with up and down; expand first, contract in a later change · on when: the fix changes the schema or stored data → gate: up, down, up run clean against a local copy of the schema, output shown

## Prove
- [x] prove · Re-run the repro command and the full test suite → gate: repro command and suite pass
- [x] pre-prod · Run the fixed build in a pre-production environment that matches production → gate: the same health signal is normal with the fix in place
- [ ] blast-radius · Check other services and callers of the failed component for the same fault · on when: the component is shared → skill: blast-radius · gate: each dependant listed with verdict

## Ship
- [x] review · Review the diff against the spec and the repo's standards → skill: review-diff · gate: no open findings, or each one answered
- [x] commit · Write the commit message and PR body, linking the incident log → skill: commit-and-pr · gate: commit created
- [x] postmortem · Write a blameless postmortem: timeline, impact, detection, root cause, mitigation, what went well, action items with owners → skill: retro · gate: postmortem file in the repo with each action item owned and no customer PII in the file
- [ ] detect · Add the alert or signal that would have caught this before users did · on when: users reported the incident before any alert fired → gate: alert shown firing on the incident's condition
