---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Investigation
source_path: skills/poteto-mode/playbooks/investigation.md
upstream_commit: b1fbf4b
lines: 14
phase: learning-retro
invocation: by-reference
tier: nice
cluster: "[[Cluster - Research]]"
converges_into: ["[[mstack-start]]"]
tags: [skill, playbook, pack/pstack, phase/learning-retro, tier/nice]
updated: 26/11/2026
---

# Investigation

> Read-only: trace the code, route motivation questions to `why`, answer with a fixed five-part structure or a tradeoffs table. No code change.

## What it does

Produces a cited explanation or a recommendation. If the investigation precedes a code change, hand back and re-route to Bug fix or Feature.

## When it fires

Read by path when `/poteto-mode` matches the task to "Investigation" in its playbook list (`skills/poteto-mode/SKILL.md:110`): a question needing a cited explanation or recommendation, not a code change. The source names one cue explicitly: "are we sure?" answers (`investigation.md:14`).

## How it works

1. Trace the code; motivation questions also go through `why`.
2. Throughput checkpoint stays one line: `n/a, read-only investigation`.
3. Output: Overview / Key Concepts / How It Works / Where Things Live / Gotchas, or a recommendation with a tradeoffs table.
4. Apply `unslop` to the reply.

Reply: the output; for "are we sure?" give real judgment and push back on a wrong premise.

## Notable ideas

- "Investigation requests are read-only." (`skills/poteto-mode/playbooks/investigation.md:5`)
- Fixed output structure: "Overview / Key Concepts / How It Works / Where Things Live / Gotchas" (`investigation.md:9`)
- "No PR, no babysit, no `architect` unless the investigation precedes a code change." (`investigation.md:12`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Read-only boundary stated, so no accidental edits | No citation format or evidence labels |
| Better output structure than the `how` skill | Depends on user-only `why` and `unslop` |
| Explicit re-route when code change follows | |

## Convergence

**Decision: NICE. The route belongs to [[mstack-start]]; the "understand" skill is an open gap ([[Gaps]] G8).**

- The read-only route, five-part output and "re-route if a change follows" go into the initiator's route table.
- Synthesis cluster 12 merges `how` + `why` + `teach` + Matt `research` into a possible "understand" skill; it is not in the draft target list. Nearest existing target for external facts is [[mstack-source-check]].
- `why`'s inference labels ("mark your own inferences") align with the L0 measured / inferred / guess rule in [[mstack-always-on]].
- `unslop` pass → [[mstack-unslop]] (user-only, optional).

## As an mstack flow

Initiator route: **question / investigation** (read-only). Cues: "how does", "where does", "why is it like this", "don't change code yet". The initiator shows the read-only promise in the checkbox prompt.

- [x] Restate the question; confirm read-only → [[mstack-always-on]]
- [x] Trace the code (subagent for bulk reading) → [[mstack-start]] (gap: understand skill, see [[Gaps]])
- [ ] History: commits and PRs behind the shape, inferences labelled → `why` mode of the missing understand skill ([[Gaps]])
- [ ] External docs or API facts, cited → [[mstack-source-check]]
- [ ] Domain terms: check or add to glossary → [[mstack-domain-model]]
- [x] Answer: Overview / Key Concepts / How It Works / Where Things Live / Gotchas, or tradeoffs table → [[mstack-start]]
- [ ] Plain-prose pass → [[mstack-unslop]]
- [ ] A change follows: re-route to bug-fix or feature flow → [[mstack-start]]

## Related

- Siblings: [[ps-playbook-runtime-forensics]] · [[ps-playbook-trace-forensics]] · [[ps-playbook-session-pickup]] · [[_pstack]]
- pstack skills: [[ps-how]] · [[ps-why]] · [[ps-teach]] · [[ps-unslop]] · [[ps-poteto-mode]]
- Cluster: [[Cluster - Research]] · [[Cluster - Teach]] · [[Cluster - Routing]]
- Other packs: [[mp-research]] · [[mp-teach]] · [[ao-source-driven-development]] · [[ao-context-engineering]]
