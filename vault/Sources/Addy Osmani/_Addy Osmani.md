---
type: pack-overview
author: Addy Osmani
pack: osmani
name: addyosmani/agent-skills
source_path: .
upstream_commit: e997ac5
upstream_version: 0.6.18
licence: MIT
tags: [pack-overview, pack/osmani, moc]
updated: 26/11/2026
---

# Addy Osmani — agent-skills

> The most engineered pack of the three as a product: a six-phase SDLC, user-only phase commands, linted skill anatomy with anti-rationalization tables, five personas, and the only measured evidence on whether skills actually fire.

Upstream: `addyosmani/agent-skills` @ `e997ac5` (committed 23/11/2026), plugin version 0.6.18. Researched read-only; no hooks or scripts were run. Primary research: `research/osmani/00-pack-philosophy-infra.md`; decisions follow `research/00-SYNTHESIS.md` and `research/analysis/06-completeness-critique.md`.

Licence: MIT, "Copyright (c) 2025 Addy Osmani" (`LICENSE:3`). mstack carries this line in `THIRD_PARTY_NOTICES.md`; this vault quotes only short excerpts.

Sibling packs: [[_Matt Pocock]] · [[_pstack]]

---

## 1. Philosophy

- Purpose: encode "the workflows, quality gates, and best practices that senior engineers use" so agents follow them "across every phase of development" (`README.md:5`).
- Four design choices (`README.md:346-351`): **Process, not prose** · **Anti-rationalization** (every skill has an excuse → rebuttal table) · **Verification is non-negotiable** ("Seems right" is never sufficient) · **Progressive disclosure**.
- Authoring rules (`docs/skill-anatomy.md:151-170`): specific over general, evidence over assumption, token-conscious ("If removing it wouldn't change agent behavior, remove it"), model-neutral.
- "Write the Procedure, Not the Workaround":
  > if a step cannot be justified without naming a model, a model version, or one agent's private tool name, it belongs in an issue, not in a skill. (`docs/skill-anatomy.md:161`)
- Description rule: "Do not summarize the workflow — if the description contains process steps, the agent may follow the summary instead of reading the full skill." (`docs/skill-anatomy.md:42`)
- Idea sources: Google engineering culture (Hyrum's Law, Beyonce Rule, test pyramid, ~100-line change sizing, Chesterton's Fence, Shift Left, "code as liability") (`README.md:381`).

**Strength:** the most consistent skill anatomy of any pack, enforced by a linter. **Weakness:** "Google-scale" framing is heavy for a solo developer; 26 skills, many 300-400 lines (median ~300). Always-loaded description cost is ~2,570 tokens, the highest of the three packs (`analysis/05` §3).

## 2. Six-phase lifecycle

```
DEFINE  → PLAN   → BUILD  → VERIFY → REVIEW  → SHIP
/spec     /plan    /build   /test    /review   /ship
```

| Phase | Skills (`README.md:235-290`; `CLAUDE.md:21-26` gives the same list but omits constraint-driven-development) |
|---|---|
| Define | [[ao-interview-me]], [[ao-idea-refine]], [[ao-spec-driven-development]], [[ao-constraint-driven-development]] |
| Plan | [[ao-planning-and-task-breakdown]] |
| Build | [[ao-incremental-implementation]], [[ao-test-driven-development]], [[ao-context-engineering]], [[ao-source-driven-development]], [[ao-doubt-driven-development]], [[ao-frontend-ui-engineering]], [[ao-api-and-interface-design]] |
| Verify | [[ao-browser-testing-with-devtools]], [[ao-debugging-and-error-recovery]] |
| Review | [[ao-code-review-and-quality]], [[ao-code-simplification]], [[ao-security-and-hardening]], [[ao-performance-optimization]], [[ao-accessibility-engineering]] |
| Ship | [[ao-git-workflow-and-versioning]], [[ao-ci-cd-and-automation]], [[ao-deprecation-and-migration]], [[ao-documentation-and-adrs]], [[ao-observability-and-instrumentation]], [[ao-shipping-and-launch]] |

- **Durable artefacts carry the handoff, not chat.** `SPEC.md` → `tasks/plan.md` + `tasks/todo.md`. A fresh session per phase; on re-entry "Don't assume approvals you can't see in the artifacts" (`docs/getting-started.md:183-190`). A CI validator (`scripts/validate-artifact-paths.js`) guards this path contract.
- **Weakness:** the model is linear and phase-gated. The only "small change" path is a one-liner: "a small change can skip straight to `/test` and `/review`" (`docs/comparison.md:90`). There is no per-task-type pipeline.

### What this means for [[mstack-start]]

Osmani's lifecycle is the closest thing in any pack to a fixed pipeline, and it shows exactly what the initiator must improve: one pipeline for every task, with step-skipping left to the user's memory. Pieces worth keeping inside the initiator:

1. **Phase → command mapping** is the seed for step definitions in [[mstack-flow-feature]] (spec → plan → build → test → review → ship).
2. **Conditional steps with explicit criteria.** `/ship` skips its fan-out only when "the change touches 2 files or fewer, the diff is under 50 lines" and avoids auth, payments, data and config (`.claude/commands/ship.md:73`). The initiator should attach rules like this to each optional step, so a checkbox default is computed, not guessed.
3. **Single checkpoint, hedged ≠ approved.** `/build auto`: "Treat hedged responses ("looks reasonable", "I guess") as **not** approved." (`.claude/commands/build.md:35`). The initiator's checkbox confirmation should apply the same rule.
4. **"There is no orchestrator agent — the user IS the orchestrator."** (`references/orchestration-patterns.md:80`). Osmani rejects router personas that add "two paraphrasing hops" (`:294`). The initiator proposes and the user confirms; it does not run hidden chains. See [[ao-ref-orchestration-patterns]].

## 3. Routing surfaces (four, deliberately not stacked)

| Surface | Mechanism | mstack decision |
|---|---|---|
| Native description routing | "what it does" + "Use when …"; linter requires a positive trigger (`scripts/lib/skill-lint.js:63-64`) | **Keep.** All L1 skills use it |
| `using-agent-skills` meta-skill | ASCII decision tree + six Core Operating Behaviors | Behaviours → [[mstack-always-on]]; tree → [[mstack-start]] task classification. See [[ao-using-agent-skills]] |
| AGENTS.md intent mapping (OpenCode) | "If a task matches a skill, you MUST invoke it"; "even 1% chance" (`AGENTS.md:15-67`) | [[Dropped]]: over-triggers and contradicts the pack's own "one router" rule |
| User-only slash commands | Every command has `disable-model-invocation: true` (since PR #714) | **Keep** as L2. Commands = human-chosen entry points; skills = model-chosen |

The governing rule:

> What does not work is running two of them as your **active router at the same time**. (`docs/comparison.md:119`)

For mstack this means [[mstack-start]] must be the *only* router. It must not coexist with a SessionStart-injected tree or a second "ask-matt"-style map.

## 4. Session-start hook

- `hooks/session-start.sh` (33 lines) reads `using-agent-skills/SKILL.md` and emits it as `SessionStart` `additionalContext`, with a jq-less fallback.
- **Deliberately not wired by the Claude Code plugin:**
  > hosts that already route skills from their descriptions (Claude Code, Codex CLI) would run a second router on top of the native one (`hooks/session-start.sh:5-7`)
- Repeated in `CONTRIBUTING.md:93`: "always-on injection would create two routers for the same task". Has a CI regression test (`hooks/session-start-test.sh`).
- **mstack:** [[Dropped]]. No SessionStart router. If the initiator ever needs to run on every chat, that is a hook (harness config change, needs human review under InCorp_SG policy), and it must replace other routers, not add to them.

Other hooks (read only, not run):

| Hook | What it does | mstack |
|---|---|---|
| `sdd-cache-pre.sh` / `sdd-cache-post.sh` | Revalidating WebFetch cache; blocks a fetch only on HTTP 304, "No TTL: if validators don't catch a change, nothing will" (`hooks/sdd-cache-pre.sh:9`; design in `hooks/SDD-CACHE.md`) | Optional companion to [[mstack-check-docs]]; not built by default |
| `simplify-ignore.sh` (464 lines) | Hides marked blocks by rewriting source files on disk during the session | [[Dropped]]: fragile, rewrites files mid-session |

## 5. Evals and the description-clause finding

Three tiers plus Claude Code plugin evals (`evals/README.md`):

| Tier | Checks | Runs |
|---|---|---|
| 1 Structural | Frontmatter, naming, required sections, line budget, links, command parity, artefact paths, versions | CI, free |
| 2 Trigger and routing | Stemmed TF-IDF ranks each positive prompt's skill top-k; negatives must not rank #1; description collision warn 0.5 / error 0.75; rank-1 ratchet `--min-rank1 95` | CI, free |
| 3 Behavioural | Agent with the skill meets `expectations[]`, graded from the trace in a throwaway repo | On demand, tokens |
| Plugin evals | `claude plugin eval` with vs without the plugin (Δ); graders `tool_used` / `regex` / `llm`; **fires / stays-quiet pairs** | On demand |

13 plugin cases exist (`evals/plugin/`): review, tdd, simplify, gitflow and debugging, each with fires / stays-quiet pairs.

### The finding

- With plain descriptions, pasted-code requests ("Review this diff before I merge it", "write me a commit message for this diff", "what broke?") rarely or never fired the skill (plainest review phrasing 0 of 9; commit-message and "what broke?" prompts 0 of 3 each, `evals/README.md:116,124,130`); "the model reviewed the diff on its own, competently but without the verdict, the severity tiers or the five-axis pass" (`evals/README.md:116`).
- **Describing what the skill adds did not help.** What worked was a clause naming the request and saying the skill applies **even when the code/diff is pasted inline and the answer looks obvious**. Review went from 7/27 to 21/27 across four phrasings, and a later "looks quick to do" extension took the plainest phrasing from 3/12 to 12/12 (`:128`); simplify 0/9 → 8/9; gitflow → 6/6, 3/3 and 3/3; debugging → 9/9 (with "say how to confirm it" added). Adjacent must-not-fire prompts stayed at 0.
- TDD also needed a procedure sentence: "the skill writes the failing test first and changes the function second, never the change alone" (0/6 without, 6/6 with).
- **Routing drifts with the CLI.** TDD fell from 6/6 (2.1.283) to 1/12 (2.1.312) with an unchanged description. "pin `--model` and record the Claude Code version whenever you report numbers".
- Offline TF-IDF ranking and the live router disagree; stays-quiet cases guard the live boundary.

Example of the shipped clause (`skills/code-review-and-quality/SKILL.md:3`):

> Use when asked to review a diff or a pull request, even when the diff is pasted inline and the review looks quick to do from reading it.

**mstack:** MUST. Every L1 description follows the template in `00-SYNTHESIS.md` §7.2: "<what it does>. Use when <the moment>, even when <the thing> is pasted inline and <the answer> looks obvious. The skill <does X first>, never <the shortcut> alone." Authoring rule lives in [[mstack-write-for-ai]]. Each L1 skill gets a fires / stays-quiet pair re-measured on the user's CLI (2.1.332) with built-ins present. Osmani's numbers are dated to ≤2.1.319 and must not be inherited.

Also worth keeping: pressure cases (time, authority, sunk cost) and review precision evals that expect "zero confirmed new defects without inventing a blocker". The rejection ledger `evals/skill-impact.md` is currently empty.

## 6. Validators and CI

Zero-dependency Node scripts, run on Ubuntu, macOS and Windows:

| Script | Guards |
|---|---|
| `scripts/lib/skill-lint.js` (639 lines) | Name equals directory, kebab-case, description ≤1024 chars with a positive "Use when", **frontmatter limited to agentskills.io keys** (`name, description, license, compatibility, metadata, allowed-tools`), required sections (Overview / When to Use / Common Rationalizations / Red Flags / Verification), warning above 500 lines. Exemptions live in the linter, not the skill |
| `validate-commands.js` | Same command set and identical `description` across three dialects |
| `validate-artifact-paths.js` | SPEC / plan / todo path contract (written after PR #93 broke the pipeline) |
| `validate-reference-links.js` | Links into `references/` resolve, including anchors |
| `sync-shared-references.js` | Copies root `references/*.md` byte-for-byte into each linking skill (`--check` in CI) |
| `validate-versions.js` | All five manifests share one version |
| Contract tests | Extract shell snippets from skills and run them, e.g. the secret scan never prints the secret (issue #717) |

**mstack:** adopt a small `check_skills.mjs` (allowed keys, positive "Use when" on L1, line budget) and a router-parity check so [[mstack-start]]'s flow manifest cannot name a missing skill. Skip the five-manifest and three-dialect checks.

## 7. Multi-host packaging

One portable `skills/` core plus thin host adapters: "Host-specific paths are native discovery conventions, not branding aliases" (`README.md:357`).

| Host | Adapter |
|---|---|
| Claude Code | `.claude-plugin/plugin.json` (`"commands": ["./.claude/commands", "./commands"]`, `skills`, experimental `evals`), marketplace `addy-agent-skills` |
| Codex | `.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json` |
| Gemini CLI | `.gemini/commands/*.toml` |
| Antigravity / Copilot CLI | root `plugin.json`, `commands/*.toml` |
| OpenCode | `.opencode/skills` symlink + user-authored AGENTS.md |
| Cursor | docs only: 1-2 thin `alwaysApply` rules + skills on demand |
| Any | `npx skills add addyosmani/agent-skills` |

- Vendor runtime fields (`model`, `context: fork`, `disallowed-tools`) must not sit in top-level SKILL.md frontmatter (`docs/advanced-per-agent-configuration.md`).
- Built-in name collision: "Where a built-in command has the same name, as `/review` does, use the namespaced form: `/agent-skills:review`" (`README.md:39`).
- **mstack:** Claude Code first, one adapter. Three dialects and five manifests → [[Dropped]]. Lesson kept: avoid built-in names (`review-diff`, `mstack-release-check`).

## 8. Personas and orchestration (summary)

Skill = how, persona = who, command = when (`docs/agents.md:15-21`). "Personas do not call other personas"; the only endorsed multi-persona pattern is parallel fan-out with a merge in the main agent (`/ship`). Named anti-patterns: router persona, persona calling persona, sequential paraphrasing orchestrator, deep trees (max depth 1). Details in [[ao-ref-orchestration-patterns]]; mstack home [[mstack-ref-orchestration]].

## 9. Self-positioning (`docs/comparison.md`)

Credits Matt Pocock's grilling as "the sharpest requirements tool of the three" and Superpowers for autonomous runs; positions itself as whole-lifecycle with verification and evals. pstack is not mentioned. Admits the shared frontier: "None of these has solved **durable cross-session memory** well yet" (`docs/comparison.md:111`) → [[Gaps]].

---

## MOC: every Osmani note

Tier, phase and target columns mirror each note's frontmatter (regenerated during verification on 26/11/2026); if they ever disagree, the note's frontmatter is authoritative. "Web bundle" items (synthesis Q8) are parked as optional user-only extras.

### Skills (26)

| Note | Phase | Lines | Tier | Converges into |
|---|---|---|---|---|
| [[ao-accessibility-engineering]] | domain-specific | 133 | nice | [[mstack-release-check]], [[mstack-principle-prove-it-works]] |
| [[ao-api-and-interface-design]] | design | 369 | nice | [[mstack-glossary]], [[mstack-ref-idempotency]], [[mstack-principle-data-shape-and-boundaries]] |
| [[ao-browser-testing-with-devtools]] | domain-specific | 319 | nice | [[mstack-always-on]], [[mstack-flow-visual-parity]], [[mstack-principle-prove-it-works]] |
| [[ao-ci-cd-and-automation]] | shipping-ops | 395 | drop | [[mstack-release-check]], [[Dropped]] |
| [[ao-code-review-and-quality]] | review | 402 | nice | [[mstack-review]], [[mstack-principle-minimize-reader-load]] |
| [[ao-code-simplification]] | review | 331 | drop | [[Delegated to Built-ins]], [[mstack-principle-subtract-first]], [[mstack-principle-minimize-reader-load]] |
| [[ao-constraint-driven-development]] | testing-verification | 319 | must | [[mstack-quality-bar]], [[mstack-review]], [[mstack-flow-autonomous-run]], [[mstack-lessons]] |
| [[ao-context-engineering]] | meta-routing | 353 | nice | [[mstack-handoff]], [[mstack-setup]], [[mstack-always-on]], [[mstack-start]] |
| [[ao-debugging-and-error-recovery]] | debugging | 300 | nice | [[mstack-root-cause-analysis]], [[mstack-flow-bug-fix]], [[mstack-always-on]], [[mstack-principle-fix-root-causes]] |
| [[ao-deprecation-and-migration]] | shipping-ops | 252 | nice | [[mstack-task-list]], [[mstack-principle-subtract-first]], [[mstack-release-check]] |
| [[ao-documentation-and-adrs]] | writing | 320 | nice | [[mstack-glossary]], [[mstack-humanize]], [[mstack-write-for-ai]], [[mstack-release-check]], [[Gaps]] |
| [[ao-doubt-driven-development]] | review | 245 | must | [[mstack-review]], [[mstack-ref-orchestration]], [[mstack-flow-autonomous-run]] |
| [[ao-frontend-ui-engineering]] | domain-specific | 346 | nice | [[mstack-proof-of-concept]], [[mstack-flow-visual-parity]], [[Gaps]] |
| [[ao-git-workflow-and-versioning]] | shipping-ops | 355 | nice | [[mstack-commit]], [[mstack-release-check]], [[mstack-build]], [[mstack-flow-pause-safely]], [[mstack-ref-orchestration]] |
| [[ao-idea-refine]] | ideation | 195 | nice | [[mstack-deep-dive]], [[Dropped]] |
| [[ao-incremental-implementation]] | implementation | 249 | nice | [[mstack-build]], [[mstack-flow-feature]], [[mstack-always-on]], [[mstack-principle-sequence-verifiable-units]], [[mstack-principle-subtract-first]], [[mstack-ref-definition-of-done]] |
| [[ao-interview-me]] | ideation | 235 | nice | [[mstack-deep-dive]], [[mstack-start]], [[mstack-always-on]] |
| [[ao-observability-and-instrumentation]] | shipping-ops | 238 | nice | [[mstack-release-check]] |
| [[ao-performance-optimization]] | testing-verification | 267 | nice | [[mstack-kpi]], [[mstack-flow-hillclimb]] |
| [[ao-planning-and-task-breakdown]] | spec-planning | 259 | nice | [[mstack-task-list]], [[mstack-ref-definition-of-done]] |
| [[ao-security-and-hardening]] | review | 216 | must | [[mstack-ref-security]], [[Delegated to Built-ins]] |
| [[ao-shipping-and-launch]] | shipping-ops | 336 | nice | [[mstack-release-check]] |
| [[ao-source-driven-development]] | implementation | 217 | must | [[mstack-check-docs]], [[mstack-always-on]], [[mstack-commit]] |
| [[ao-spec-driven-development]] | spec-planning | 307 | nice | [[mstack-requirements]], [[mstack-task-list]], [[mstack-flow-multi-phase-plan]] |
| [[ao-test-driven-development]] | testing-verification | 400 | must | [[mstack-test-first]], [[mstack-flow-bug-fix]], [[mstack-principle-test-behavior]], [[mstack-always-on]] |
| [[ao-using-agent-skills]] | meta-routing | 194 | nice | [[mstack-always-on]], [[mstack-start]], [[mstack-ref-definition-of-done]] |

### Agent personas (5) — `Agents/`

| Note | Phase | Lines | Tier | Converges into |
|---|---|---|---|---|
| [[ao-agent-accessibility-auditor]] | domain-specific | 135 | nice | [[mstack-release-check]], [[mstack-principle-prove-it-works]] |
| [[ao-agent-code-reviewer]] | review | 102 | drop | [[mstack-review]], [[Dropped]] |
| [[ao-agent-security-auditor]] | review | 112 | nice | [[mstack-release-check]], [[mstack-ref-security]], [[Delegated to Built-ins]] |
| [[ao-agent-test-engineer]] | testing-verification | 95 | nice | [[mstack-test-first]], [[mstack-release-check]] |
| [[ao-agent-web-performance-auditor]] | testing-verification | 184 | nice | [[mstack-kpi]], [[mstack-principle-explain-the-number]] |

### Slash commands (10) — `Commands/`

All are `disable-model-invocation: true`, shipped in three dialects (`.claude/commands/*.md`, `.gemini/commands/*.toml`, `commands/*.toml`; `/plan` is `planning.toml` in both TOML dialects).

| Note | Phase | Lines | Tier | Cluster | Converges into |
|---|---|---|---|---|---|
| [[ao-command-spec]] | spec-planning | 22 | nice | [[Cluster - Spec]] | [[mstack-requirements]], [[mstack-flow-feature]] |
| [[ao-command-plan]] | spec-planning | 19 | nice | [[Cluster - Tickets]] | [[mstack-task-list]] |
| [[ao-command-build]] | implementation | 45 | must | [[Cluster - Implementation]] | [[mstack-build]], [[mstack-flow-autonomous-run]], [[mstack-start]] |
| [[ao-command-test]] | testing-verification | 20 | nice | [[Cluster - TDD]] | [[mstack-test-first]], [[mstack-flow-bug-fix]] |
| [[ao-command-review]] | review | 17 | nice | [[Cluster - Code Review]] | [[mstack-review]] |
| [[ao-command-code-simplify]] | review | 23 | drop | [[Cluster - Simplification]] | [[Delegated to Built-ins]] |
| [[ao-command-constraints]] | testing-verification | 33 | must | [[Cluster - Definition of Done]] | [[mstack-quality-bar]], [[mstack-review]] |
| [[ao-command-ship]] | shipping-ops | 73 | must | [[Cluster - Definition of Done]] | [[mstack-release-check]], [[mstack-ref-orchestration]] |
| [[ao-command-webperf]] | domain-specific | 33 | nice | [[Cluster - Performance]] | [[mstack-kpi]], [[mstack-principle-explain-the-number]], [[Dropped]] |
| [[ao-command-a11y]] | domain-specific | 32 | nice | — | [[Dropped]], [[mstack-release-check]], [[mstack-principle-prove-it-works]] |

### References (7) — `References/`

| Note | Lines | Tier | Converges into |
|---|---|---|---|
| [[ao-ref-definition-of-done]] | 67 | must | [[mstack-ref-definition-of-done]] |
| [[ao-ref-orchestration-patterns]] | 370 | must | [[mstack-ref-orchestration]], [[mstack-start]] |
| [[ao-ref-security-checklist]] | 250 | must | [[mstack-ref-security]] |
| [[ao-ref-testing-patterns]] | 236 | nice | [[mstack-test-first]], [[mstack-principle-test-behavior]] |
| [[ao-ref-performance-checklist]] | 239 | nice | [[mstack-kpi]] |
| [[ao-ref-observability-checklist]] | 92 | nice | [[mstack-release-check]] |
| [[ao-ref-accessibility-checklist]] | 160 | nice | [[mstack-release-check]] |

### Pack infrastructure (no separate note)

| Item | Decision |
|---|---|
| Description clause + fires / stays-quiet evals | MUST → [[mstack-write-for-ai]] authoring rule + mstack `evals/plugin/` |
| Anti-rationalization / Red Flags / Verification tail | NICE, selectively: keep only checkable rows |
| Session-start router hook | [[Dropped]] |
| `simplify-ignore` hook | [[Dropped]] |
| `sdd-cache` hooks | Optional with [[mstack-check-docs]] |
| AGENTS.md "MUST / even 1% chance" | [[Dropped]] |
| Three command dialects, five manifests | [[Dropped]] |
| Skill linter (allowed keys, positive trigger) | NICE → mstack `scripts/check_skills.mjs` |
| Path-scoped rule `.claude/rules/skills-contributing.md` | NICE → mstack `.claude/rules/skills.md` |
| Durable cross-session memory | [[Gaps]] |

## Convergence clusters touched

[[Cluster - Grilling and Intent]] · [[Cluster - Spec]] · [[Cluster - Tickets]] · [[Cluster - Architecture]] · [[Cluster - Implementation]] · [[Cluster - TDD]] · [[Cluster - Debugging]] · [[Cluster - Code Review]] · [[Cluster - Simplification]] · [[Cluster - Writing]] · [[Cluster - Research]] · [[Cluster - Handoff and Resume]] · [[Cluster - Definition of Done]] · [[Cluster - Performance]] · [[Cluster - PR and Commit]] · [[Cluster - Routing]]

Osmani has no retro or learning skill: [[Cluster - Retro]] gets nothing from this pack.
