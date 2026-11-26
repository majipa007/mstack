---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: implement
source_path: skills/engineering/implement/SKILL.md
upstream_commit: 6f7f783
lines: 17
phase: implementation
invocation: user-only
tier: nice
cluster: "[[Cluster - Implementation]]"
converges_into: ["[[mstack-implement]]", "[[mstack-flow-feature]]"]
tags: [skill, pack/mattpocock, phase/implementation, tier/nice]
updated: 26/11/2026
---

# implement

> A 17-line, user-only orchestrator that builds one spec or ticket: fetch, TDD at agreed seams, typecheck cadence, review, commit.

## What it does

Builds a single piece of work (a spec or a ticket) from start to commit. It holds almost no content of its own; its value is the order it imposes on other skills ([[mp-tdd]], then [[mp-code-review]]).

## When it fires

User only. Frontmatter sets `disable-model-invocation: true` and `agents/openai.yaml` sets `allow_implicit_invocation: false`. Typed as `/implement`. Per [[mp-ask-matt]], two routes: for a multi-session build, once per ticket after `/to-spec` → `/to-tickets`, `/clear`ing context between tickets; for a build that is not multi-session, "right here, in the same context window" (`skills/engineering/ask-matt/SKILL.md:28`).

## How it works

1. If given a ticket reference, fetch it from the tracker and state its title; ask if the reference is ambiguous.
2. Call `tdd` "where possible, at pre-agreed seams".
3. Typecheck and run single test files regularly; run the full suite once at the end.
4. Call `code-review` on the work.
5. Commit to the current branch.

## Notable ideas

- Verification cadence in one line: "Run typechecking regularly, single test files regularly, and the full test suite once at the end." (`skills/engineering/implement/SKILL.md:13`)
- Composition by reference, not copied text: "Call the Skill tool with "tdd" where possible, at pre-agreed seams." (`skills/engineering/implement/SKILL.md:11`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Tiny; zero always-loaded cost (user-only) | **Sequencing defect:** review runs before "Commit your work", but `code-review` diffs `<fixed-point>...HEAD` and fails on an empty diff, so uncommitted work is unreviewed or stale (`analysis/01` §4.2, adopted per `analysis/06` C9) |
| Clear cadence line worth keeping verbatim in spirit | No step to fix review findings before committing (unlike [[mp-implement-spec]] step 7) |
| Chains disciplines instead of restating them | No definition of done, no acceptance-criteria check; commits straight to the current branch, no branch or PR step |

## Convergence

**Decision:** merge (graft). Not a base. Matt's implementation story is the weakest link in his chain (`00-SYNTHESIS.md` §2.1); [[mstack-implement]] takes its **contract** from Osmani `/build auto` and its **execution discipline** from pstack (`analysis/06` C4).

What goes where:
- **Cadence line** (typecheck + single test file often, full suite once) → [[mstack-implement]] single-ticket mode, and the "build" step of [[mstack-flow-feature]].
- **Fetch ticket + state its title, ask if ambiguous** → [[mstack-implement]] step 1, with the task target being local markdown issues by default, or the optional tracker adapter set by [[mstack-setup]].
- **TDD at pre-agreed seams** → [[mstack-implement]] calls [[mstack-tdd]]; seams come from the spec/ticket and are confirmed only when interactive.
- **Fixes required in mstack:** commit per slice, then review the range with [[mstack-review-diff]]; fix review findings before the final commit; check against [[mstack-ref-definition-of-done]].

Pipeline role ([[mstack-start]]): for a "feature" or "small change" task the initiator proposes `implement (single-ticket)` as a checked step after spec/tickets; the user can untick spec/tickets for a 1-2 file change.

## Related

- Same pack: [[mp-implement-spec]] · [[mp-tdd]] · [[mp-code-review]] · [[mp-ask-matt]] · [[mp-to-tickets]] · [[mp-setup-matt-pocock-skills]] · [[_Matt Pocock]]
- Cluster: [[Cluster - Implementation]]
- Same job elsewhere: [[ao-incremental-implementation]] · [[ao-command-build]] · [[ps-playbook-feature]] · [[ps-principle-sequence-verifiable-units]] · [[ps-principle-build-the-lever]]
- mstack: [[mstack-implement]] · [[mstack-flow-feature]] · [[mstack-ref-worker]] · [[mstack-ref-definition-of-done]]
