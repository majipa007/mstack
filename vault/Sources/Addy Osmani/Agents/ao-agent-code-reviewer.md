---
type: source-agent
author: Addy Osmani
pack: osmani
name: code-reviewer
source_path: agents/code-reviewer.md
upstream_commit: e997ac5
lines: 102
phase: review
invocation: user-only
tier: drop
cluster: "[[Cluster - Code Review]]"
converges_into: ["[[mstack-review-diff]]", "[[Dropped]]"]
tags: [skill, agent, pack/osmani, phase/review, tier/drop]
updated: 26/11/2026
---

# code-reviewer

> Staff Engineer persona that reviews a change across the same five axes as the skill and returns APPROVE or REQUEST CHANGES.

## What it does

A subagent persona: role sentence, five-axis review framework, severity table, fixed output template, numbered rules and a Composition block. It is a thinner copy of [[ao-code-review-and-quality]].

## When it fires

User-driven. Spawned in parallel by `/ship` ([[ao-command-ship]]) alongside [[ao-agent-security-auditor]] and [[ao-agent-test-engineer]], or invoked directly when the user asks for a review. `/review` deliberately does **not** spawn it; it runs the skill in the main session.

## How it works

1. Read the spec or task description, then review the tests first (Rules 1-2).
2. Walk correctness, readability, architecture, security and performance.
3. Sort findings into Critical / Required / Optional / Nits.
4. Fill the template: **Verdict: APPROVE | REQUEST CHANGES**, findings by severity, "What's Done Well", and a **Verification Story** (tests reviewed, build verified, security checked).

## Notable ideas

- "If you're uncertain about something, say so and suggest investigation rather than guessing" (`agents/code-reviewer.md:96`)
- Leaf-node rule: "**Do not invoke from another persona.**" (`agents/code-reviewer.md:102`)
- Verification Story block makes the reviewer state what it actually checked (`agents/code-reviewer.md:83`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Fixed verdict format merges cleanly in a fan-out | Weaker than its own skill: no mutation probe, no false-positive filter, no structural remedies |
| Verification Story separates "checked" from "assumed" | Severity vocabulary drifts from the skill (drops FYI) |
| Clean leaf-node composition rule | No `tools` / `model` frontmatter despite the orchestration reference recommending per-persona models |

## Convergence

**Decision: DROP the persona text; keep the role.** In mstack the reviewer sub-agents are the Standards, Spec and Correctness axes of [[mstack-review-diff]], each briefed with the [[mstack-ref-worker]] contract. A separate generic reviewer persona would duplicate them.

| Part | Goes into |
|---|---|
| Verdict line + Verification Story | [[mstack-review-diff]] merged report format |
| "Say so when uncertain" | [[mstack-review-diff]] reporting rules (pairs with measured / inferred / guess labels) |
| Leaf-node rule | [[mstack-ref-orchestration]] |
| Persona body, praise section | [[Dropped]] (duplicate of the skill) |

**Initiator step:** none directly; [[mstack-start]] schedules [[mstack-review-diff]], which spawns its own axis sub-agents.

## Related

- Same pack: [[ao-code-review-and-quality]] · [[ao-command-ship]] · [[ao-command-review]] · [[ao-agent-security-auditor]] · [[ao-agent-test-engineer]] · [[ao-ref-orchestration-patterns]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Code Review]]
- Other packs, same job: [[mp-code-review]] · [[ps-interrogate]] · [[ps-agent-comment-sicko]]
