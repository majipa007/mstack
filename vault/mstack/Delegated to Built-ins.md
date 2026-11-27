---
type: mstack-target
kind: index
status: draft
name: Delegated to Built-ins
tags: [mstack, kind/index, status/draft, decision/delegate]
updated: 26/11/2026
---

# Delegated to Built-ins

> Jobs that Claude Code already ships a skill for. mstack calls the built-in instead of shipping a competing description, and names its own skills so they do not clash.

Evidence: analysis/06 §5.1-5.2 (live harness, CLI 2.1.332). Built-in skills sit in the same model-visible list as plugin skills, so a duplicate description competes for the same moment.

## Formally delegated

| Job | Built-in | Source items it replaces | What mstack still ships |
|---|---|---|---|
| Cleanup / simplification pass | `/simplify` | [[ao-code-simplification]], [[ao-command-code-simplify]] | Principle files callers point it at: [[mstack-principle-minimize-reader-load]], [[mstack-principle-subtract-first]]. Osmani's "don't remove comments you don't understand" kept for normal work. |
| Security pass on pending changes | `security-review` | The trigger moment of [[ao-security-and-hardening]] | The content as [[mstack-ref-security]] (with the InCorp_SG overlay), read by [[mstack-review]] and [[mstack-release-check]] |

Both are called as steps from flows (e.g. step 17 of [[mstack-flow-feature]], the security route of [[mstack-flow-bug-fix]]) and from [[mstack-release-check]].

## Used as mechanisms (not a pack item replaced)

| Built-in | Used by | For |
|---|---|---|
| `/loop` | [[mstack-flow-autonomous-run]], [[mstack-flow-hillclimb]] | Wake mechanism (replaces pstack's Cursor `/loop`; also covers dropped [[mp-loop-me]]) |
| `Explore` subagent | [[mstack-ref-orchestration]], [[mstack-check-docs]] | Read-only research isolation, as Osmani recommends |

## Competing built-ins (not delegated: names chosen to avoid the clash)

| Built-in | mstack equivalent | Decision |
|---|---|---|
| `code-review` | [[mstack-review]] | Keep mstack's (two axes plus Correctness). Never name it `review` or `code-review`. Evals must check that **mstack's** skill fires on "review this diff". |
| `ship` (`ship-local`) | [[mstack-release-check]] | Keep mstack's (fan-out GO/NO-GO with rollback plan). Name it `mstack-release-check`. Built-in `ship` is user-typed only. |
| `steward` (PR watcher) | PR babysitting graft from [[ps-playbook-babysit]] in [[mstack-release-check]] | **Open:** delegate babysitting to `steward`? See [[Open Questions]]. |
| `init` | [[mstack-setup]] | Different job: `init` writes a CLAUDE.md; setup writes the mstack L0 block, tracker pointer, glossary path, verify command. Check both do not edit the same block. |
| `run` | Verify steps ([[mstack-principle-prove-it-works]]) | Candidate: let "prove it on the matching surface" call `run` for apps. Open. |

## Housekeeping

- Uninstall the installed `mattpocock-skills` 1.3.1 plugin when mstack goes in, or 11 disciplines exist twice (analysis/06 §5.2). **This changes harness config: human review needed (InCorp_SG).**
- Fires / stays-quiet eval pairs run on 2.1.332 **with these built-ins present** as competitors.

## Related

[[Dropped]] · [[Layers]] · [[Activation]] · [[Cluster - Simplification]] · [[Cluster - Code Review]]
