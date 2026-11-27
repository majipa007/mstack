---
type: pack-overview
author: Lauren Tan
pack: pstack
name: pstack (cursor/plugins, poteto's agent style)
source_path: pstack/
upstream_commit: b1fbf4b
upstream_version: 0.15.48
licence: MIT
skill_count: 59
principle_count: 24
playbook_count: 22
agent_count: 2
model_invoked_count: 1
user_only_count: 58
tags: [pack-overview, pack/pstack, moc]
updated: 26/11/2026
---

# pstack: Lauren Tan (poteto)

> The **execution-and-proof** pack. One user-only front door (`/poteto-mode`) routes every task to a tiny playbook, delegates to subagents that obey a shared `worker.md` contract, and demands runtime evidence for every claim. It deliberately has no planning or spec phase.

Upstream: `cursor/plugins` @ `b1fbf4b` (25/11/2026), folder `pstack/`, plugin version `0.15.48`. Read-only sparse clone; nothing in it was run. Main research input: `research/pstack/00-pack-philosophy-infra.md`, decisions from `research/00-SYNTHESIS.md` and `research/analysis/06-completeness-critique.md`.

## Philosophy

- **Depth before speed.** "throughput without quality is not a goal i aspire to. if you want to go fast, go deep first." (`README.md:5`)
- **Parallelism is the payoff of rigour.** "**pstack gives you fearless parallelism.**" Trust one agent end to end, then fan out (`README.md:9`).
- **Multi-model by design.** Review and design panels use seats from different vendors (`README.md:11`).
- **No planning skills, on purpose.** "personally, i don't believe in planning. the best spec is code." (`README.md:271`). Design happens through prototypes and competing builds; a written plan comes last (`docs/guide/04-design.md`).
- **Verification is the bottleneck to remove.** Make the agent able to check its own work so the human stops being the wait (`docs/guide/06-verify-and-ship.md`).
- **Goal plus check, not ceremony.** "Give the agent a goal and a way to check it, in your own words." (`docs/guide/README.md`)
- **Encode lessons in structure.** Fix repeated mistakes with architecture, then types/lint/CI, then tests, and docs last (`docs/guide/09-make-it-yours.md`).

Phase bias: strongest at implementation, verification and shipping; "start" means understanding code (`how`, `why`, `teach`, `recall`) and designing by building (`architect`, `arena`), never spec writing.

## Shape

| Part | Count | Where | Notes |
|---|---|---|---|
| Skills | 59 | `skills/*/SKILL.md` | 35 workflow/craft skills + 24 one-rule principle leaves |
| Hub | 1 | `skills/poteto-mode/SKILL.md` (110 lines) | The router; also holds the principles index, autonomy policy, subagent defaults |
| Playbooks | 22 | `skills/poteto-mode/playbooks/*.md` | Plain files, 8-25 lines each, read by path |
| Delegate contract | 1 | `skills/poteto-mode/worker.md` (11 lines) | Read first by every spawned agent |
| Agents | 2 | `agents/*.md` | [[ps-agent-poteto-agent]], [[ps-agent-comment-sicko]] |
| Guide | 10 pages | `docs/guide/` | How to prompt and drive the pack |
| Harness adapter | 1 | `docs/harness/claude-code.md` (68 lines) | Cursor → Claude Code translation table |
| Automations | 3 dormant skills | `automations/benny/` | Cursor Automations + Slack only |
| Manifests | 2 | `plugin.json`, `.cursor-plugin/plugin.json` | Same version, `agent-plugins.org` schema + Cursor fields |
| Hooks / rules in repo | 0 | | The one always-on rule is written by `/setup-pstack` at install |

## Activation: user-only behind one front door

- 58 of 59 skills set `disable-model-invocation: true`. Only [[ps-setup-pstack]] can be picked by the model.
- So the model never chooses a pstack skill. The user types `/poteto-mode` (or a leaf such as `/interrogate`), and the hub reads other skills by path: "Bundled skills live at `../<name>/SKILL.md` from this file" (`skills/poteto-mode/SKILL.md:11`).
- Staying on: in Cursor, Option/Alt+Enter turns the hub into a sticky Custom Mode (`README.md:105`); it pairs with `/loop` for long runs (`README.md:107`).
- Cheap help: [[ps-poteto-help]] answers "which skill fits" and hands back a prompt without running it, "because a pstack run spends real tokens" (`docs/guide/README.md:26`).
- Cost of the bet: forget `/poteto-mode` and you get none of the rigour. Measured always-loaded description cost is about 70 tokens, the lowest of the three packs (`analysis/05` §3).

## poteto-mode: hub-and-playbooks routing

```mermaid
flowchart LR
  U[User types /poteto-mode + task] --> R[Restate goal + smallest change]
  R --> M{Match a playbook}
  M -->|fits| P[playbooks/title.md]
  M -->|large, unattended, or no fit| F[figure-it-out skill]
  P --> T[Copy steps into todo list]
  T --> S[Steps call skills by path: architect, arena, swarm, interrogate, unslop, benchmark-checklist]
  S --> D[Delegates: poteto-agent + worker.md first line]
  D --> V[Reply contract with evidence]
  V --> PR[Opening a PR playbook]
```

1. **Non-negotiables first.** Restate the goal and the smallest change that meets it, then proceed (`skills/poteto-mode/SKILL.md:19`).
2. **Match one of 22 playbooks** and "Copy its steps into the todolist tool first" (`skills/poteto-mode/SKILL.md:108`). No fit, or large / unattended work → [[ps-figure-it-out]].
3. **Hard-wired triggers** route to sub-skills: "Code → name the data shape first. Across a function boundary → **architect**. Fan-out → **swarm**. Bakeoff → **arena**. Contested design → **interrogate**." (`skills/poteto-mode/SKILL.md:22`)
4. **Principles index.** 24 one-liners, each with a "when it applies" clause. The leaf is read only when applied, and the reply must "name each principle that shaped a decision and the specific choice it changed" (`skills/poteto-mode/SKILL.md:15`).
5. **Autonomy policy.** "**Just do it.**" for reversible work; "**Always pause** for irreversible writes" (`skills/poteto-mode/SKILL.md:76-78`). Session overrides ("going to bed") keep it running. "No is an acceptable answer" (`:82`).
6. **Code-changing playbooks end in Opening a PR** ([[ps-playbook-opening-a-pr]]): Bug fix, Feature, Refactoring, Perf issue, Hillclimb, Visual parity, Authoring a skill and the two Autopilot playbooks reference it. Investigation, Prototype, Babysit, Shipping and the forensics / housekeeping playbooks do not.
7. **Re-routing.** Typing "new task" makes the hub re-match instead of continuing the old playbook (`docs/guide/02-poteto-mode.md`). Prompt phrases steer routing ("repro first" → Bug fix, "don't change any code yet" → Investigation, "zero behavior change" → Refactoring).

**Playbook shape** (example [[ps-playbook-bug-fix]], 15 lines): a bold ownership line ("**You own X.**"), a one-line creed, about six numbered steps, and a fixed **Reply:** contract. The weight lives in the skills the steps name.

### Relevance to mstack-start

pstack is the closest ancestor of [[mstack-start]]: it already classifies the task and seeds a step list. The differences mstack wants:

| pstack today | mstack-start (draft) |
|---|---|
| User must type `/poteto-mode` | Every task goes through the initiator (front door plus an L0 pointer in [[mstack-always-on]]) |
| 22 fixed playbooks, matched silently | Classify task type and sub-type (e.g. bug: regression vs perf vs flaky) and pick a **flow** template ([[mstack-flow-bug-fix]], [[mstack-flow-feature]], ...) |
| Steps copied verbatim into the todo list | Steps proposed as **checkboxes**; the user adds, removes or reorders before work starts |
| No planning phase | Planning steps ([[mstack-deep-dive]], [[mstack-requirements]], [[mstack-task-list]]) are optional checkboxes, asked during planning, never during execution |
| Routing pitfall: "don't enumerate skills in your prompt" | Same rule: the user edits the plan, not skill names |

Open design questions live in [[mstack-start]] and [[Gaps]].

## The worker.md contract

`skills/poteto-mode/worker.md` (11 lines) is read first by every spawned agent. It is the only standing, recursive rule file for subagents in any of the three packs.

- Recursive kickoff: every agent it starts gets `Read <path>/worker.md before anything else.` as line one (`worker.md:3`).
- Scope cap: "The bar in your kickoff is the whole bar. Add no check, gate, sign-off or review round above it." (`worker.md:4`)
- Default bar: no worse than its base and passes its own tests (`worker.md:5`).
- No questions: "Never call a tool that shows a person a question. Make any choice you can undo" (`worker.md:7`). Stops only for deploy, deleted data, force-push to a shared branch, or an outside message.
- PR format: `type(scope): subject`, body at most 40 lines with `Why / What changed / Scope / Tradeoffs / Blast Radius / Verification` (`worker.md:9-10`).

Why it exists: "The operator's rules live in skills that only load from a slash command, so they reach another agent no other way." (`skills/poteto-mode/SKILL.md:20`)

**Convergence:** MUST. Becomes [[mstack-ref-worker]], reworded for Claude Code, with the InCorp_SG stop list added (production credentials, API keys, live firewall/network rules, PDPA retention / cross-border / third-party sharing) and the "never ask" rule limited to execution, not planning. The kickoff pointer is the last line of [[mstack-always-on]].

## Agents

| Agent | Lines | Role | Tier | Converges into |
|---|---|---|---|---|
| [[ps-agent-poteto-agent]] | 10 | Delegate wrapper that force-reads the hub | drop | [[Dropped]]; idea kept in [[mstack-ref-worker]] |
| [[ps-agent-comment-sicko]] | 32 | Comment-killing reviewer (README says "read-only"; it deletes comments, never app code), spawned by [[ps-no-comments]] | drop | [[Dropped]]; keep list as optional rule in [[mstack-review]] |

## Model setup

- [[ps-setup-pstack]] writes an always-applied role → model rule (`~/.cursor/rules/pstack-models.mdc`; in Claude Code `~/.claude/rules/pstack-models.md`) with a budget preset (large / medium / small) and sparse per-role overrides.
- Defaults: Opus 5.5 for code, prose and judgment; three-vendor panels for review and design; Fable 5.2 only when named or after two failed Opus runs (`skills/poteto-mode/SKILL.md:90-94`).
- Weakness: slugs churn (three generations of `# defaults` migration), and in Claude Code non-Claude seats collapse to the session model, so panel diversity disappears.
- **Convergence:** model slugs and migrations → [[Dropped]]. "Pick effort by job" survives as a line in [[mstack-ref-orchestration]]; setup duties go to [[mstack-setup]].

## Harness adapters

- **Claude Code adapter** (`docs/harness/claude-code.md`): a mapping doc the agent reads once per session. Tables for tools (`Task` → `Agent`, `AskQuestion` → `AskUserQuestion`, todolist → `TodoWrite`), subagent fields (`readonly` → `Explore` + "do not edit files" + `git status` check; `environment: "cloud"` → worktree isolation), models, paths, and Cursor-only features.
- Running another pstack skill in Claude Code means reading its `SKILL.md`: "The `Skill` tool refuses most pstack skills." (`docs/harness/claude-code.md:12`)
- Graceful degradation is logged, not blocked: "`Skipped in Claude Code: <step>. <reason>.`, then go on to the next step. Do not stop, ask, or retry." (`docs/harness/claude-code.md:61`)
- The Claude Code install uses a **generated copy** from `harness/pstack/` at the repo root; CI fails if it is stale (`README.md:32`). That tree is not in the sparse clone and was not inspected.
- **Convergence:** mstack targets Claude Code only, so no adapter is shipped now. If it ever targets Cursor or Codex, copy the pattern: one mapping doc plus a "Skipped in <harness>" line, not forked skills. Logged in [[Gaps]].

## Automations (benny)

- Two Cursor Automations for Slack issue reports: **triage** (classify, dedupe in the tracker, post one verdict with a `[benny:*]` marker) and **reproduce** (wait for a trusted verdict, reproduce twice through the real UI, verify existing fixes, open at most one draft PR).
- Dormant by design: "they do not appear as slash skills." (`automations/benny/README.md:5`). Setup starts from `FOR_AGENTS.md`.
- Strong ideas: fail closed everywhere ("Prefer no ticket over a guessed or duplicate ticket"), coordinator-only side effects, compensating actions, marker protocol between automations, "The exact discriminating symptom must appear twice through real UI interaction."
- **PDPA flag (InCorp_SG):** these automations read Slack reports and attachments that can contain customer personal data and copy them into a tracker. Any port needs compliance review for retention, cross-border transfer and third-party sharing before use.
- **Convergence:** DROP as-is (Cursor + Slack only, work in progress, about 12 required config choices). Repro rigour ideas feed [[mstack-flow-bug-fix]] and [[mstack-root-cause-analysis]]; the ops-automation gap (incident response) is in [[Gaps]]. Per-skill notes: [[ps-setup-benny]], [[ps-triage-issue-reports]], [[ps-reproduce-and-fix-issues]].

## Guide (`docs/guide/`)

Ten pages that teach prompting habits, not just skills: the five-part prompt (goal, done check, proof, known facts, constraints), "`/how` first is cheaper than the second bug", the design escalation ladder (interrogate < architect < arena < swarm < prototype < plan), the overnight contract and four-point trust checklist before loops, principle names as steering vocabulary, and 14 pitfalls. The steering-handles idea ("You rarely need more words. You need the right name") is adopted in [[mstack-always-on]].

## Not shipped here

The hub calls tools from another plugin: `/deslop`, `control-ui` and `control-cli` from `cursor-team-kit` (`README.md:259-267`). mstack must ship equivalents or remove those steps; cleanup goes to the built-in `/simplify` ([[Delegated to Built-ins]]).

## Convergence summary

| Steal (MUST) | Where in mstack |
|---|---|
| One front door that classifies the task and seeds a step list | [[mstack-start]] |
| Tiny flows with "**You own X.**", numbered steps, **Reply:** contract | `mstack-flow-*` notes |
| Lazy principle index + "name the principle and the decision it changed" | [[mstack-always-on]] + L3 principles |
| `worker.md` delegate contract | [[mstack-ref-worker]] |
| Proof-by-run review, evidence ladder | [[mstack-stress-test]], [[mstack-impact-check]], [[mstack-review]] |
| Measured-number discipline | [[mstack-kpi]], [[mstack-flow-hillclimb]] |
| Correction → structure ladder | [[mstack-lessons]] |
| Verification as infrastructure (generate a verify skill) | [[mstack-setup]] |

| Change | Why |
|---|---|
| Not everything user-only | Disciplines that matter mid-task (diagnose, tdd, review-diff, measure) become model-invoked so rigour survives a forgotten front door (`00-SYNTHESIS.md` §7) |
| Planning is allowed | pstack has none; mstack takes spec/tickets/grilling from Matt Pocock and Osmani, gated by "plan through prototypes, plan last" |
| No vendor slugs, no Cursor features | Churn and harness lock-in |

## MOC: every pstack note

Derived from `timeout 10 find skills agents -name '*.md'` in the clone (59 skills, 22 playbooks, 2 agents = 83 source notes). Tier and target come from each note's frontmatter; the note is authoritative if they differ. Built 26/11/2026 after all 83 shard notes existed.

### Hub and routing

| Note | Lines | Tier | Converges into |
|---|---|---|---|
| [[ps-poteto-mode]] | 110 | must | [[mstack-start]], [[mstack-always-on]], [[mstack-ref-worker]], [[mstack-ref-orchestration]] |
| [[ps-poteto-help]] | 163 | nice | [[mstack-start]] |
| [[ps-figure-it-out]] | 52 | nice | [[mstack-figure-it-out]], [[mstack-start]] |
| [[ps-setup-pstack]] | 80 | drop | [[mstack-setup]], [[Dropped]] |

### Skills

| Note | Lines | What | Tier | Converges into |
|---|---|---|---|---|
| [[ps-architect]] | 11 | Two+ shapes across a function boundary, pick by tie-breakers | nice | [[mstack-glossary]], [[mstack-principle-data-shape-and-boundaries]] |
| [[ps-arena]] | 48 | Competing builds, base plus graft | must | [[mstack-compare-options]], [[mstack-glossary]] |
| [[ps-automate-me]] | 104 | Draft a personal `-mode` skill from transcripts | nice | [[mstack-start]], [[mstack-setup]] |
| [[ps-benchmark-checklist]] | 39 | Seven questions before trusting a number | must | [[mstack-kpi]], [[mstack-principle-explain-the-number]], [[mstack-flow-hillclimb]] |
| [[ps-blast-radius]] | 50 | Evidence ladder for "is this safe" | must | [[mstack-impact-check]], [[mstack-review]], [[mstack-principle-prove-it-works]] |
| [[ps-bro]] | 7 | Restate the last message in plain language | drop | [[Dropped]] |
| [[ps-correct]] | 32 | Turn a correction into enforcement, prove it | must | [[mstack-lessons]], [[mstack-principle-encode-lessons-in-structure]] |
| [[ps-create-formal-verification-skill]] | 43 | Generate a formal-verification skill | nice | [[mstack-principle-prove-it-works]] |
| [[ps-create-verification-skill]] | 44 | Generate a project verify skill | must | [[mstack-setup]], [[mstack-ref-definition-of-done]], [[mstack-principle-prove-it-works]] |
| [[ps-how]] | 21 | Explain how code works | nice | [[mstack-check-docs]] |
| [[ps-in-your-own-words]] | 7 | Restate the ask | drop | [[mstack-always-on]], [[mstack-start]] |
| [[ps-interrogate]] | 31 | Adversarial review, keep only rerun-proven findings | must | [[mstack-stress-test]], [[mstack-review]] |
| [[ps-ketchup]] | 43 | Catch the user up, list decisions waiting on them | nice | [[mstack-handoff]], [[mstack-flow-autonomous-run]] |
| [[ps-ketchup-video]] | 29 | Video catch-up | drop | [[Dropped]] |
| [[ps-maintain-formal-verification-skill]] | 58 | Keep the formal skill honest | nice | [[mstack-principle-prove-it-works]], [[mstack-root-cause-analysis]] |
| [[ps-maintain-verification-skill]] | 39 | Keep the verify skill and feature map honest | nice | [[mstack-setup]], [[mstack-ref-orchestration]] |
| [[ps-make-bot-ui]] | 115 | Cursor bot UI | drop | [[Dropped]] |
| [[ps-no-comments]] | 24 | Spawn Comment Sicko, act on findings | drop | [[mstack-review]], [[mstack-principle-encode-lessons-in-structure]] |
| [[ps-recall]] | 35 | Search past transcripts (PDPA-flagged) | nice | [[mstack-catch-up]] |
| [[ps-reflect]] | 17 | Session lessons, six-month filter | nice | [[mstack-lessons]] |
| [[ps-reframe]] | 16 | Vocabulary and neighbouring-field reframing | nice | [[mstack-improve-prompt]], [[mstack-glossary]] |
| [[ps-sharpen]] | 16 | Four questions to sharpen an ask | nice | [[mstack-improve-prompt]], [[mstack-deep-dive]] |
| [[ps-show-me-your-work]] | 82 | Decision log for long or unattended work | nice | [[mstack-flow-autonomous-run]], [[mstack-flow-hillclimb]] |
| [[ps-statechart]] | 82 | Model behaviour as a statechart | nice | [[mstack-proof-of-concept]], [[mstack-root-cause-analysis]] |
| [[ps-swarm]] | 41 | Parallel fan-out workers | nice | [[mstack-herd]] |
| [[ps-tdd]] | 42 | Light TDD, real command over forced test | must | [[mstack-test-first]], [[mstack-flow-bug-fix]] |
| [[ps-teach]] | 21 | Explain this code with diagrams | nice | [[mstack-check-docs]], [[mstack-humanize]] |
| [[ps-technical-writing]] | 70 | Docs, PR and commit prose | nice | [[mstack-humanize]], [[mstack-commit]] |
| [[ps-typescript-best-practices]] | 31 | TS rules | drop | [[mstack-principle-data-shape-and-boundaries]] |
| [[ps-unslop]] | 40 | Remove AI-slop prose | nice | [[mstack-humanize]] |
| [[ps-why]] | 9 | Why does this code exist (history, inference labels) | nice | [[mstack-check-docs]], [[mstack-root-cause-analysis]] |

### Principles (Principles/)

| Note | Lines | Tier | Converges into |
|---|---|---|---|
| [[ps-principle-attack-the-premise]] | 15 | must | [[mstack-principle-attack-the-premise]], [[mstack-root-cause-analysis]], [[mstack-always-on]] |
| [[ps-principle-boundary-discipline]] | 11 | nice | [[mstack-principle-data-shape-and-boundaries]], [[mstack-ref-security]] |
| [[ps-principle-build-the-lever]] | 14 | must | [[mstack-ref-worker]], [[mstack-principle-prove-it-works]], [[mstack-build]] |
| [[ps-principle-encode-lessons-in-structure]] | 11 | must | [[mstack-principle-encode-lessons-in-structure]], [[mstack-lessons]], [[mstack-write-for-ai]] |
| [[ps-principle-exhaust-the-design-space]] | 9 | nice | [[mstack-compare-options]], [[mstack-proof-of-concept]], [[mstack-always-on]] |
| [[ps-principle-experience-first]] | 19 | nice | [[mstack-requirements]], [[mstack-proof-of-concept]] |
| [[ps-principle-explain-the-number]] | 14 | must | [[mstack-principle-explain-the-number]], [[mstack-kpi]], [[mstack-flow-hillclimb]] |
| [[ps-principle-fix-root-causes]] | 14 | must | [[mstack-principle-fix-root-causes]], [[mstack-root-cause-analysis]], [[mstack-always-on]] |
| [[ps-principle-foundational-thinking]] | 13 | nice | [[mstack-principle-data-shape-and-boundaries]], [[mstack-principle-separate-before-serializing]], [[mstack-principle-sequence-verifiable-units]] |
| [[ps-principle-guard-the-context-window]] | 12 | nice | [[mstack-ref-orchestration]], [[mstack-handoff]] |
| [[ps-principle-laziness-protocol]] | 10 | nice | [[mstack-principle-subtract-first]], [[mstack-always-on]] |
| [[ps-principle-make-operations-idempotent]] | 15 | nice | [[mstack-ref-idempotency]] |
| [[ps-principle-migrate-callers-then-delete-legacy-apis]] | 14 | nice | [[mstack-principle-subtract-first]], [[mstack-task-list]] |
| [[ps-principle-minimize-reader-load]] | 15 | must | [[mstack-principle-minimize-reader-load]], [[mstack-review]] |
| [[ps-principle-model-the-domain]] | 15 | must | [[mstack-principle-data-shape-and-boundaries]], [[mstack-glossary]] |
| [[ps-principle-never-block-on-the-human]] | 15 | nice | [[mstack-always-on]], [[mstack-ref-worker]], [[mstack-flow-autonomous-run]] |
| [[ps-principle-outcome-oriented-execution]] | 21 | nice | [[mstack-principle-sequence-verifiable-units]], [[mstack-flow-multi-phase-plan]] |
| [[ps-principle-prove-it-works]] | 11 | must | [[mstack-principle-prove-it-works]], [[mstack-always-on]], [[mstack-ref-definition-of-done]] |
| [[ps-principle-redesign-from-first-principles]] | 16 | nice | [[mstack-glossary]] |
| [[ps-principle-separate-before-serializing-shared-state]] | 11 | must | [[mstack-principle-separate-before-serializing]], [[mstack-ref-orchestration]], [[mstack-herd]] |
| [[ps-principle-sequence-verifiable-units]] | 13 | must | [[mstack-principle-sequence-verifiable-units]], [[mstack-build]], [[mstack-commit]] |
| [[ps-principle-subtract-before-you-add]] | 18 | must | [[mstack-principle-subtract-first]], [[mstack-always-on]] |
| [[ps-principle-test-behavior-not-implementation]] | 16 | must | [[mstack-principle-test-behavior]], [[mstack-test-first]], [[mstack-always-on]] |
| [[ps-principle-type-system-discipline]] | 15 | nice | [[mstack-principle-data-shape-and-boundaries]] |

### Playbooks (Playbooks/)

| Note | Lines | Owns | Tier | Converges into |
|---|---|---|---|---|
| [[ps-playbook-authoring-a-skill]] | 12 | the skill's voice | nice | [[mstack-write-for-ai]] |
| [[ps-playbook-autonomous-run]] | 13 | the exit condition | nice | [[mstack-flow-autonomous-run]] |
| [[ps-playbook-autopilot-full]] | 25 | the verdicts, never the PRs | drop | [[Dropped]] |
| [[ps-playbook-autopilot-stack]] | 8 | per-PR verdicts, no merge | drop | [[Dropped]] |
| [[ps-playbook-babysit]] | 10 | the merge frontier | nice | [[mstack-release-check]] |
| [[ps-playbook-bug-fix]] | 15 | the task | must | [[mstack-flow-bug-fix]], [[mstack-root-cause-analysis]] |
| [[ps-playbook-eval]] | 25 | the experiment design | nice | [[mstack-compare-options]] |
| [[ps-playbook-feature]] | 21 | the design | must | [[mstack-flow-feature]], [[mstack-build]] |
| [[ps-playbook-hillclimb]] | 21 | the metric and experiment integrity | must | [[mstack-flow-hillclimb]], [[mstack-kpi]] |
| [[ps-playbook-investigation]] | 14 | the answer | nice | [[mstack-start]], [[Gaps]] |
| [[ps-playbook-multi-phase-plan]] | 11 | the plan, not the code | nice | [[mstack-flow-multi-phase-plan]], [[mstack-task-list]] |
| [[ps-playbook-opening-a-pr]] | 9 | terminal step of the code-changing playbooks | must | [[mstack-commit]] |
| [[ps-playbook-pause-safely]] | 10 | a clean stop | nice | [[mstack-flow-pause-safely]], [[mstack-handoff]] |
| [[ps-playbook-perf-issue]] | 25 | the measurement story | nice | [[mstack-kpi]] |
| [[ps-playbook-prototype]] | 14 | the design decision, not the code | must | [[mstack-proof-of-concept]] |
| [[ps-playbook-refactoring]] | 16 | the contract | nice | [[mstack-principle-subtract-first]], [[mstack-principle-minimize-reader-load]], [[Gaps]] |
| [[ps-playbook-runtime-forensics]] | 11 | the diagnosis | nice | [[mstack-root-cause-analysis]] |
| [[ps-playbook-session-pickup]] | 11 | the resume point | nice | [[mstack-catch-up]] |
| [[ps-playbook-shipping]] | 12 | what lands | nice | [[mstack-release-check]] |
| [[ps-playbook-trace-forensics]] | 14 | the diagnosis from the artifact | nice | [[mstack-root-cause-analysis]], [[mstack-kpi]] |
| [[ps-playbook-visual-parity]] | 11 | pixel-exact equivalence | nice | [[mstack-flow-visual-parity]] |
| [[ps-playbook-worktree-cleanup]] | 12 | disk reclaim | drop | [[Dropped]] |

### Agents

| Note | Lines | Tier | Converges into |
|---|---|---|---|
| [[ps-agent-poteto-agent]] | 10 | drop | [[Dropped]], [[mstack-ref-worker]] |
| [[ps-agent-comment-sicko]] | 32 | drop | [[Dropped]], [[mstack-review]] |

### Live view (optional, needs the Dataview plugin)

```dataview
TABLE type, tier, phase, converges_into AS "Converges into"
FROM "Sources/pstack"
WHERE pack = "pstack" AND type != "pack-overview"
SORT type ASC, file.name ASC
```

## Licence

MIT. Copyright (c) 2026 Lauren Tan (`LICENSE`). This vault quotes only short excerpts with file paths; no skill bodies are copied.

## Related

- Other packs: [[_Matt Pocock]], [[_Addy Osmani]]
- Convergence: [[Convergence Map]], [[Cluster - Routing]], [[Cluster - Implementation]], [[Cluster - Definition of Done]], [[Cluster - Code Review]], [[Cluster - Performance]], [[Cluster - Retro]]
- Cross-pack routers: [[mp-ask-matt]] (Matt's user-only map), [[ao-using-agent-skills]] (Osmani's meta-skill)
- mstack: [[mstack-start]], [[mstack-always-on]], [[mstack-ref-worker]], [[mstack-ref-orchestration]], [[Dropped]], [[Delegated to Built-ins]], [[Gaps]]
