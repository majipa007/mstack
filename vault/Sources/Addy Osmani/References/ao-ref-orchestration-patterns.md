---
type: source-reference
author: Addy Osmani
pack: osmani
name: orchestration-patterns
source_path: references/orchestration-patterns.md
upstream_commit: e997ac5
lines: 370
phase: meta-routing
invocation: by-reference
tier: must
cluster: "[[Cluster - Routing]]"
converges_into: ["[[mstack-ref-orchestration]]", "[[mstack-start]]"]
tags: [skill, reference, pack/osmani, phase/meta-routing, tier/must]
updated: 26/11/2026
---

# orchestration-patterns

> Catalogue of endorsed multi-agent patterns and their anti-patterns. Governing rule: the user (or a slash command) is the orchestrator; personas never call personas.

## What it does

The most important file in this pack for mstack's architecture. It defines how slash commands, personas and skills may compose, what Claude Code enforces, and a decision flow for choosing a pattern.

## When it fires

By reference: read before adding a slash command that coordinates personas or a persona that wraps others (`references/orchestration-patterns.md:3`).

## How it works

1. **Endorsed patterns**: (1) direct invocation; (2) single-persona slash command; (3) parallel fan-out with merge (`/ship`), gated by a 4-question checklist; (4) sequential pipeline of user-run slash commands; (5) research isolation via the built-in `Explore`.
2. **Claude Code specifics**: subagents cannot spawn subagents; no nested teams; plugin agents ignore `hooks`, `mcpServers`, `permissionMode`; parallel fan-out needs multiple Agent calls in one turn; reuse built-ins (`Explore`, `Plan`, `general-purpose`).
3. **Worked example**: Agent Teams for competing-hypothesis debugging.
4. **Anti-patterns**: A router persona, B persona calling persona, C paraphrasing sequential orchestrator, D deep persona trees (keep depth ≤ 1).
5. **Decision flow**: one perspective → direct; repeated + dependent → user-run sequence; repeated + independent → fan-out (fall back if the checklist fails).
6. **Catalogue rule**: add a pattern only after real use, a concrete artefact and a named anti-pattern shadow.

## Notable ideas

- "**the user (or a slash command) is the orchestrator. Personas do not invoke other personas.**" (`references/orchestration-patterns.md:5`)
- Pattern 4: "There is no orchestrator agent — the user IS the orchestrator." (`:80`)
- Router persona cost: "Adds two paraphrasing hops → information loss + roughly 2× token cost" (`:294`)
- "parallel fan-out (Pattern 3) requires issuing **multiple Agent tool calls in a single assistant turn**." (`:170`)
- "`/ship` is a verdict; Agent Teams is an investigation." (`:201`)
- Add a pattern only after "You've used the pattern at least twice in real work" (`:365`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Grounded in what Claude Code actually enforces | Persona-centric; says little about skill-to-skill calls (MP's invocation rule covers that) |
| Explicit cost reasoning for each pattern | Recommends per-persona `model`, but no persona in the pack sets it |
| Anti-patterns each name what to do instead | Agent Teams example depends on a feature flag and higher token cost |

## Convergence

**Decision: MUST.** Becomes [[mstack-ref-orchestration]] almost intact (trimmed), and directly constrains the design of [[mstack-start]].

| Part | Goes into |
|---|---|
| Leaf-node rule, depth ≤ 1, no router persona | [[mstack-ref-orchestration]] |
| Fan-out 4-question checklist; multiple Agent calls in one turn | [[mstack-ref-orchestration]], used by [[mstack-release-check]], [[mstack-review]], [[mstack-herd]] |
| Research isolation via `Explore` | [[mstack-ref-orchestration]], used by [[mstack-check-docs]] |
| Competing-hypothesis Agent Teams | Optional section in [[mstack-flow-bug-fix]] / [[mstack-root-cause-analysis]] for hard bugs |
| Catalogue admission rule | mstack governance (pairs with MP's scope bar) |
| Pattern 4 "user is the orchestrator" | Design input for [[mstack-start]] (below) |

**Initiator tension, and how mstack resolves it.** Osmani argues against an automated "lifecycle orchestrator" because it loses nuance in hand-offs, skips human checkpoints and doubles tokens. The user's initiator is compatible if it keeps three properties:

1. It **proposes** a pipeline (from [[mstack-flow-feature]], [[mstack-flow-bug-fix]], etc.) and the user confirms it with checkboxes. The user stays the orchestrator.
2. It does **not** paraphrase between steps. Each step reads the shared artefact (spec, ticket, plan file) directly, not a summary written by the initiator.
3. It is **not** a persona. It runs in the main session; any fan-out stays depth 1.

These three rules belong in [[mstack-start]] and [[mstack-ref-orchestration]].

## Related

- Same pack: [[ao-command-ship]] · [[ao-agent-code-reviewer]] · [[ao-agent-security-auditor]] · [[ao-agent-test-engineer]] · [[ao-using-agent-skills]] · [[ao-context-engineering]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Routing]]
- Other packs, same job: [[mp-ask-matt]] · [[mp-implement-spec]] · [[ps-poteto-mode]] · [[ps-poteto-help]] · [[ps-swarm]] · [[ps-agent-poteto-agent]]
