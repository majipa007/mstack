---
type: cluster
name: Writing
cluster_no: 11
members: ["[[mp-writing-for-agents]]", "[[ps-technical-writing]]", "[[ps-unslop]]", "[[ao-documentation-and-adrs]]", "[[mp-domain-modeling]]", "[[ps-playbook-authoring-a-skill]]", "[[mp-wait-what]]", "[[ps-bro]]", "[[mp-writing-fragments]]", "[[mp-writing-shape]]", "[[mp-writing-beats]]"]
base: "[[mp-writing-for-agents]]"
target: ["[[mstack-writing-for-agents]]", "[[mstack-unslop]]", "[[mstack-domain-model]]"]
tags: [cluster, cluster/writing, phase/writing]
updated: 26/11/2026
---

# Cluster - Writing

> Two jobs, not one. Agent-facing writing (skills, CLAUDE.md, briefs) gets Matt's `writing-for-agents`. Human-facing writing (docs, PRs, replies) gets pstack's `technical-writing` + `unslop`. ADRs get one rule: Matt's 3-part gate plus Osmani's lifecycle.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-writing-for-agents]] | 81 lines. Load model (context vs cognitive), leading words, "Prompt the positive", prune no-ops. Model-invoked |
| pstack | [[ps-technical-writing]] | 70 lines. Layered standard: Diátaxis one-mode rule, Google style, STE sentence limits, Global English |
| pstack | [[ps-unslop]] | 40 lines. Numbered rules with stable ids (e.g. rule 13 no dashes) for prose of any kind, replies included |
| Addy Osmani | [[ao-documentation-and-adrs]] | 320 lines. ADR template and lifecycle, README/API docs, "match the existing convention first" |
| Matt Pocock | [[mp-domain-modeling]] | ADR half only: write one only when all three gate conditions hold (full note in [[Cluster - Architecture]]) |
| pstack | [[ps-playbook-authoring-a-skill]] | 12 lines. Agent-facing rule set: delete prose that does not change a decision |
| Matt Pocock | [[mp-wait-what]] | 7 lines. "That did not land: re-pitch it" in STE using `GLOSSARY.md` terms |
| pstack | [[ps-bro]] | 7 lines. Same job as wait-what, no glossary tie |
| Matt Pocock | [[mp-writing-fragments]] · [[mp-writing-shape]] · [[mp-writing-beats]] | In-progress, author-specific long-form writing aids |

Osmani has no sentence-level prose standard. His agent-facing rules live in `docs/skill-anatomy.md` (not a skill).

## Side by side

| Element | [[mp-writing-for-agents]] | [[ps-technical-writing]] + [[ps-unslop]] | [[ao-documentation-and-adrs]] |
|---|---|---|---|
| Reader | An agent loading the file | A human reviewer or user | Future maintainers |
| Core rule | Positive targets; cut what the environment already says | One document, one mode; short sentences; stable banned-pattern ids | Document the why; match local convention |
| Length rule | Prune "cache" content unless lookup is expensive | Instructions ≤ ~20 words, sentences ≤ ~25 | None specific |
| Prohibitions | Discouraged: negation primes the banned behaviour | Rule list of banned patterns (checkable) | Rationalization + Red Flag tables (linted) |
| ADRs | Via [[mp-domain-modeling]]: hard to reverse + surprising + real trade-off | n/a | Any expensive-to-reverse decision; Proposed → Accepted → Superseded |
| Invocation | Model-invoked | User-only (`/technical-writing`, `/unslop`); poteto-mode routes all prose to unslop | Model-invoked |

Quotes:

- "Prompt the **positive**: state the target behaviour ... so the banned one is never spoken." (`skills/productivity/writing-for-agents/SKILL.md:74`, Matt)
- "One document, one mode. Don't mix modes. Split and link instead." (`skills/technical-writing/SKILL.md:25`, pstack)
- "No em dashes, en dashes, or hyphens used as dashes ..." (`skills/unslop/SKILL.md:21`, pstack)
- "When a decision changes, write a new ADR that references and supersedes the old one." (`skills/documentation-and-adrs/SKILL.md:100`, Osmani)
- "When in doubt, delete. Keep only prose that changes a decision." (`skills/poteto-mode/playbooks/authoring-a-skill.md:10`, pstack)

## Best base

- Agent-facing: [[mp-writing-for-agents]]. The only full skill with a load model and leading words. It is in daily use while building mstack itself, which is why it stays L1.
- Human-facing: [[ps-technical-writing]] + [[ps-unslop]], merged into one user-only command. Osmani has no equivalent.

## Grafts

| Element | Source | Lands in |
|---|---|---|
| "When in doubt, delete. Keep only prose that changes a decision" as the pruning tie-breaker | [[ps-playbook-authoring-a-skill]] | [[mstack-writing-for-agents]] |
| Token-conscious test ("if removing it wouldn't change agent behaviour, remove it") and progressive disclosure | Osmani `docs/skill-anatomy.md` | [[mstack-writing-for-agents]] |
| Diátaxis one-mode rule + STE sentence limits as the structure layer | [[ps-technical-writing]] | [[mstack-unslop]] |
| Stable rule ids so reviewers can cite "unslop 13" | [[ps-unslop]] | [[mstack-unslop]] |
| ADR 3-part gate (hard to reverse, surprising without context, real trade-off) | [[mp-domain-modeling]] | [[mstack-domain-model]] |
| "Match the existing convention first", default `docs/adr/`, supersede-don't-delete lifecycle | [[ao-documentation-and-adrs]] | [[mstack-domain-model]] |
| Osmani Verification checklists (positive, checkable) kept; Rationalization tables rewritten as positive targets, keeping only checkable red flags | [[ao-documentation-and-adrs]] style | mstack authoring lint (see [[mstack-writing-for-agents]]) |
| "wait what" re-pitch as a typed steering handle | [[mp-wait-what]] | [[mstack-always-on]] (handle list) |

## Rejected

- Osmani's mandatory Common Rationalizations / Red Flags sections as a house style. They conflict with Matt's positive-prompting rule. Only checkable red flags survive.
- [[ps-bro]]: duplicate of [[mp-wait-what]] without the glossary tie. [[Dropped]].
- [[mp-writing-fragments]], [[mp-writing-shape]], [[mp-writing-beats]]: in-progress, author-specific long-form aids. [[Dropped]].
- Osmani's ADR trigger ("any decision that would be expensive to reverse") as the only test: it produces ADR spam. Matt's 3-part gate is stricter.

## Converges into

- [[mstack-writing-for-agents]] (L1, model-invoked): fires when editing skills, CLAUDE.md, AGENTS.md. Stays quiet on ordinary docs.
- [[mstack-unslop]] (L2, user-only): human-facing prose standard, technical-writing folded in.
- [[mstack-domain-model]]: owns the ADR rule.
- [[mstack-principle-minimize-reader-load]]: the reader-load test applies to docs as well as code.
- [[mstack-commit-and-pr]] reuses the human-facing standard for PR bodies (see [[Cluster - PR and Commit]]).

Initiator role ([[mstack-start]]): proposes `- [ ] Run /unslop on docs and PR body` as an optional final step in [[mstack-flow-feature]], and `- [ ] Update ADR` only when the plan records a decision that passes the 3-part gate.

## Open questions

1. Q11 in the synthesis: should unslop rules apply to Claude's replies by default (L0 line) or stay user-only? pstack applies them to every reply under poteto-mode.
2. Does "wait what" belong in L0 as a handle, or as a tiny user-only command like Matt's?
3. ADR location when a repo already uses `docs/decisions/`: Osmani's "match existing" wins; confirm.

## Related

[[Cluster - Architecture]] · [[Cluster - PR and Commit]] · [[Cluster - Simplification]] · [[Cluster - Routing]] · [[_Matt Pocock]] · [[_pstack]] · [[_Addy Osmani]]
