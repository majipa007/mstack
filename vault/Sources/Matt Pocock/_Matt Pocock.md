---
type: pack-overview
author: Matt Pocock
pack: mattpocock
name: mattpocock/skills ("Skills For Real Engineers")
source_path: .
upstream_commit: 6f7f783
upstream_version: 1.3.2
licence: MIT
skill_count: 39
promoted_count: 27
model_invoked_count: 11
user_only_promoted_count: 16
tags: [pack-overview, pack/mattpocock, moc]
updated: 26/11/2026
---

# Matt Pocock: mattpocock/skills

> Small, composable skills grounded in classic engineering books. Strongest at the **beginning** of the lifecycle (grilling, glossary, spec, tickets) and at **debugging**. Its sharpest pack-level idea is the written test for user-invoked versus model-invoked skills.

Upstream: `mattpocock/skills` @ `6f7f783` (25/11/2026), package and plugin version `1.3.2`. Read-only clone; nothing in it was run.

## Philosophy

- The pack positions itself against process frameworks that "own the process" (GSD, BMAD, Spec-Kit). It aims to be small and adaptable instead:
  > "These skills are designed to be small, easy to adapt, and composable. They work with any model." (`README.md:19`)
- The README is built around **four agent failure modes**, each anchored in a book:

| Failure mode | Book anchor | Fix in the pack |
|---|---|---|
| Agent didn't do what I want | Pragmatic Programmer | [[mp-grill-me]], [[mp-grill-with-docs]] |
| Agent is way too verbose | Evans, DDD (ubiquitous language) | `GLOSSARY.md` via [[mp-domain-modeling]] |
| The code doesn't work | Pragmatic Programmer (feedback rate) | [[mp-tdd]], [[mp-diagnosing-bugs]] |
| We built a ball of mud | Beck (XP), Ousterhout (deep modules) | [[mp-to-spec]], [[mp-improve-codebase-architecture]] |

- Every skill exists because of an observed failure, not a feature wish. That rule is written down as the SCOPE bar (below).
- Human gates stay in: grilling has a confirmation gate, `retro` only proposes, and tickets are typed HITL or AFK.

## Shape: buckets and maturity

| Bucket | Skills | Status | Ships in plugin |
|---|---|---|---|
| `skills/engineering/` | 20 | Promoted, daily code work | Yes |
| `skills/productivity/` | 7 | Promoted, non-code work | Yes |
| `skills/in-progress/` | 8 | Beta, "public on purpose", may disappear | No |
| `skills/misc/` | 4 | Frozen, kept but not maintained | No |
| `skills/deprecated/` | 0 | A retired skill is deleted; its changeset names the replacement | No |

Bodies are tiny (median about 30 lines in productivity). Skills call other skills instead of repeating them: `grilling` is the one interview implementation, and `grill-me` and `grill-with-docs` are thin aliases.

## SCOPE bar (curation)

An idea or feedback issue stays open only if it clears both parts (`SCOPE.md:7-10`):

1. **Observed failure.** Something went wrong in a real session. "A hypothetical improvement ... does not clear this part."
2. **Fits the philosophy.** Not a config option, harness-specific branch or personal tweak. Those belong in the user's own `CLAUDE.md` or a fork.

New skills are closed: "If the behaviour composes from existing skills, it does not get a new one." (`SCOPE.md:18`). The bug issue template asks for model, effort and how full the context was (`.github/ISSUE_TEMPLATE/bug.yml:36-37`).

**mstack adopts the bar** as its own rule for adding or changing a skill (see [[mstack-setup]] governance and [[Gaps]] for anything that fails it but is still needed).

## Invocation model (model-invoked vs user-only)

Defined in `.agents/invocation.md`. The split is binary and mirrored in Codex `agents/openai.yaml`.

| Mode | Frontmatter | Description style | Role |
|---|---|---|---|
| **User-invoked** | `disable-model-invocation: true` | One human-facing line, no trigger list | Orchestrators (flows): spec, tickets, implement, retro, router |
| **Model-invoked** (default) | flag omitted | Rich "Use when ..." trigger phrasing | Disciplines: grilling, tdd, diagnosing-bugs, code-review, pr, prototype, research, domain-modeling, codebase-design, wizard, writing-for-agents |

Rules worth keeping:

- **The test:** "could the model usefully reach for this autonomously?" (`.agents/invocation.md:6`). Reuse is a reason to extract a skill, not the test.
- **Composition:** "A user-invoked skill may invoke model-invoked skills, but it can never reach another user-invoked skill." (`.agents/invocation.md:8`)
- **Explicit calls:** dependencies are written as `Call the Skill tool with "grilling"`, one call per skill, never a bare `/skill` mention or a `../other/FILE.md` path (`.agents/invocation.md:16,20`).
- **Hard vs soft dependencies** (ADR 0001): only skills whose output is *wrong* without config point at `/setup-matt-pocock-skills`.

Known costs, admitted in the pack's own docs: user-only skills are hidden from the model's skill list, so the router reports them missing ("It told me half the skills aren't installed.", `docs/engineering/ask-matt.md:55-57`), and "A skill that names another skill does not reliably cause that skill to load" (`docs/productivity/grilling.md:73`).

**Why this matters for [[mstack-start]].** If the initiator is a user-only or always-on planner, Matt's composition rule means it cannot *call* other user-only flows. It can only call model-invoked disciplines, or hand the user the next command. The initiator therefore needs a static manifest of flows (the [[mstack-flow-feature]], [[mstack-flow-bug-fix]] and sibling flow notes) rather than trusting the skill list.

## The router as a precursor to the initiator

[[mp-ask-matt]] is a user-only map, not an executor. It already describes the shape the user wants from [[mstack-start]]:

- one **main flow** (idea to ship): `grill-with-docs → (prototype detour) → to-spec → to-tickets → implement / implement-spec (tdd) → code-review → pr → retro`;
- **on-ramps** that join it: broken thing → `diagnosing-bugs`; incoming issues → `triage`; huge foggy effort → `wayfinder`;
- **branches** decided by questions ("is this a multi-session build?", "can you settle every question in conversation?");
- a **phase-boundary tree** (`PHASE-BOUNDARIES.md`): continue, `/clear`, `/handoff`, subagent, `/compact`, with Continue as the first choice.

What it lacks, and what mstack adds: it never classifies the task for you, never proposes a concrete step list, and has no editable confirmation step. mstack turns the map into a per-task pipeline that the user confirms as a checklist.

One tension to resolve: Matt rejects structured question UIs *for grilling* because "Structured pickers push the model towards multiple-choice questions with pre-baked answers" (`.out-of-scope/native-question-tool.md:9`). That objection targets open interview questions, not plan confirmation. A checkbox list of proposed steps fits the initiator; grilling itself stays open-ended.

## `.out-of-scope/` (rejected ideas, kept as data)

Nine files, each one rejected concept with its reason and prior issue numbers, so repeat requests close by pointer.

| File | Rejected | mstack stance |
|---|---|---|
| `frozen-misc-skills.md` | Maintaining `misc/` | Agree: delete instead of freezing |
| `harness-name-collisions.md` | Renaming to dodge built-ins | Disagree: mstack picks non-colliding names (`review-diff`, `mstack-release-check`) |
| `lazy-load-writing-for-agents.md` | Lazy load inside `retro` | Note for [[mstack-lessons]] |
| `mainstream-issue-trackers-only.md` | Jira/Linear/ADO backends | mstack defaults to local markdown; ADO and other trackers are optional adapters in [[mstack-setup]] (Q7 in synthesis) |
| `native-question-tool.md` | Question pickers for grilling | Agree for grilling; checkboxes are fine for initiator confirmation |
| `new-skills.md` | New skill proposals | Agree: compose first |
| `question-limits.md` | Caps on grilling questions | Agree: steer in natural language |
| `setup-skill-verify-mode.md` | `--verify` mode | Neutral |
| `subagent-recursion.md` | Recursion guards in skills | Disagree: docs admit "One report reached more than 50 agents" (`docs/engineering/code-review.md:61`); keep a one-line leaf-agent guard |

mstack keeps the pattern: an `.out-of-scope/` record per rejected candidate.

## Packaging and infrastructure

- `.claude-plugin/plugin.json` lists the 27 promoted skills one by one in a `skills` array; `marketplace.json` makes the repo its own marketplace. Version is synced from `package.json` by `scripts/sync-plugin-version.mjs`.
- Install routes are exclusive: plugin (self-updating, read-only) or skills.sh (files you own). Installing both gives every skill twice.
- CI checks only frontmatter (`scripts/check-frontmatter.mjs`, strict YAML). Sync rules for README, manifest, docs pages and the router are kept by hand and drift often.
- `CLAUDE.md` (33 lines, `AGENTS.md` is a symlink to it) is all invariants: buckets, promotion wiring, "a router that lies", no em-dashes, fresh context for every subagent.
- Each promoted skill has a human docs page with a fixed template, including **It's working if** (observable tells) and **Where it fits** (chain step, run-once, periodic, standalone).

**For mstack:** keep the explicit `skills` array, a `beta/` folder outside it, and turn the hand-kept invariants into scripts (manifest parity, router parity, frontmatter parse). Drop the multi-harness install matrix.

## Evolution (CHANGELOG)

| Version | Theme | Key moves |
|---|---|---|
| 1.0.0 | Shared primitives | `ask-matt` router added; `codebase-design`, `domain-modeling`, `grilling` extracted as model-invoked primitives; `diagnose` renamed `diagnosing-bugs` |
| 1.1.0 | Planning unification | `to-prd` became `to-spec`; `to-plan` + `to-issues` merged into `to-tickets`; `code-review` two axes; `wayfinder` graduated; grilling facts vs decisions |
| 1.2.0 | Plugin and cross-harness | Native plugin; grilling asks in **rounds**; `writing-for-agents`; `wizard`, `to-questionnaire` graduated; phase-boundary tree |
| 1.3.0 | Consolidation | `implement-spec`, `pr`, `retro` graduated; `resolving-merge-conflicts` removed; `CONTEXT.md` renamed `GLOSSARY.md`; explicit Skill-tool calls |
| 1.3.1 / 1.3.2 | Bug burn-down | Router must read `SKILL.md` first; fresh-context rule everywhere; forced-mutation check in diagnosing |

Patterns: delete more than you add (skills retired once the model does the job), extract primitives then wrap them, rename toward leading words (`wayfinder`, `seam`, `tracer bullet`), and fix triggering as often as content.

## MOC: every skill in the pack

Source paths are relative to `skills/`. Invocation from frontmatter at `6f7f783`. Tier and target follow the convergence decisions in `00-SYNTHESIS.md` and `analysis/06`.

### engineering/ (promoted)

| Note | Lines | Phase | Invocation | Tier | Cluster | Converges into |
|---|---|---|---|---|---|---|
| [[mp-ask-matt]] | 97 | meta-routing | router | must | [[Cluster - Routing]] | [[mstack-start]] |
| [[mp-codebase-design]] | 114 | design | model | must | [[Cluster - Architecture]] | [[mstack-glossary]] |
| [[mp-code-review]] | 89 | review | model | must | [[Cluster - Code Review]] | [[mstack-review]] |
| [[mp-diagnosing-bugs]] | 138 | debugging | model | must | [[Cluster - Debugging]] | [[mstack-root-cause-analysis]], [[mstack-flow-bug-fix]] |
| [[mp-domain-modeling]] | 74 | design | model | must | [[Cluster - Architecture]] | [[mstack-glossary]] |
| [[mp-grill-with-docs]] | 7 | ideation | user-only | must | [[Cluster - Grilling and Intent]] | [[mstack-grill-docs]] |
| [[mp-implement]] | 17 | implementation | user-only | nice | [[Cluster - Implementation]] | [[mstack-build]] |
| [[mp-implement-spec]] | 42 | implementation | user-only | nice | [[Cluster - Implementation]] | [[mstack-build]] |
| [[mp-improve-codebase-architecture]] | 71 | design | user-only | nice | [[Cluster - Architecture]] | [[mstack-glossary]] (closest; periodic scan has no own command) |
| [[mp-prototype]] | 26 | design | model | must | [[Cluster - Prototype]] | [[mstack-proof-of-concept]] |
| [[mp-pr]] | 170 | shipping-ops | model | must | [[Cluster - PR and Commit]] | [[mstack-commit]] |
| [[mp-research]] | 12 | spec-planning | model | nice | [[Cluster - Research]] | [[mstack-check-docs]] |
| [[mp-retro]] | 44 | learning-retro | user-only | must | [[Cluster - Retro]] | [[mstack-lessons]] |
| [[mp-setup-matt-pocock-skills]] | 120 | meta-routing | user-only | nice | none | [[mstack-setup]] |
| [[mp-tdd]] | 38 | testing-verification | model | must | [[Cluster - TDD]] | [[mstack-test-first]] |
| [[mp-to-spec]] | 75 | spec-planning | user-only | must | [[Cluster - Spec]] | [[mstack-requirements]] |
| [[mp-to-tickets]] | 105 | spec-planning | user-only | must | [[Cluster - Tickets]] | [[mstack-task-list]] |
| [[mp-triage]] | 112 | spec-planning | user-only | nice | [[Cluster - Tickets]] | [[mstack-task-list]] (closest; agent-ready brief only) |
| [[mp-wayfinder]] | 128 | spec-planning | user-only | nice | [[Cluster - Tickets]] | [[mstack-decision-map]] |
| [[mp-wizard]] | 44 | shipping-ops | model | nice | none | [[mstack-release-check]] (closest; credential stages need human review) |

### productivity/ (promoted)

| Note | Lines | Phase | Invocation | Tier | Cluster | Converges into |
|---|---|---|---|---|---|---|
| [[mp-grilling]] | 30 | ideation | model | must | [[Cluster - Grilling and Intent]] | [[mstack-deep-dive]] |
| [[mp-grill-me]] | 7 | ideation | user-only | must | [[Cluster - Grilling and Intent]] | [[mstack-deep-dive]] (alias; "grill me" handle in [[mstack-always-on]]) |
| [[mp-handoff]] | 16 | learning-retro | user-only | nice | [[Cluster - Handoff and Resume]] | [[mstack-handoff]] |
| [[mp-teach]] | 140 | learning-retro | user-only | drop | [[Cluster - Teach]] | [[Dropped]] |
| [[mp-to-questionnaire]] | 54 | spec-planning | user-only | nice | [[Cluster - Grilling and Intent]] | [[mstack-deep-dive]] (closest; exit option for decisions owned by someone else) |
| [[mp-wait-what]] | 7 | writing | user-only | nice | [[Cluster - Writing]] | [[mstack-humanize]] (closest) |
| [[mp-writing-for-agents]] | 81 | writing | model | nice | [[Cluster - Writing]] | [[mstack-write-for-ai]] |

### in-progress/ (beta, not shipped)

| Note | Lines | Phase | Invocation | Tier | Cluster | Converges into |
|---|---|---|---|---|---|---|
| [[mp-chief-of-staff]] | 55 | meta-routing | user-only | drop | none | [[Dropped]] (keep "dated, commit-pinned claims" idea for [[Gaps]] G3 memory) |
| [[mp-claude-handoff]] | 18 | learning-retro | user-only | drop | [[Cluster - Handoff and Resume]] | [[mstack-handoff]] (as a `--bg` option) |
| [[mp-loop-me]] | 32 | ideation | user-only | drop | [[Cluster - Grilling and Intent]] | [[Dropped]] |
| [[mp-setup-ts-deep-modules]] | 102 | domain-specific | user-only | drop | [[Cluster - Architecture]] | [[Dropped]] |
| [[mp-software-factory]] | 98 | meta-routing | user-only | drop | none | [[Dropped]] |
| [[mp-writing-beats]] | 67 | writing | user-only | drop | [[Cluster - Writing]] | [[Dropped]] |
| [[mp-writing-fragments]] | 79 | writing | user-only | drop | [[Cluster - Writing]] | [[Dropped]] |
| [[mp-writing-shape]] | 79 | writing | user-only | drop | [[Cluster - Writing]] | [[Dropped]] |

### misc/ (frozen, not shipped)

| Note | Lines | Phase | Invocation | Tier | Cluster | Converges into |
|---|---|---|---|---|---|---|
| [[mp-git-guardrails-claude-code]] | 95 | meta-routing | model | nice | none | [[mstack-setup]] (closest; optional hook, edits settings.json, human review) |
| [[mp-migrate-to-shoehorn]] | 118 | domain-specific | model | drop | none | [[Dropped]] |
| [[mp-scaffold-exercises]] | 106 | domain-specific | model | drop | none | [[Dropped]] |
| [[mp-setup-pre-commit]] | 91 | domain-specific | model | drop | none | [[Dropped]] |

Counts: 39 skills; 27 promoted (11 model-invoked, 16 user-only); 14 MUST, 13 NICE, 12 DROP by the tiers above.

## What mstack takes from this pack (summary)

- **Steal:** the invocation test and composition rule; explicit `Call the Skill tool` phrasing; primitive plus thin alias; SCOPE bar and `.out-of-scope/`; the main-flow map and phase-boundary tree as the seed of [[mstack-start]]; fresh context for every subagent; "It's working if" tells.
- **Fix while merging:** review must see committed work (or the working tree); `implement` should close tickets; reinforce the grilling confirmation gate for weaker models.
- **Drop:** newsletter funnel, multi-harness install matrix, em-dash ban as a hard rule, frozen `misc/` bucket, the no-recursion-guard and no-rename stances.

## Licence

MIT. "Copyright (c) 2026 Matt Pocock" (`LICENSE:3`). mstack must carry this notice in `THIRD_PARTY_NOTICES.md` and record `6f7f783` in `UPSTREAM.md`. Notes in this vault quote at most two lines per excerpt.

## Related

- Other packs: [[_pstack]], [[_Addy Osmani]]
- Convergence: [[Gaps]], [[Dropped]], [[Delegated to Built-ins]]
- Planner design: [[mstack-start]], [[mstack-always-on]]
- Clusters this pack leads: [[Cluster - Grilling and Intent]], [[Cluster - Spec]], [[Cluster - Tickets]], [[Cluster - Architecture]], [[Cluster - Prototype]], [[Cluster - Debugging]], [[Cluster - Routing]]
