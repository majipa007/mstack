---
type: mstack-target
name: mstack-improve-prompt
aliases: [improve-prompt, sharpen, mstack-sharpen]
formerly: mstack-sharpen
layer: L2
status: built
invocation: user-only
sources: ["[[ps-sharpen]]", "[[ps-reframe]]"]
cluster: "[[Cluster - Grilling and Intent]]"
tags: [mstack, layer/L2, status/built, phase/spec-planning]
updated: 27/11/2026
---

# mstack-improve-prompt

> Rewrite a prompt "deeper, not bigger" before sending it, and return only the prompt. Optional vocabulary mode teaches the expert terms for what you are building.

*Formerly `sharpen`. Origin: pstack's sharpen, pstack's reframe.*

> [!success] Built 27/11/2026
> A close port of `cursor_plugins/pstack/skills/sharpen/SKILL.md`, in `skills/improve-prompt/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

A pre-flight for your own prompts, especially before an autonomous run or a costly fan-out. Its four questions also seed the optional "deepen" round in [[mstack-deep-dive]].

## Typed as / offered when

- Typed: `/mstack:improve-prompt <draft prompt>` or `/mstack:improve-prompt vocab <description>`.
- Offered by [[mstack-start]] before [[mstack-flow-autonomous-run]], [[mstack-herd]] or [[mstack-compare-options]].

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[ps-sharpen]] | Four questions: what a top professional would add, "the rawest material they would start from", their methods and tools, "what, other than you or me, would show the result is right"; prototype any settleable choice, leave preference calls to the human |
| Graft | [[ps-reframe]] | Vocabulary mode: 8-12 terms ranked by how much each changes what gets built; neighbouring fields with where the analogy breaks; "Cut any citation you can't confirm" (closest target) |
| Graft | pstack `poteto-help/references/prompting.md` | A done check that "can pass or fail" |

## Steps sketch

1. Read the draft prompt; do not start the work.
2. Answer the four questions in the user's first person.
3. Rewrite: add a done check that can pass or fail, the proof to show, known facts, real constraints. Leave out the how and the user's theory of the cause.
4. Vocab mode: list terms, cite only confirmed sources, then rewrite.
5. Return the prompt only.

## Open questions

1. Guard against the rewrite ballooning (pstack has none): a length cap?
2. Vocab mode needs web access; any query must carry no customer data (PDPA).
3. Merge into [[mstack-deep-dive]] entirely?

## Related

[[Cluster - Grilling and Intent]] · [[mstack-deep-dive]] · [[mstack-start]] · [[ps-poteto-help]] · [[ao-idea-refine]]
