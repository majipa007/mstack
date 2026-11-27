---
type: cluster
name: Grilling and Intent
cluster_no: 1
members: ["[[mp-grilling]]", "[[mp-grill-me]]", "[[mp-grill-with-docs]]", "[[mp-to-questionnaire]]", "[[ao-interview-me]]", "[[ao-idea-refine]]", "[[ps-sharpen]]", "[[ps-in-your-own-words]]", "[[ps-reframe]]"]
base: "[[mp-grilling]]"
target: ["[[mstack-deep-dive]]", "[[mstack-grill-docs]]", "[[mstack-improve-prompt]]"]
tags: [cluster, cluster/grilling-and-intent, phase/ideation]
updated: 26/11/2026
---

# Cluster - Grilling and Intent

> Pull the real intent out of the user before any work starts. Matt's frontier-batched grilling is the base; Osmani supplies the exit artefact and the definition of "confirmed"; pstack supplies an optional "deepen" round.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-grilling]] | Map a design tree, ask the whole frontier per round with a recommended answer each, stop when the frontier is empty |
| Matt Pocock | [[mp-grill-me]] | 7-line user alias: "Call the Skill tool with grilling" |
| Matt Pocock | [[mp-grill-with-docs]] | User alias: grilling + domain-modeling, so glossary and ADRs grow as you talk |
| Matt Pocock | [[mp-to-questionnaire]] | Adjacent: turn a question the user cannot answer into an async questionnaire for someone else |
| Addy Osmani | [[ao-interview-me]] | One question per turn with a GUESS, HYPOTHESIS + CONFIDENCE opener, restate block, explicit yes |
| Addy Osmani | [[ao-idea-refine]] | Divergent then convergent idea shaping, "Not Doing" list, lens-labelled variations |
| pstack | [[ps-sharpen]] | Four questions that make the task deeper, then rewrite the prompt; prototype what an experiment can settle |
| pstack | [[ps-in-your-own-words]] | One line: restate the user's goal and problem |
| pstack | [[ps-reframe]] | Adjacent: teach the expert vocabulary for what is being built |

## Side-by-side procedure

| Step | [[mp-grilling]] | [[ao-interview-me]] | [[ps-sharpen]] / [[ps-in-your-own-words]] |
|---|---|---|---|
| Opening | Map the design tree | `HYPOTHESIS: ... CONFIDENCE: ~30%` line | Restate the goal in one line |
| Cadence | Whole frontier per round, numbered, recommended answer each | One question per turn; 3+ in one message is a red flag | n/a |
| Defaults | "yes" accepts the recommended answer | `GUESS:` attached to each question | n/a |
| Facts vs decisions | Facts are the agent's job (dispatch a subagent) | Not covered | "prototype any choice an experiment can settle" |
| Stop rule | Frontier is empty | "Can I predict the user's reaction to the next three questions?" | n/a |
| Close | Do not act until the user confirms | Restate block (Outcome / User / Why now / Success / Constraint / Out of scope), explicit yes, stop the turn | Rewritten prompt |

Quotes:

- "Finding _facts_ is your job, never the user's." (`skills/productivity/grilling/SKILL.md:28`, Matt)
- "Half of misalignment is silent disagreement about what is *not* being built." (`skills/interview-me/SKILL.md:111`, Osmani)
- "Leave product or preference choices that no experiment can settle for me to make." (`skills/sharpen/SKILL.md`, pstack)

## Best base

[[mp-grilling]]. About 25 body lines, the most mechanical stop rule (empty frontier), and the cleanest facts-vs-decisions split. Batching independent questions with a default each costs the user less than one question per turn.

Direct contradiction: Osmani calls three or more questions per message "batching, not interviewing". Matt's dependency rule ("a question whose answer depends on another question still open ... belongs to a later round") answers one of Osmani's four reasons. Skim-reading and buried hypotheses remain real risks, so keep rounds short and keep the recommended answer visible per question.

## Grafts

| Element | Source | Lands in |
|---|---|---|
| Restate block with a mandatory "Out of scope" line, used as grilling's exit artefact | [[ao-interview-me]] | [[mstack-deep-dive]] close step |
| Fake-yes list ("Whatever you think is best", "Sounds good", silence) as the definition of "confirmed" | [[ao-interview-me]] | [[mstack-deep-dive]] close step |
| Probe "If you didn't have to justify this to anyone, what would you actually want?" for buzzword answers | [[ao-interview-me]] | [[mstack-deep-dive]] |
| First-turn HYPOTHESIS + CONFIDENCE line | [[ao-interview-me]] | [[mstack-deep-dive]] opening |
| Second checkable stop test ("predict the next three reactions") | [[ao-interview-me]] | [[mstack-deep-dive]] stop rule, beside empty-frontier |
| Four "deepen" questions and "prototype what an experiment can settle" | [[ps-sharpen]] | optional deepen round; standalone [[mstack-improve-prompt]] |
| Alias shape (thin user wrapper calling two model skills) | [[mp-grill-with-docs]] | [[mstack-grill-docs]] = grilling + [[mstack-glossary]] |
| One-line restate | [[ps-in-your-own-words]] | L0 line in [[mstack-always-on]] |

## Rejected elements and why

- One-question-per-turn cadence ([[ao-interview-me]]): more turns for the same information; Matt's dependency rule handles the dependent-question case.
- [[ps-in-your-own-words]] as a skill: one line, fully covered by the L0 restate rule and the restate block. Goes to [[mstack-always-on]], not a command.
- [[ao-idea-refine]] as a separate skill: its unique keepers are the "Not Doing" list (already the Out-of-scope line) and lens-labelled variations. Optional; see [[Dropped]] for the decision record.
- [[ps-reframe]]: a different job (teaching vocabulary). Not merged here; see [[Cluster - Teach]].
- [[mp-to-questionnaire]]: a different job (async questions for a third party). NICE, not in the core; see [[Dropped]] unless the user wants it.

## Converges into

- [[mstack-deep-dive]] (L1, model-invoked): base + Osmani grafts.
- [[mstack-grill-docs]] (L2 alias): grilling + [[mstack-glossary]].
- [[mstack-improve-prompt]] (L2, optional).
- [[mstack-always-on]]: "Restate the goal and the smallest change" rule.

Initiator role ([[mstack-start]]): this cluster supplies the `- [ ] Grill the intent` step. Draft default: on for [[mstack-flow-feature]] and [[mstack-flow-multi-phase-plan]]; off for [[mstack-flow-bug-fix]] unless the report is ambiguous. The initiator itself should use the restate block as its first output, before proposing the checklist.

## Open questions

1. Should [[mstack-start]] run a mini-grill (one round, frontier only) before proposing the pipeline, or only after the user ticks the grill step?
2. Keep both stop tests or only empty-frontier?
3. Is [[mstack-improve-prompt]] worth a command, or is it a deepen option inside [[mstack-deep-dive]]?
4. Keep [[mp-to-questionnaire]] as a NICE extra?

## Related

[[Cluster - Spec]] · [[Cluster - Prototype]] · [[Cluster - Routing]] · [[Cluster - Teach]] · [[_Matt Pocock]] · [[_pstack]] · [[_Addy Osmani]]
