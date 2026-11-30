---
type: mstack-target
name: mstack-write-for-ai
aliases: [write-for-ai, writing-for-agents, mstack-writing-for-agents]
formerly: mstack-writing-for-agents
layer: L1
status: built
invocation: user-only
sources: ["[[mp-writing-for-agents]]", "[[ps-playbook-authoring-a-skill]]"]
cluster: "[[Cluster - Writing]]"
tags: [mstack, layer/L1, status/built, phase/writing]
updated: 27/11/2026
---

> [!note] User-only since 30/11/2026
> Only `start` and `help` are model-invoked, so mstack never takes a request from another skill pack. Run it as `/mstack:write-for-ai` or as a `start` step.

# mstack-write-for-ai

> How to write anything an agent reads: skills, CLAUDE.md, AGENTS.md, subagent briefs, and mstack's own files. Prompt the positive, point to context instead of copying it, delete what does not change a decision, and test that descriptions fire.

*Formerly `writing-for-agents`. Origin: Matt Pocock's writing-for-agents, pstack's playbook authoring-a-skill.*

> [!success] Built 27/11/2026
> A close port of `skills/productivity/writing-for-agents/SKILL.md`, `skills/productivity/writing-for-agents/SKILL-MECHANICS.md`, in `skills/write-for-ai/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

In daily use while mstack itself is built. Also holds the authoring rules for every mstack skill: Matt's invocation test, the description template, and the fires / stays-quiet eval pair.

## Fires on / stays quiet on

| Fires on | Stays quiet on |
|---|---|
| Creating or editing a SKILL.md | Ordinary human docs ([[mstack-humanize]]) |
| Editing CLAUDE.md, AGENTS.md, `.claude/rules/*` | PR bodies ([[mstack-commit]]) |
| Writing a subagent brief or flow file | Code comments |

**Draft description:** "Write and edit text that agents read: skills, CLAUDE.md, AGENTS.md, subagent briefs. Use when creating or changing any of these, even for a one-line edit that looks obvious. The skill checks invocation, description wording and pruning, never adds prose that does not change a decision."

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-writing-for-agents]] | Context pointers; context vs cognitive load; leading words; "Prompt the **positive**"; no-op pruning |
| Merge | [[ps-playbook-authoring-a-skill]] | "When in doubt, delete. Keep only prose that changes a decision." Validate frontmatter and links |
| Authoring rule | `MP/.agents/invocation.md` | "_could the model usefully reach for this autonomously?_" (`:6`); a user-only skill never calls another (`:8`) |
| Graft | Osmani `evals/` | Fires / stays-quiet pairs only |
| Graft | Osmani `.claude/rules/skills-contributing.md` | Path-scoped anti-duplication guard |

## Steps sketch

1. Decide invocation with Matt's test. Model-invoked only where the model's default shortcut is the problem.
2. Description: "<what it does>. Use when <the moment>, even when <the thing> is pasted inline and <the answer> looks obvious. The skill <does X first>, never <the shortcut> alone." (synthesis §7.2)
3. Body: state the core rule in the body (pstack's description-only principle leaves lose it when ported); positive targets; pointers to L3 files instead of copies.
4. Prune any line whose removal would not change behaviour. Target ≤150 lines, warn at 300.
5. Lint: allowed frontmatter keys, kebab-case `name`, positive "Use when" on L1.
6. Write one fires and one stays-quiet prompt; run on the current CLI with built-ins present; record the version.
7. Add a `Sources:` footer (upstream file + commit) for MIT attribution.

## Open questions

1. L1 or user-only once mstack is built (Q3)?
2. Eval harness: hand-run pairs or a script in `evals/plugin/` (Q12)?
3. Keep any of Osmani's Rationalizations tables, or only checkable red flags?

## Related

[[Cluster - Writing]] · [[mstack-humanize]] · [[mstack-setup]] · [[mstack-ref-worker]] · [[ps-technical-writing]] · [[ao-documentation-and-adrs]]
