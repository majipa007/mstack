---
type: source-skill
author: Addy Osmani
pack: osmani
name: idea-refine
source_path: skills/idea-refine/SKILL.md
upstream_commit: e997ac5
lines: 195
phase: ideation
invocation: model
tier: nice
cluster: "[[Cluster - Grilling and Intent]]"
converges_into: ["[[mstack-deep-dive]]", "[[Dropped]]"]
tags: [skill, pack/osmani, phase/ideation, tier/nice]
updated: 26/11/2026
---

# idea-refine

> Diverge-then-converge ideation: named-lens variations, a stress test, and a one-pager whose "Not Doing" list is the point.

## What it does

Turns a vague concept into a sharp one-pager (Problem, Recommended Direction, Key Assumptions to Validate, MVP Scope, Not Doing (and Why), Open Questions). Product-flavoured; sits between [[ao-interview-me]] (unsure what you want) and [[ao-spec-driven-development]] (direction already chosen).

## When it fires

Model-invoked from its description; trigger phrases "ideate", "refine this idea", "stress-test my plan". The examples show it typed as `/ideate` (`skills/idea-refine/examples.md:9`). Supporting files: `frameworks.md` (SCAMPER, HMW, First Principles, JTBD, Pre-mortem), `refinement-criteria.md` (painkiller/vitamin, differentiation ranking, Must/Should/Might assumption audit), `examples.md` (three sessions), `scripts/idea-refine.sh` (`mkdir -p docs/ideas`).

## How it works

1. **Understand and expand.** Restate as "How Might We"; ask 3-5 sharpening questions via `AskUserQuestion`; generate 5-8 variations through named lenses (Inversion, Constraint removal, Audience shift, Combination, Simplification, 10x, Expert); ground in the codebase with Glob/Grep/Read when inside one.
2. **Evaluate and converge.** Cluster into 2-3 directions; test each on user value (painkiller or vitamin), feasibility, differentiation; surface hidden assumptions (betting on / could kill it / ignoring).
3. **Sharpen and ship.** Write the one-pager to `docs/ideas/<name>.md`, only after the user confirms.

## Notable ideas

- "**The "Not Doing" list is arguably the most valuable part.** Focus is about saying no to good ideas." (`skills/idea-refine/SKILL.md:145`)
- "**Be honest, not supportive.** If an idea is weak, say so with kindness." (`skills/idea-refine/SKILL.md:113`)
- "**Don't just list ideas — tell a story.** Each variation should have a reason it exists" (`skills/idea-refine/SKILL.md:156`)
- Variations are labelled by the lens that produced them, which teaches the thinking pattern.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Painkiller/vitamin and differentiation ranking are real product tools | Product-flavoured; weak fit for pure engineering choices |
| Not Doing list and assumption audit with a test per assumption | Depends on `AskUserQuestion` (not portable) |
| Strong examples that show the skill holding opinions | "Philosophy" section is fluff; shell script is pointless |
| | Output overlaps [[ao-interview-me]] intent doc and spec Objective |

## Convergence

**Decision:** graft the diverge half into grilling as a second mode; drop the rest. The synthesis does not tier it separately; this follows the shard merge plan (`research/osmani/01-define-plan.md`, "Merge": interview-me + idea-refine + grilling → one Define skill with two modes) and cluster 1 of `00-SYNTHESIS.md` §5.

What goes where:
- **Named-lens variations (Inversion, Simplification, 10x...), Not Doing list, Must/Should/Might assumption audit with a test each** → [[mstack-deep-dive]] "diverge on options" mode, emitted into the single intent artefact (Intent / Not doing / Assumptions to validate) that feeds [[mstack-requirements]].
- **Painkiller/vitamin and differentiation ranking** → [[mstack-deep-dive]] reference file, loaded only in diverge mode.
- **Dropped** ([[Dropped]]): `scripts/idea-refine.sh`, the Philosophy section, the separate `docs/ideas/` artefact, the `AskUserQuestion` dependency (Claude Code's own question UI is used by [[mstack-start]] instead).

Pipeline role ([[mstack-start]]): an optional "explore options" checkbox the initiator offers (unchecked by default) on new-feature or new-product tasks; never on bug fixes.

## Related

- Same pack: [[ao-interview-me]] · [[ao-spec-driven-development]] · [[ao-planning-and-task-breakdown]] · [[ao-using-agent-skills]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Grilling and Intent]]
- Same job elsewhere: [[mp-grilling]] · [[mp-wayfinder]] · [[mp-to-questionnaire]] · [[ps-sharpen]] · [[ps-reframe]] · [[ps-principle-exhaust-the-design-space]]
- mstack: [[mstack-deep-dive]] · [[mstack-requirements]] · [[mstack-start]]
