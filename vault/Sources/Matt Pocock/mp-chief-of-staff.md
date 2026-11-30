---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: chief-of-staff
source_path: skills/in-progress/chief-of-staff/SKILL.md
upstream_commit: 6f7f783
lines: 55
phase: meta-routing
invocation: user-only
tier: drop
cluster: "[[Cluster - Routing]]"
converges_into: ["[[Dropped]]", "[[mstack-start]]", "[[mstack-ref-orchestration]]", "[[mstack-lessons]]"]
tags: [skill, pack/mattpocock, phase/meta-routing, tier/drop]
updated: 26/11/2026
---

# chief-of-staff

> Run the session as an orchestrator: delegate work to fresh subagents, keep the conversation with the user, and remember lessons in a dated wiki.

## What it does

Turns the main session into a coordinator. Subagents do the work; the main context stays free for the user and for a wiki that outlives the session. Beta (`in-progress/`).

## When it fires

- User only (`disable-model-invocation: true`).

## How it works

1. **Delegate**: each task to a background subagent with a fresh context. Brief with context pointers plus goal, what is ruled out, and scope.
2. **Relay**: lead with the outcome and the decisions the user must make.
3. **Procedures**: read sibling skills by relative path and follow them (`../retro/SKILL.md` on about 1 in 5 sessions, failures first; `../to-spec`, `../to-tickets`, `../implement-spec` for large work).
4. **Remember**: a wiki (`index.md`, one topic per page, sources cited not copied) kept alive by Ingest, Query, Lint.
5. **Write history, not the present**: date every claim; pin code claims to a commit; supersede, never edit.
6. **After friction**: ask "what would have made that easier?" and offer environment changes.

## Notable ideas

- "Knowledge that lives only in your context is lost at compaction; the wiki is how it reaches the next session." (`skills/in-progress/chief-of-staff/SKILL.md:28`)
- "Write every claim about code with a date or commit beside it, never a bare "currently", "now" or "is"." (`:46`)
- "Every change to your own setup and tools starts as an offer." (`:51`)
- Reading a sibling `SKILL.md` by path is how a user-only skill runs another user-only skill's procedure.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Orchestrator-only context hygiene | Relative-path dependency on sibling skills breaks if installed alone |
| Self-improving loop: sampled retros + friction fixes | "About one in five" has no mechanism |
| Append-only dated knowledge cannot silently go stale | No wiki template or default location; sub-agent cost not discussed |

## Convergence

**Decision: DROP the skill, keep its ideas** (synthesis §4.1: "keep 'dated, commit-pinned claims' idea"). Listed in [[Dropped]].

| Part | Goes into |
|---|---|
| Orchestrator posture: main session plans and talks to the user, subagents execute; relay "outcome first, decisions you must make" | [[mstack-start]] (how a confirmed pipeline runs), [[mstack-ref-orchestration]] |
| Brief = context pointers + goal + ruled out + scope | [[mstack-ref-worker]] kickoff format, [[mstack-ref-orchestration]] |
| "Read the procedure's `SKILL.md` by path" | [[mstack-start]]: how a pipeline step backed by an L2 user-only skill is run without the user typing it; use absolute plugin paths, not `../` |
| Sampled retros, failures first; "every change to your setup starts as an offer" | [[mstack-lessons]] |
| Dated, commit-pinned, superseding claims | [[Gaps]] (G3 durable cross-session memory); candidate rule for [[mstack-catch-up]] notes |

Org policy: a wiki that stores transcripts or customer data is personal-data retention. Flag for PDPA review; use placeholders for customer PII.

## Related

- Same pack: [[mp-retro]], [[mp-to-spec]], [[mp-to-tickets]], [[mp-implement-spec]], [[mp-ask-matt]], [[mp-handoff]]
- Cluster: [[Cluster - Routing]]
- Other packs: [[ps-poteto-mode]], [[ps-swarm]], [[ps-recall]], [[ps-reflect]], [[ao-ref-orchestration-patterns]], [[ao-context-engineering]]
- Pack overview: [[_Matt Pocock]]
