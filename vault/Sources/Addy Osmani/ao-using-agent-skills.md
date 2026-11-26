---
type: source-skill
author: Addy Osmani
pack: osmani
name: using-agent-skills
source_path: skills/using-agent-skills/SKILL.md
upstream_commit: e997ac5
lines: 194
phase: meta-routing
invocation: router
tier: nice
cluster: "[[Cluster - Routing]]"
converges_into: ["[[mstack-always-on]]", "[[mstack-start]]", "[[mstack-ref-definition-of-done]]"]
tags: [skill, pack/osmani, phase/meta-routing, tier/nice]
updated: 26/11/2026
---

# using-agent-skills

> Osmani's meta-router: a task-type decision tree to the other 25 skills, plus six always-on "Core Operating Behaviors" that are worth more than the router.

## What it does

Maps an incoming task to a skill by phase, and holds the non-negotiable behaviours that apply in every session. Ships a copy of the shared Definition of Done (`references/shared/definition-of-done.md`, identical to [[ao-ref-definition-of-done]]). The only Osmani skill without a Rationalizations table.

## When it fires

Model-invoked at session start or when choosing a skill. `hooks/session-start.sh` can inject the whole file as context but is **deliberately not wired** on hosts that route natively: "That creates two routers for the same task." (`docs/getting-started.md:47`).

## How it works

1. **Decision tree.** "Don't know what you want yet? → interview-me", "Have a spec, need tasks? → planning", "Something broke? → debugging", and so on to shipping.
2. **Six core behaviours.** Surface assumptions (`ASSUMPTIONS I'M MAKING:`); manage confusion (stop, name it, trade-off, wait); push back with numbers; enforce simplicity; scope discipline; verify, don't assume, against the DoD.
3. **Ten failure modes** to avoid.
4. **Skill rules.** Check for a skill first; skills are workflows; several can apply; "when in doubt, start with a spec".
5. **16-step lifecycle** plus a quick-reference table by phase.

## Notable ideas

- Push back with numbers: "quantify when possible — "this adds ~200ms latency" not "this might be slower"" (`skills/using-agent-skills/SKILL.md:81`)
- "If you build 1000 lines and 100 would suffice, you have failed." (`skills/using-agent-skills/SKILL.md:96`)
- "Your job is surgical precision, not unsolicited renovation." (`skills/using-agent-skills/SKILL.md:109`)
- The DoD bar: "behavior verified at runtime" (`skills/using-agent-skills/SKILL.md:115`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Refuses to double-route on hosts with native routing: a mature packaging insight | Flowchart duplicates what descriptions already do |
| Six behaviours are a compact always-on constitution | 16-step lifecycle invites over-process |
| Phase-ordered map is a usable seed for task classification | "Skills are workflows, not suggestions ... Follow the steps in order" (`:136`) conflicts with the user's on-demand habit |
| | The valuable behaviours are buried inside a router |

## Convergence

**Decision:** split. Behaviours go always-on; the routing idea becomes the user-confirmed initiator; the fixed tree and lifecycle are dropped (`00-SYNTHESIS.md` §5 row 19: "AO core behaviours → L0", "Never two routers"; §7.2 point 5: one user-only router, no SessionStart router hook).

What goes where:
- **Six core behaviours** (assumptions, confusion stop, push back with numbers, simplicity, scope discipline, verify) → [[mstack-always-on]] one-liners.
- **Decision tree (task type → skill)** → [[mstack-start]] classifier seed, changed in two ways: it outputs an **editable step pipeline** (a flow such as [[mstack-flow-bug-fix]] or [[mstack-flow-feature]]) that the user confirms by checkbox, not a single skill; and it never re-routes L1 disciplines that already fire from their own descriptions.
- **Packaging rule "no second router"** → design constraint on [[mstack-start]]: user-invoked or confirmed-once, no SessionStart injection, one router only. Whether the initiator fires on every task (the user's goal) without becoming a second router is an open question; logged in [[Gaps]].
- **DoD copy** → [[mstack-ref-definition-of-done]] (single copy).
- **Dropped** ([[Dropped]]): the 16-step lifecycle, "skills are workflows, not suggestions / follow in order", "when in doubt, start with a spec" as a blanket rule, the session-start hook.

Pipeline role ([[mstack-start]]): this is the closest source ancestor of the initiator itself.

## Related

- Same pack: [[ao-interview-me]] · [[ao-spec-driven-development]] · [[ao-context-engineering]] · [[ao-ref-definition-of-done]] · [[ao-ref-orchestration-patterns]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Routing]]
- Same job elsewhere: [[mp-ask-matt]] · [[ps-poteto-mode]] · [[ps-poteto-help]] · [[ps-in-your-own-words]] · [[ps-principle-laziness-protocol]]
- mstack: [[mstack-start]] · [[mstack-always-on]] · [[mstack-ref-definition-of-done]] · [[mstack-flow-feature]] · [[mstack-flow-bug-fix]]
