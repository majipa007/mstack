---
type: source-skill
author: Lauren Tan
pack: pstack
name: reproduce-and-fix-issues
source_path: automations/benny/skills/reproduce-and-fix-issues/SKILL.md
upstream_commit: b1fbf4b
lines: 310
phase: debugging
invocation: user-only
tier: drop
converges_into: ["[[Dropped]]"]
tags: [skill, pack/pstack, phase/debugging, tier/drop]
updated: 26/11/2026
---

# reproduce-and-fix-issues

> Benny's repro automation: wait for a trusted triage verdict, reproduce the bug twice through the real UI, verify existing fixes, and open at most one bounded draft PR with before-and-after proof.

## What it does

Picks up a triaged Slack bug, applies ownership gates, drives the real app through a configured control adapter to reproduce the exact symptom twice, has a media reviewer confirm the broken state, and only then attempts a bounded root-cause fix. After-proof must also come from the running build. Output is a draft PR, never a merge.

## When it fires

- `disable-model-invocation: true`. Read only by the configured Benny repro automation in Cursor, after a `[benny:*]` marker from the trusted triage identity.

## How it works

1. Freeze source coordinates; wait for the triage contract (marker from the configured identity).
2. Ownership and fix-artifact gates: skip if someone is fixing it or a fix already exists.
3. Load and check the control adapter and feature map; fail closed if missing.
4. Study the report; name the correct and the broken final state.
5. Reproduce twice through the real UI; capture evidence; a reviewer confirms it.
6. Report the repro outcome; verify any existing fix (confirmed / insufficient / inconclusive).
7. Qualify a bounded fix (seven-condition gate), root-cause it, use `tdd` when cheap.
8. Prove the fix twice on the patched build, smoke the blast radius, open a draft PR only.

## Notable ideas

- "The exact discriminating symptom must appear twice through real UI interaction." (`automations/benny/skills/reproduce-and-fix-issues/SKILL.md:25`)
- "State inspection may confirm an observation. It must not inject or force the symptom." (`automations/benny/skills/reproduce-and-fix-issues/SKILL.md:26`)
- "A compile, unit test, code review, or plausible diff is not after evidence." (`automations/benny/skills/reproduce-and-fix-issues/SKILL.md:280`)
- "Judge the requested action, not the presence of a bot." (`automations/benny/skills/reproduce-and-fix-issues/SKILL.md:95`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Highest repro rigour in any of the three packs | Needs a user-built control adapter and per-feature map |
| "Inconclusive" is an allowed, honest outcome | Slack + Cursor Automations only; work in progress |
| Bounded: draft PR only, gates before any fix | 310 lines; too heavy for an interactive session |

## Convergence

**Decision: DROP** as a skill (synthesis §4.2). Listed in [[Dropped]] with "Bug flow already covers it".

- Repro standards ("twice", "no injected symptom", "after-proof on the running build", "inconclusive" label) feed [[mstack-flow-bug-fix]] and [[mstack-root-cause-analysis]] as rules, not text.
- "A plausible diff is not proof" reinforces [[mstack-principle-prove-it-works]].
- Ownership / existing-fix check before starting is a candidate step the [[mstack-start]] can propose in the bug-fix pipeline.

## Related

- pstack: [[ps-triage-issue-reports]], [[ps-setup-benny]], [[ps-playbook-bug-fix]], [[ps-principle-fix-root-causes]], [[ps-create-verification-skill]]
- Matt Pocock: [[mp-diagnosing-bugs]], [[mp-tdd]]
- Addy Osmani: [[ao-debugging-and-error-recovery]], [[ao-browser-testing-with-devtools]]
- Cluster: [[Cluster - Debugging]]
- mstack: [[Dropped]], [[mstack-flow-bug-fix]], [[mstack-root-cause-analysis]], [[mstack-principle-prove-it-works]]
