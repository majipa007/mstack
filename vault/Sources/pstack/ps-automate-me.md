---
type: source-skill
author: Lauren Tan
pack: pstack
name: automate-me
source_path: skills/automate-me/SKILL.md
upstream_commit: b1fbf4b
lines: 104
phase: meta-routing
invocation: user-only
tier: nice
cluster: "[[Cluster - Routing]]"
converges_into: ["[[mstack-start]]", "[[mstack-setup]]", "[[mstack-retro]]"]
tags: [skill, pack/pstack, phase/meta-routing, tier/nice]
updated: 26/11/2026
---

# automate-me

> Mine the user's recent transcripts plus a short multi-choice interview into a personal `<handle>-mode` routing skill.

## What it does

Turns pstack's single-router pattern (`poteto-mode`) into something each user owns. Orchestrates three things: a transcript-mining pass, Cursor's `create-skill`, and [[ps-unslop]].

## When it fires

- `disable-model-invocation: true`. "automate me", "create/update/refresh my -mode skill", "capture my working style into a skill".
- Not for task-specific skills or one narrow workflow (`skills/automate-me/SKILL.md:100-103`).

## How it works

0. Check for an existing `*-mode` skill; default to update mode (mine only history since its last edit).
1. Mine workspace-scoped transcripts with parallel subagents over about three time slices; keep signals seen in ≥2 slices.
2. Ask the user directly with a structured multi-choice tool: 1-2 questions, 4-6 options, multi-select, then one free-form question.
3. Cluster into sections: response style, autonomy, understand first, subagents, discipline, verify, process, skills. Only where the user has a non-default rule.
4. Draft via `create-skill`, `disable-model-invocation: true` by default; description triggers on the user's handle, not generic keywords.
5. Unslop and iterate with the user ("vibe-check"; no benchmark loop).
6. Land via worktree and PR.

## Notable ideas

- "Patterns seen in 2+ slices are high-confidence. Lone signals are weak and usually get dropped." (`skills/automate-me/SKILL.md:40`)
- Structured multi-choice questions: "Use the `AskQuestion` tool (structured multi-choice) rather than asking the user to type from scratch." (`skills/automate-me/SKILL.md:44`)
- "'Communicate clearly' is not a section. 'Short paragraphs. Tables when comparing options. Bullets only when items are genuinely parallel.' is." (`skills/automate-me/SKILL.md:90`)
- Workspace scoping: "Don't glob across `~/.cursor/projects/*/`." (`skills/automate-me/SKILL.md:29`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Builds the user's own router from evidence, not guesses | Cursor-specific tools (`AskQuestion`, `create-skill`, `agent-transcripts/`) |
| Multi-choice interview keeps user effort low | Transcript mining touches personal data (PDPA flag) |
| 2-slice confidence rule prevents overfitting | Output quality judged only by vibe-check |

## Convergence

**Decision: NICE. Most directly relevant source for [[mstack-start]].** The user wants an initiator that proposes a pipeline and asks via checkboxes "add or remove any step"; this skill already does the closest thing in any pack.

- Into [[mstack-start]]: the checkbox interaction. Claude Code's `AskUserQuestion` (multi-select) replaces Cursor `AskQuestion`: present the proposed steps pre-ticked, 4-6 options per question, one free-form "anything to add?" at the end, never 20 questions. Also "update, don't restart": an edited pipeline for a task type is saved and offered next time.
- Into [[mstack-setup]]: an optional "learn my defaults" step that mines this workspace's history to pre-tick steps per task type (bug fix, feature, perf). Keep the ≥2-slice rule and "only non-default rules become sections".
- Into [[mstack-retro]]: repeated edits the user makes to proposed pipelines are retro input (promote to the flow default).
- **PDPA / InCorp_SG flag:** transcript mining reads chat history that may hold customer personal data. Keep it opt-in, workspace-scoped, redact PII ([Customer Name], [NRIC]), never send excerpts to non-Claude models, and get compliance review before enabling (synthesis Q16). Writing a global mode file or `~/.claude/CLAUDE.md` is harness config: human review.
- Not kept: Cursor paths, `create-skill` dependency (use [[mstack-writing-for-agents]] instead).

## Related

- pstack: [[ps-poteto-mode]], [[ps-poteto-help]], [[ps-reflect]], [[ps-recall]], [[ps-unslop]], [[ps-playbook-authoring-a-skill]]
- Cluster: [[Cluster - Routing]]
- Matt Pocock: [[mp-ask-matt]], [[mp-setup-matt-pocock-skills]], [[mp-to-questionnaire]], [[mp-writing-for-agents]]
- Addy Osmani: [[ao-using-agent-skills]], [[ao-interview-me]]
- mstack: [[mstack-start]], [[mstack-setup]], [[mstack-retro]], [[mstack-recall]], [[mstack-writing-for-agents]]
