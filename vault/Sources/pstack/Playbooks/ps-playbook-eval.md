---
type: source-playbook
author: Lauren Tan
pack: pstack
name: Eval
source_path: skills/poteto-mode/playbooks/eval.md
upstream_commit: b1fbf4b
lines: 25
phase: meta-routing
invocation: by-reference
tier: nice
converges_into: ["[[mstack-compare-options]]"]
tags: [skill, playbook, pack/pstack, phase/meta-routing, tier/nice]
updated: 26/11/2026
---

# Eval

> Blinded experiment design for testing a skill or prompt variant: organic prompt, sanitized names, hidden rubric, cross-family judge, and chain-following graded from transcripts, never self-report.

## What it does

Measures whether a variant (skill, principle, prompt) changes agent behaviour, without the candidates knowing they are being tested.

## When it fires

Read by path when `/poteto-mode` matches the task to "Eval" in its playbook list (`skills/poteto-mode/SKILL.md:110`), i.e. testing whether a skill or prompt variant changes behaviour. Not model-invoked.

## How it works

Blinding non-negotiables: no `eval`/`test`/`judge`/`rubric`/`benchmark`-style words anywhere a candidate sees; organic prompt; no chain-eliciting cues; sanitized dir names; candidates don't know others exist; judge sees sanitized labels only; one judge scores both variant sets on one scale.

1. Frame: variant under test, success behaviour, 3-6 criterion rubric held back from candidates.
2. Sanitized per-candidate environments with realistic planted context.
3. One organic prompt.
4. N parallel candidates on different models (arena Phase B).
5. One blinded judge from a different family (arena Phase C).
6. Verify the chain from transcripts (files actually opened), scoped to the active workspace.
7. Read every output yourself; disagreement with the judge means bias or an ambiguous rubric.

## Notable ideas

- "Grade chain-following from code shape, not self-report." (`skills/poteto-mode/playbooks/eval.md:9`)
- "Verify the chain from transcripts, not self-report." (`eval.md:22`)
- Do not glob across other workspaces' transcripts: "reads private chats from unrelated projects" (`eval.md:22`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Blinding rules prevent eval-awareness | Cross-family judge needs a non-Claude model in Claude Code |
| Transcript-based grading beats self-report | Expensive (N candidates plus judge) |
| Human reads every output, not only the judge | Measures behaviour quality, not trigger firing (Osmani covers that) |

## Convergence

**Decision: NICE. Closest draft target is [[mstack-compare-options]]** (it reuses arena's fan-out and judge phases). No `mstack-eval` target exists.

- Blinding rules and transcript grading → an "eval mode" section of [[mstack-compare-options]] for comparing skill variants.
- mstack's own skill-firing evals follow Osmani's fires / stays-quiet pairs (synthesis §7.2 item 4), authored via [[mstack-write-for-ai]].
- **PDPA flag:** a cross-vendor judge sends code and prompts to a third party (synthesis Q9): compliance review before use. Transcript reading stays workspace-scoped with PII redacted.
- A dedicated behaviour-eval flow is not in the draft; if wanted, log it in [[Gaps]].

## As an mstack flow

Initiator route: **evaluate a skill or prompt change**. Cues: "does this skill help", "A/B these prompts", "compare variants". Rare; offered only on explicit ask.

- [x] Frame variant, success behaviour, hidden rubric (3-6 criteria) → [[mstack-compare-options]]
- [x] Sanitized environments and one organic prompt → [[mstack-compare-options]]
- [x] Spawn N candidates in parallel, same prompt → [[mstack-compare-options]]
- [ ] Cross-vendor judge (PDPA / third-party sharing review first) → [[mstack-compare-options]]
- [x] Blinded Claude judge on sanitized labels → [[mstack-compare-options]]
- [x] Grade chain-following from workspace transcripts and code shape → [[mstack-compare-options]]
- [x] Read every output; reconcile with judge; recommend promote or not → [[mstack-compare-options]]
- [ ] Trigger-firing check (fires / stays-quiet pair) → [[mstack-write-for-ai]]

## Related

- Siblings: [[ps-playbook-authoring-a-skill]] · [[ps-playbook-hillclimb]] · [[_pstack]]
- pstack skills: [[ps-arena]] · [[ps-swarm]] · [[ps-reflect]]
- Cluster: none (closest: [[Cluster - Writing]] for skill authoring)
- Other packs: [[ao-using-agent-skills]] · [[mp-writing-for-agents]]
