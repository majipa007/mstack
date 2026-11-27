---
type: mstack-target
kind: index
status: draft
name: Dropped
tags: [mstack, kind/index, status/draft, decision/drop]
updated: 27/11/2026
---

# Dropped

> Every source item mstack does not adopt, and why. Dropping a skill does not always drop its best idea: the last column says where a surviving idea went.

Sources: synthesis §4 DROP rows, analysis/06 §5.4-5.5, and the [[Convergence Map]] drop decisions. The test applied (analysis/06 §5.5, Matt's own retirement rule): if the base model now does it well enough, or it is author-specific, vendor-specific or fragile, it does not ship as a skill; keep at most its one non-obvious rule.

## Dropped skills, agents, commands and references

### Matt Pocock

| Item | Reason | Surviving idea goes to |
|---|---|---|
| [[mp-scaffold-exercises]] | Course-authoring tool, author-specific | none |
| [[mp-migrate-to-shoehorn]] | One-library, JS/TS-only one-off | Upgrade flow candidate in [[Gaps]] G4 |
| [[mp-teach]] | Multi-session course tutor; personal; not a real overlap with pstack `teach` (synthesis §5 row 13) | "Explain this code" lives in [[mstack-check-docs]] via [[ps-teach]] |
| [[mp-writing-fragments]] | Beta, personal writing workflow | none |
| [[mp-writing-shape]] | Beta, personal writing workflow | none |
| [[mp-writing-beats]] | Beta, personal writing workflow | none |
| [[mp-software-factory]] | Beta, author-specific orchestration | [[mstack-ref-orchestration]] covers the pattern |
| [[mp-loop-me]] | Beta | Built-in `/loop` ([[Delegated to Built-ins]]) |
| [[mp-chief-of-staff]] | Beta, author-specific | "Dated, commit-pinned claims" → [[mstack-handoff]] |
| [[mp-setup-pre-commit]] | JS-only one-off setup (Husky, lint-staged) | Lint/hook offers in [[mstack-setup]] (human review) |
| [[mp-setup-ts-deep-modules]] | TS-only beta | "Prove the guard bites" → [[mstack-principle-encode-lessons-in-structure]] |

### pstack (Lauren Tan)

| Item | Reason | Surviving idea goes to |
|---|---|---|
| [[ps-make-bot-ui]] | Cursor bot UI only | "Content is data" and redaction lines → [[mstack-always-on]] |
| [[ps-ketchup-video]] | Video rendering, Cursor tooling | Text catch-up reply from [[ps-ketchup]] → [[mstack-flow-autonomous-run]] |
| [[ps-reproduce-and-fix-issues]] | Cursor-only benny automation | Bug flow already covers it: [[mstack-flow-bug-fix]] |
| [[ps-setup-benny]] | Cursor-only benny automation | none |
| [[ps-triage-issue-reports]] | Cursor-only benny automation | Triage shape from [[mp-triage]] → [[mstack-task-list]] |
| [[ps-setup-pstack]] | Writes hard-coded model slugs that rot with vendor churn | Setup pattern → [[mstack-setup]] |
| [[ps-agent-poteto-agent]] | Cursor agent wrapper around the hub | Kickoff line "read the contract first" → [[mstack-ref-worker]] |
| [[ps-agent-comment-sicko]] | Persona voice; opinionated | At most one review rule in [[mstack-review]] |
| [[ps-no-comments]] | Opinionated house style | Same as above |
| [[ps-bro]] | Trivial plain-language re-pitch | Covered by the [[mp-wait-what]] graft in [[mstack-humanize]] |
| [[ps-typescript-best-practices]] | Language-specific as a skill | Could return as a path-scoped rule (`paths: ["**/*.ts"]`) |
| [[ps-statechart]] | Heavy external tool | State-machine advice in [[mstack-principle-data-shape-and-boundaries]]; optional later |
| [[ps-playbook-worktree-cleanup]] | Deletes user state; macOS-specific | none |

### Addy Osmani

| Item | Reason | Surviving idea goes to |
|---|---|---|
| [[ao-frontend-ui-engineering]] | Web-only; optional web bundle off by default (Q8) | Referenced by [[mstack-flow-visual-parity]] |
| [[ao-accessibility-engineering]] | Web-only bundle (Q8) | none by default |
| [[ao-browser-testing-with-devtools]] | Web-only; needs the chrome-devtools MCP (Q8) | Screenshot verification idea in [[mstack-flow-visual-parity]] |
| [[ao-agent-accessibility-auditor]] | Web bundle persona | none by default |
| [[ao-agent-web-performance-auditor]] | Web bundle persona | none by default |
| [[ao-command-a11y]] | Web bundle command | none by default |
| [[ao-command-webperf]] | Web bundle command | none by default |
| [[ao-ref-accessibility-checklist]] | Web bundle reference | none by default |

If Q8 is answered "yes, I build UIs", these eight return as a user-only optional bundle.

## Dropped as standalone, merged elsewhere

Tier `drop` as a skill in synthesis §4, but the content is kept.

| Item | Merged into |
|---|---|
| [[ps-in-your-own-words]] | Restate-the-goal line in [[mstack-always-on]] |
| [[mp-claude-handoff]] | `--bg` option of [[mstack-handoff]] (bodies share every paragraph but one, analysis/06 §5.9) |
| [[ao-ci-cd-and-automation]] as a skill | Reference read by [[mstack-release-check]]; GitHub Actions only, Azure DevOps gap in [[Gaps]] G2 |
| [[ps-playbook-autopilot-full]], [[ps-playbook-autopilot-stack]] | Principles only, in [[mstack-flow-autonomous-run]] |
| [[ps-poteto-help]] | "Answer and hand back a prompt" in [[mstack-start]] |

## Dropped non-skill material

| Item | Pack | Reason |
|---|---|---|
| `hooks/simplify-ignore.sh` | Osmani | Rewrites files on disk; fragile |
| `hooks/session-start.sh` (router injection) | Osmani | A second router costing about 2,500 tokens per session; Osmani himself declines to wire it |
| `hooks/sdd-cache-*` | Osmani | Host plumbing |
| `commands/*.toml`, `.gemini/`, `.opencode/` dialects | Osmani | Three command dialects for other hosts; mstack targets Claude Code only |
| `AGENTS.md` "MUST / even 1% chance" wording | Osmani | Over-firing tone; mstack uses the eval-tuned description template instead |
| Persona duplicates of skills | Osmani | Same content twice; personas kept only as leaf reviewers in [[mstack-release-check]] |
| `skills/poteto-mode/scripts/*` (bootstrap, watch-pr, worktree-audit) | pstack | Cursor- and macOS-specific; built-ins cover PR watching |

## Rejected parts inside adopted merges

Ideas from adopted skills that were explicitly **not** carried over.

| Rejected part | From | Why | Decided in |
|---|---|---|---|
| One question per turn | [[ao-interview-me]] | Matt's frontier batching is faster to check | synthesis §5 row 1 |
| Commands / Structure / Code Style spec sections | [[ao-spec-driven-development]] | Belong in CLAUDE.md, not per-feature specs | synthesis §5 row 2 |
| "Propose a hybrid" design step | [[mp-codebase-design]] | Replaced by [[ps-arena]] base-plus-graft | synthesis §5 row 4 |
| "Safe Fallback Patterns" | [[ao-debugging-and-error-recovery]] | Hide bugs; allowed only for legitimate states | [[mstack-principle-fix-root-causes]] |
| Refactor inside the TDD loop; 80/15/5 pyramid | [[ao-test-driven-development]] | Matt's integration-first, refactor-out-of-loop is the lean (Q6) | synthesis §5 row 7 |
| Mandatory delegation for every feature and bug | [[ps-playbook-feature]], [[ps-playbook-bug-fix]] | Costly for small work; optional step in flows | [[mstack-flow-feature]] |
| Hard-coded model slugs, Cursor `/loop`, cloud-agent verifiers | pstack playbooks | Vendor churn; Claude Code equivalents used | [[Delegated to Built-ins]] |
| Cross-vendor judge | [[ps-arena]], [[ps-show-me-your-work]] | Collapses to Claude in Claude Code; sending code to another vendor is third-party sharing (PDPA review, Q9) | synthesis §9 |
| "Never call a tool that shows a person a question" | pstack `worker.md` | Planning must be able to ask | [[mstack-ref-worker]] |
| Description-only rule statements | 4 pstack principle leaves | The rule is lost when ported; mstack states it in the body | analysis/06 §5.9 |
| Router skill listing every skill | [[ao-using-agent-skills]] | Two routers; core behaviours kept in L0 only | [[mstack-always-on]] |

## Related

[[Delegated to Built-ins]] · [[Convergence Map]] · [[Gaps]] · [[Open Questions]]

## Retired mstack designs (27/11/2026)

| Item | Reason | Surviving idea goes to |
|---|---|---|
| Preset flows: [[mstack-flow-bug-fix]], [[mstack-flow-feature]], [[mstack-flow-hillclimb]], [[mstack-flow-autonomous-run]], [[mstack-flow-pause-safely]], [[mstack-flow-multi-phase-plan]], [[mstack-flow-visual-parity]] (and the 19 flow files in v0.1.0) | Templates limit the model: every task and codebase is different. Replaced by dynamic pipelines | [[mstack-start]] builds each plan from its step menu; each flow's discipline lives in the skill it named |
| [[mstack-figure-it-out]] | Building a custom plan is now what `start` always does | [[mstack-start]] step 3 |
| [[mstack-grill-docs]] | An alias for two steps | [[mstack-deep-dive]] + [[mstack-glossary]] as two planned steps |
