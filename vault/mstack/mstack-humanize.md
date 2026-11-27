---
type: mstack-target
name: mstack-humanize
aliases: [humanize, unslop, mstack-unslop]
formerly: mstack-unslop
layer: L2
status: built
invocation: user-only
sources: ["[[ps-unslop]]", "[[ps-technical-writing]]", "[[mp-wait-what]]"]
cluster: "[[Cluster - Writing]]"
tags: [mstack, layer/L2, status/built, phase/writing]
updated: 27/11/2026
---

# mstack-humanize

> Human-facing prose pass: scan for AI writing tells by stable rule id and rewrite, keep one documentation mode per page, keep sentences short. Plain re-pitch mode for anything that reads as jargon.

*Formerly `unslop`. Origin: pstack's unslop, pstack's technical-writing, Matt Pocock's wait-what.*

> [!success] Built 27/11/2026
> A close port of `cursor_plugins/pstack/skills/unslop/SKILL.md`, in `skills/humanize/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

The human-facing half of writing (the agent-facing half is [[mstack-write-for-ai]]). Used on docs, PR bodies, READMEs and replies when you ask.

## Typed as / offered when

- Typed: `/mstack:humanize <file or text>`, `/mstack:humanize plain <text>`.
- Offered by [[mstack-start]] as an optional step for docs tasks and before [[mstack-commit]].

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[ps-unslop]] | Numbered rules with stable ids ("A removed rule leaves a gap."); e.g. rule 13 no em dashes, rule 27 "Cut a sentence that could appear unchanged in another project's docs." |
| Merge | [[ps-technical-writing]] | Diátaxis one-mode rule; sentence limits (about 20 words, 25 max) |
| Graft | [[mp-wait-what]] | Plain re-pitch using glossary terms (closest target) |

## Steps sketch

1. Identify the doc's mode (tutorial, how-to, reference, explanation); split if mixed.
2. Scan by rule id; rewrite preserving meaning and tone.
3. Check sentence length; cut generic sentences (rule 27).
4. Plain mode: re-pitch in short sentences using glossary terms.
5. Return the edit with the rule ids that fired.

## Open questions

1. Q11: adopt the rules as house style for all replies (an L0 line) or keep user-only?
2. Some rules are taste (no em dashes) and may clash with client style guides.
3. Add a checker script so compliance is mechanical?

## Related

[[Cluster - Writing]] · [[mstack-write-for-ai]] · [[mstack-commit]] · [[ps-bro]] · [[ao-documentation-and-adrs]]
