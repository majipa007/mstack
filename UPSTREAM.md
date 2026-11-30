# Upstream

mstack was converged from these commits. All were reviewed on 26/11/2026; the ports below were taken from the same commits on 27/11/2026.

| Pack | Repo | Path | Pinned commit |
|---|---|---|---|
| Matt Pocock | https://github.com/mattpocock/skills | repo root | `6f7f783` |
| pstack (Lauren Tan) | https://github.com/cursor/plugins | pstack plugin folder | `b1fbf4b` |
| Addy Osmani | https://github.com/addyosmani/agent-skills | repo root | `e997ac5` |

## Ported skills

These skills are close ports of an upstream skill. Every change from the upstream text is listed, so an upstream update can be re-applied by hand.

| mstack skill | Upstream file | Changes from upstream |
|---|---|---|
| `root-cause-analysis` | Matt Pocock `skills/engineering/diagnosing-bugs/` (SKILL.md, scripts/hitl-loop.template.sh) | Name, title and description (dropped the "reports something broken" trigger so `start` plans first; added origin). Link to the HITL script names this skill's folder. Added one rule after Phase 5 from pstack's `principle-attack-the-premise`: two failed fixes on one premise means test the premise |
| `test-first` | Matt Pocock `skills/engineering/tdd/` (SKILL.md, tests.md, mocking.md) | Name, title and description. The pointer to Matt's `codebase-design` skill (not in mstack) now says to settle the interface with the user first. `code-review` reference renamed to `review` |
| `review` | Matt Pocock `skills/engineering/code-review/SKILL.md` | Name and description. The tracker line (Matt's `/setup-matt-pocock-skills`) now says to use the repo's tracker CLI. Default fixed point inside a `start` pipeline is the plan's `base:` commit. Uncommitted work is diffed against the working tree. The plan file is a spec source |
| `commit` | Addy Osmani `skills/git-workflow-and-versioning/SKILL.md` (commit sections) + Matt Pocock `skills/engineering/pr/` (SKILL.md, CREDITS.md) | Osmani's atomic commits, message format, separate concerns, sizing, pre-commit hygiene (JS-specific commands made generic; stage only touched files) and change summary, copied. Branching, worktrees, releases and versioning left out (they belong to `release-check`). Matt's PR body copied whole with headings shifted one level; title uses Osmani's `<type>: <description>`. Added: repo conventions override the defaults, and push or PR only after the user's yes |
| `help` | Not ported. New, after pstack `poteto-help` and Matt `ask-matt` | |
| `start` | Not ported. New, after pstack `poteto-mode` and `figure-it-out`, Matt `ask-matt`, Osmani `using-agent-skills` | |

### Change logs for the other ports (27/11/2026)

Ported by one agent per batch and checked against upstream by a second, independent agent that fixed what it found. `user-only` skills carry `disable-model-invocation: true`; `start` reads their files when it runs them as steps.

#### `deep-dive` (user-only since 30/11/2026)

Upstream: `skills/productivity/grilling/SKILL.md`

- Frontmatter name: grilling -> deep-dive
- Description: kept upstream's text and added the triggers 'asks for a "deep dive"' and the example '("grill me")'. Appended 'Origin: Matt Pocock's grilling.' The whole value is double-quoted so the YAML is valid (221 characters).
- Added the H1 '# Deep dive' (upstream has no H1)
- Did not copy agents/openai.yaml (Codex-only)

#### `check-docs` (user-only since 30/11/2026)

Upstream: `skills/source-driven-development/SKILL.md`

- Frontmatter name: source-driven-development -> check-docs
- Description (now a double-quoted YAML string): 'you want' reworded to 'the user wants'; dropped the broad trigger 'Use when building with any framework or library where correctness matters'; added the trigger phrases "check the docs" and "check-docs"; appended 'Origin: Addy Osmani's source-driven-development.' (318 chars)
- H1: 'Source-Driven Development' -> 'Check docs'
- Retrieval Safety: 'follow the `security-and-hardening` skill' -> 'follow the Claude Code built-in `security-review`'
- Verification lead-in: 'After implementing with source-driven development:' -> 'After implementing with check-docs:'

#### `proof-of-concept` (user-only since 30/11/2026)

Upstream: `mattpocock_skills/skills/engineering/prototype/SKILL.md`, `mattpocock_skills/skills/engineering/prototype/UI.md`, `mattpocock_skills/skills/engineering/prototype/LOGIC.md`

- Frontmatter name: prototype -> proof-of-concept.
- Description: upstream's '..., or explore what a UI should look like.' -> '..., explore what a UI should look like, or asks for a prototype or a proof of concept. Origin: Matt Pocock's prototype.', now in double quotes (256 characters). No broad triggers added and no disable-model-invocation (invoke=model).
- H1 '# Prototype' -> '# Proof of concept'.
- Rule 6 (Capture it when done): added 'Posting to an issue on a remote tracker sends it outside the machine: show the exact comment first and wait for the user's explicit yes.'
- UI.md and LOGIC.md are byte-identical to upstream. Their relative links to SKILL.md, UI.md and LOGIC.md resolve inside the skill folder.
- agents/openai.yaml was not copied.

#### `compare-options` (user-only)

Upstream: `pstack/skills/arena/SKILL.md`

- Frontmatter name: arena -> compare-options (disable-model-invocation: true kept)
- Description: '/arena' -> '/mstack:compare-options', 'compare options' trigger added, 'arena this' and 'throw it in the arena' kept, 'Origin: pstack's arena.' appended
- H1: 'Arena' -> 'Compare options'
- Phase A step 3: the runner list no longer comes from ~/.cursor/rules/pstack-models.mdc. Upstream's default slugs are mapped to Claude Code: model fable at effort high, model opus at effort high, and the parent model (omit model, spawn general-purpose) for the Gemini seat. 'Task tool rejects a slug' -> 'Agent tool rejects a model', with 'nearest valid model'. Removed the auto/inherit-parent entry clause and the Cursor slug-family prefix rules
- Phase A step 3: 'Pick each subagent's reasoning level per the Subagents section of the **poteto-mode** skill' -> 'Runners keep their listed effort level.'
- Phase A step 4: fallback path /tmp/arena-<slug>/ -> /tmp/compare-options-<slug>/; dropped the pointer to the separate-before-serializing-shared-state principle skill
- Phase B: 'with `run_in_background: true`' -> ', in the background,'
- Phase C: removed the pstack-models.mdc cross-judge pool, the default slugs, the auto/inherit-parent and unknown-parent clauses, and the slug fallbacks. It now reads: spawn one readonly judge on a model from a vendor other than the parent's; Fable counts as Claude; the Agent tool offers only Claude models, so with a Claude parent skip the judge and say so
- Phase D: 'per the Laziness Protocol' -> ': bias to deletion and the smallest change that solves the problem'
- Phase E: 'per the **redesign-from-first-principles** principle skill' -> 'redesigning as if it had been part of the base from the start'
- Phase F: 'per the **prove-it-works** principle skill' -> 'by checking the real thing directly: run it, read the actual value, inspect the diff. Proxies such as self-reports or "it compiles" do not count.'; 'the arena missed' -> 'the compare-options run missed'

#### `glossary` (user-only since 30/11/2026)

Upstream: `skills/engineering/domain-modeling/SKILL.md`, `skills/engineering/domain-modeling/GLOSSARY-FORMAT.md`, `skills/engineering/domain-modeling/ADR-FORMAT.md`

- Frontmatter name: domain-modeling -> glossary
- Description: added '(glossary)' after "a project's domain model" and the trigger 'asking to update the glossary'; kept the upstream triggers (codebase terminology, GLOSSARY.md, ADR); appended 'Origin: Matt Pocock's domain-modeling.'; the value is double-quoted for valid YAML (232 chars)
- H1: 'Domain Modeling' -> 'Glossary'
- SKILL.md body otherwise unchanged
- GLOSSARY-FORMAT.md and ADR-FORMAT.md copied byte-identical
- agents/openai.yaml not copied

#### `requirements` (user-only)

Upstream: `skills/engineering/to-spec/SKILL.md`

- Frontmatter name: to-spec -> requirements. Kept disable-model-invocation: true.
- Description: 'into a spec' -> 'into a spec of the requirements'. Added 'Use when the user types /mstack:requirements or asks to write up the requirements or a spec.' Appended 'Origin: Matt Pocock's to-spec.' (double-quoted as upstream, 293 characters)
- Added the H1 '# Requirements' (upstream has no H1)
- Tracker line: removed 'and triage label vocabulary' (triage is not in mstack). '/setup-matt-pocock-skills' -> '/mstack:setup', with the added note '(the `setup` skill records it)'
- Step 3: appended 'Publishing to a remote tracker (GitHub, Linear, …) sends the spec outside the machine: show the exact title, body and label first and wait for the user's explicit yes.'
- Did not copy agents/openai.yaml (Codex-only)

#### `task-list` (user-only)

Upstream: `skills/engineering/to-tickets/SKILL.md`

- Frontmatter name: to-tickets -> task-list. Kept disable-model-invocation: true.
- Description: 'into a set of tracer-bullet tickets' -> 'into a task list of tracer-bullet tickets'. Added 'Use when the user types /mstack:task-list or asks for a task list or tickets.' Appended 'Origin: Matt Pocock's to-tickets.' The whole value is double-quoted so the YAML is valid (365 characters).
- H1 '# To Tickets' -> '# Task list'
- Tracker line: removed 'and triage label vocabulary' (triage is not in mstack). '/setup-matt-pocock-skills' -> '/mstack:setup', with the added note '(the `setup` skill records it)'
- Step 5 intro: 'the tracker `/setup-matt-pocock-skills` configured' -> 'the tracker `/mstack:setup` configured'
- Step 5 real-tracker bullet: appended 'Publishing sends the tickets outside the machine: show the exact title, body and labels of every issue first and wait for the user's explicit yes.'
- Did not copy agents/openai.yaml (Codex-only)

#### `decision-map` (user-only)

Upstream: `mattpocock_skills/skills/engineering/wayfinder/SKILL.md`

- Frontmatter name: wayfinder -> decision-map.
- Description: the upstream text plus 'Use when the user types /mstack:decision-map or asks for a decision map or wayfinding. Origin: Matt Pocock's wayfinder.', now in double quotes (317 characters). disable-model-invocation: true kept.
- Added an H1 '# Decision map' (upstream has no H1).
- 'Wayfinder is **planning** by default' -> 'Decision map is **planning** by default'.
- Tracker line: 'The issue tracker should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.' -> '... provided to you (the `setup` skill records it). If not, tell the user to run `/mstack:setup`.'
- Local-markdown default: added '(its "Wayfinding operations" section is in `${CLAUDE_SKILL_DIR}/../setup/issue-tracker-local.md`)'.
- Added one paragraph after the tracker line: on a remote tracker (GitHub, GitLab, ...), creating, editing, commenting on, assigning or closing an issue sends it outside the machine, so show the exact titles, bodies, labels and comments first and wait for the user's explicit yes.
- Ticket Types, Research: Skill tool 'research' -> 'mstack:check-docs'.
- Ticket Types, Prototype: Skill tool 'prototype' -> 'mstack:proof-of-concept'.
- Ticket Types, Grilling; Chart step 1; Work step 3: Skill tool 'grilling' and 'domain-modeling' -> 'mstack:deep-dive' and 'mstack:glossary'.
- Chart step 5: research subagent Skill 'research' -> 'mstack:check-docs'. Added: 'A push leaves the machine and subagents cannot ask the user: once they return, show the exact push commands (and any remote ticket edits) and wait for the user's explicit yes before pushing.'
- Kept unchanged: the `wayfinder:map` and `wayfinder:<type>` labels, the ticket type names and the rest of the body. agents/openai.yaml was not copied.

#### `build` (user-only)

Upstream: `mattpocock_skills/skills/engineering/implement/SKILL.md`

- Frontmatter name: implement -> build.
- Description: the upstream text plus 'Use when the user types /mstack:build or asks to build or implement a spec or tickets. Origin: Matt Pocock's implement.' (180 characters, quoted). disable-model-invocation: true kept.
- Added an H1 '# Build' (upstream has no H1).
- Skill tool 'tdd' -> 'mstack:test-first'.
- Skill tool 'code-review' -> 'mstack:review'.
- implement-spec was not folded in. agents/openai.yaml was not copied.

#### `herd` (user-only)

Upstream: `pstack/skills/swarm/SKILL.md`

- Frontmatter name: swarm -> herd (disable-model-invocation: true kept)
- Description: '/swarm' -> '/mstack:herd', added trigger 'herd this' (kept 'swarm this'), appended 'Origin: pstack's swarm.' (185 chars)
- H1: 'Swarm' -> 'Herd'
- Phase A step 1: 'the swarm must return' -> 'the herd must return'
- Phase A step 3: removed the Cursor model rule (`swarm workers` line in ~/.cursor/rules/pstack-models.mdc), the `claude-opus-5-5-high-fast` default, the auto/inherit-parent wording and the slug fallback chain. It now reads: pass the user's named model as the Agent tool's `model`, otherwise omit `model` to run on the parent model, and if the Agent tool rejects a model, omit it and say so. 'For a model race, name each arm's model up front.' is kept verbatim
- Phase A step 3: the pointer to poteto-mode's Subagents section is replaced by the inlined rule 'Match each subagent's model to the job: the parent model for the hardest or subtlest work, a cheaper one for routine work.'
- Phase B: Cursor Task params (`subagent_type: generalPurpose`, `environment: "cloud"`) -> 'with the Agent tool, `subagent_type: general-purpose`, `isolation: "worktree"`'. `run_in_background: true` is kept. The model is 'left unset to run on the parent model' instead of 'left unset for auto or inherit-parent'
- Phase B: 'Use `environment: "local"` only when the worker needs access to something on the user's computer.' -> 'Leave `isolation` unset only when the worker needs the current working tree as it is, such as uncommitted changes.'
- Phase B: 'When a worker must start from a non-default pushed branch, pass `cloud_base_branch`.' -> 'When a worker must start from a non-default branch, name that branch in its brief.'

#### `kpi` (user-only since 30/11/2026)

Upstream: `pstack/skills/benchmark-checklist/SKILL.md`

- Frontmatter name: benchmark-checklist -> kpi
- Removed `disable-model-invocation: true` (the batch marks kpi invoke=model)
- Description: added the explicit user triggers 'kpi', 'measure this' and 'benchmark this'. Kept upstream's 'when you run a benchmark or report a speedup or regression you measured'. Appended 'Origin: pstack's benchmark-checklist.' (325 chars)
- H1: 'Benchmark checklist' -> 'KPI'
- Other perf material: 'Vet the **Perf issue** playbook's baseline before the playbook plans from it, and every number after that.' -> 'Vet a perf investigation's baseline before you plan from it, and every number after that.'
- Other perf material: 'Vet the **Hillclimb** playbook's harness before it is frozen.' -> 'Vet a hillclimb harness before it is frozen.' The rest of the sentence is verbatim

#### `impact-check` (user-only)

Upstream: `pstack/skills/blast-radius/SKILL.md`

- Frontmatter name: blast-radius -> impact-check (disable-model-invocation: true kept)
- Description: upstream text kept, 'impact check' added as the first trigger phrase, 'Origin: pstack's blast-radius.' appended
- H1: 'Blast radius' -> 'Impact check'
- Dropped the paragraph 'Companion to `how` and `why`. ...' because the how and why skills are not in mstack
- Step 6: 'run it as an `arena`' -> 'run it as a `compare-options` (read and follow `${CLAUDE_SKILL_DIR}/../compare-options/SKILL.md`)'
- Hand-back: '`unslop`' -> '`humanize` (read and follow `${CLAUDE_SKILL_DIR}/../humanize/SKILL.md`)'

#### `stress-test` (user-only)

Upstream: `pstack/skills/interrogate/SKILL.md`

- Frontmatter name: interrogate -> stress-test (disable-model-invocation: true kept)
- Description: '"stress test"' added as the first trigger phrase, the rest of upstream's text unchanged and in order, 'Origin: pstack's interrogate.' appended
- H1: 'Interrogate' -> 'Stress test'
- Frame: 'State the intent with the **in-your-own-words** skill' -> 'State the intent by restating in your own words what you think the user's goals are and what problem they're trying to solve' (that skill's one sentence, inlined)
- Fan out: '**arena** skill' -> '**compare-options** skill (read `${CLAUDE_SKILL_DIR}/../compare-options/SKILL.md`)'
- Fan out: dropped the change 'Read the `interrogate reviewers` line in place of `arena runners`.' (pstack-models.mdc does not exist in mstack, and the defaults were the same), so 'four changes' -> 'three changes'
- Fan out: subagent type `generalPurpose` -> `general-purpose`
- 'arena task and rationale' -> 'compare-options task and rationale'; 'arena Phase F' -> 'compare-options Phase F'; 'arena Phases C, D, and E' -> 'compare-options Phases C, D, and E'

#### `release-check` (user-only)

Upstream: `skills/shipping-and-launch/SKILL.md`, `skills/shipping-and-launch/references/shared/definition-of-done.md`, `skills/shipping-and-launch/references/shared/security-checklist.md`, `skills/shipping-and-launch/references/shared/performance-checklist.md`, `skills/shipping-and-launch/references/shared/accessibility-checklist.md`

- SKILL.md frontmatter name: shipping-and-launch -> release-check
- SKILL.md description (now a double-quoted YAML string): added the trigger phrase "release check" ('Use when you need a "release check", a pre-launch checklist, ...'); appended 'Origin: Addy Osmani's shipping-and-launch.' (333 chars)
- SKILL.md frontmatter: added disable-model-invocation: true
- SKILL.md H1: 'Shipping and Launch' -> 'Release check'
- SKILL.md Overview: added the rule-6 paragraph 'Before any deploy, push, feature-flag change or rollback, show the user exactly what will run and where, and wait for an explicit yes.'
- SKILL.md Pre-Launch Checklist > Security: added '- [ ] Any personal-data retention, cross-border transfer or third-party sharing flagged for PDPA compliance review before release'
- SKILL.md See Also: removed the bullet 'For the alerting rules and SLO-tied thresholds, see `observability-and-instrumentation`' (not in mstack)
- Copied the 4 linked files to references/shared/ at the same relative paths; links unchanged. Upstream's unlinked observability-checklist.md not copied
- definition-of-done.md: '`planning-and-task-breakdown`, `incremental-implementation`, and `shipping-and-launch`' -> '`task-list`, `build`, and `release-check`'
- definition-of-done.md: '`code-review-and-quality` (the five-axis review) and `code-simplification`' -> '`review` (the two-axis review) and the built-in `simplify`'
- definition-of-done.md: '(see `documentation-and-adrs`)' -> '(see `glossary`)'
- definition-of-done.md: '(see `security-and-hardening`)' -> '(see the built-in `security-review`)'
- definition-of-done.md: removed '(see `observability-and-instrumentation`)' from the observability item; item kept
- definition-of-done.md: '(see `shipping-and-launch`)' -> '(see `release-check`)' and '`shipping-and-launch` adds the deploy-specific gates' -> '`release-check` adds the deploy-specific gates'
- security-checklist.md: 'Use alongside the `security-and-hardening` skill.' -> 'Use alongside the Claude Code built-in `security-review`.'
- performance-checklist.md: 'Use alongside the `performance-optimization` skill.' -> 'Use alongside the `kpi` skill.'
- performance-checklist.md Caching Strategies: removed the sentence 'The decision material (which layer, which invalidation strategy, what never to cache) lives in the `performance-optimization` skill.' (kpi has no caching decision material); kept 'This section covers the read/write patterns and the checklist.'
- accessibility-checklist.md: removed 'Use `frontend-ui-engineering` while building interfaces and `accessibility-engineering` when auditing and remediating them.' (not in mstack)

#### `lessons` (user-only)

Upstream: `mattpocock_skills/skills/engineering/retro/SKILL.md`

- Frontmatter name: retro -> lessons (disable-model-invocation: true kept)
- Description: the upstream sentence 'Conduct a retrospective on a coding session' is kept, followed by a short summary (suggests improvements to the agent's environment: navigation, automated checks, coding standards, CLAUDE.md, tool economy). Added triggers /mstack:lessons, "lessons", "retro" and "retrospective", ending with 'Origin: Matt Pocock's retro.' (316 chars)
- Added the H1 '# Lessons' (upstream has no H1)
- Step 1: 'Call the Skill tool with `writing-for-agents`' -> 'Read `${CLAUDE_SKILL_DIR}/../write-for-ai/SKILL.md`' for the writing style guide
- Category 'Global AGENTS.md' -> 'Global CLAUDE.md / AGENTS.md'. Its 'Use when' line now reads 'the CLAUDE.md or AGENTS.md file' (Claude Code loads CLAUDE.md)
- Reference > Files: the `writing-for-agents` skill -> the `write-for-ai` skill
- agents/openai.yaml not copied

#### `humanize` (user-only)

Upstream: `cursor_plugins/pstack/skills/unslop/SKILL.md`

- Frontmatter name: unslop -> humanize
- Frontmatter description: kept upstream 'Cut AI tells from any writing.', added 'Use when the user types /mstack:humanize or asks to humanize, unslop or deslop a text. Origin: pstack's unslop.', and wrapped the whole value in double quotes (142 characters)
- H1 title: 'Unslop' -> 'Humanize'
- Everything else is verbatim upstream: disable-model-invocation: true, the intro line, the 'Rule numbers are stable ids that other skills cite' line, and all 29 rules with the same numbers and gaps. There are no supporting files.

#### `write-for-ai` (user-only since 30/11/2026)

Upstream: `skills/productivity/writing-for-agents/SKILL.md`, `skills/productivity/writing-for-agents/SKILL-MECHANICS.md`

- Frontmatter name: writing-for-agents -> write-for-ai
- Description: 'Writing documents for agents (write for AI). Use when the user says "write for AI" or asks for guidance on writing a skill, AGENTS.md or CLAUDE.md. Origin: Matt Pocock's writing-for-agents.' The upstream task triggers 'Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md' were narrowed to explicit requests so start plans first; added the plain-name trigger and the origin; double-quoted for valid YAML (189 chars)
- Added the H1 '# Write for AI' (upstream has no H1)
- Added one sentence after the SKILL-MECHANICS pointer: 'When the document is a `CLAUDE.md` or `AGENTS.md`, it is harness config: show the diff and wait for the user's explicit yes before saving it.' (matches start's Locked steps for harness config)
- SKILL-MECHANICS.md: self-reference [`writing-for-agents`](SKILL.md) -> [`write-for-ai`](SKILL.md); otherwise byte-identical
- Rest of the SKILL.md body unchanged
- agents/openai.yaml not copied

#### `handoff` (user-only)

Upstream: `skills/productivity/handoff/SKILL.md`

- Description: appended 'Origin: Matt Pocock's handoff.'; the value is double-quoted for valid YAML (117 chars); the upstream wording already contains 'handoff'
- Added the H1 '# Handoff' (upstream has no H1)
- name, argument-hint and disable-model-invocation: true kept as in upstream
- Body unchanged
- agents/openai.yaml not copied

#### `setup` (user-only)

Upstream: `mattpocock_skills/skills/engineering/setup-matt-pocock-skills/SKILL.md`, `mattpocock_skills/skills/engineering/setup-matt-pocock-skills/domain.md`, `mattpocock_skills/skills/engineering/setup-matt-pocock-skills/issue-tracker-local.md`, `mattpocock_skills/skills/engineering/setup-matt-pocock-skills/issue-tracker-github.md`, `mattpocock_skills/skills/engineering/setup-matt-pocock-skills/issue-tracker-gitlab.md`, `cursor_plugins/pstack/skills/setup-pstack/SKILL.md (reference only, nothing taken)`

- SKILL.md frontmatter name: setup-matt-pocock-skills -> setup (disable-model-invocation: true kept)
- SKILL.md description: now configures the repo for mstack (always-on rule in CLAUDE.md, issue tracker, domain doc layout, verify command) and drops 'triage label vocabulary'. 'engineering skills' -> 'mstack skills'. Added triggers /mstack:setup, "set up mstack" and "setup", ending with 'Origin: Matt Pocock's setup-matt-pocock-skills.' (336 chars)
- SKILL.md H1: 'Setup Matt Pocock's Skills' -> 'Setup'
- SKILL.md intro: 'engineering skills' -> 'mstack skills'. Dropped the 'Triage labels' item. Added 'Always-on rule' (the ## mstack block in CLAUDE.md) and 'Verify command' (recorded in .mstack/notes.md). The issue-tracker default changed from GitHub to local markdown
- SKILL.md Explore: the git remote bullet asks 'GitHub or GitLab repo'. The CLAUDE.md/AGENTS.md bullet also looks for an existing '## mstack' section and asks whether ~/.claude/CLAUDE.md already holds the ## mstack block
- SKILL.md Explore: the 'docs/agents/' bullet also checks .mstack/notes.md for prior output
- SKILL.md Explore: dropped the 'Is the triage skill installed?' bullet. Added a bullet to find the repo's test/check commands (package.json scripts, Makefile, pyproject.toml or other build config, CI workflow steps)
- SKILL.md Step 2 skip rule: dropped 'Section B when triage isn't installed'; kept 'Section C when there's no monorepo'
- SKILL.md Section A explainer: skill names `to-tickets`, `triage`, `to-spec` -> `task-list`, `requirements`, `decision-map` (triage dropped; decision-map added because its wayfinding operations live in the tracker file)
- SKILL.md Section A default posture: was 'designed for GitHub; propose GitHub/GitLab from the remote'. Now proposes local markdown and offers GitHub/GitLab as the alternative when a remote points there. Options reordered with Local markdown first
- SKILL.md Section A: dropped the sentence about the 'PRs as a request surface' flag (only triage read it)
- SKILL.md Section B 'Triage label vocabulary' replaced by 'Section B: Verify command': propose the found test/check command, ask only if there are several or none, and record it as a 'verify: <command>' line in .mstack/notes.md (read by start), updating an existing line in place
- SKILL.md added 'Section D: Always-on rule': offer to add the ## mstack block from ${CLAUDE_SKILL_DIR}/../../rules/claude-md-block.md to the repo CLAUDE.md (recommended yes). Skip it if ~/.claude/CLAUDE.md already holds the block. The global file is offered under the same show-diff-and-wait rule
- SKILL.md Step 3 draft list: added the ## mstack block and the verify: line; dropped docs/agents/triage-labels.md
- SKILL.md Step 4 file pick: if only AGENTS.md exists, edit it and tell the user Claude Code loads it only through a CLAUDE.md that imports it (@AGENTS.md), and offer to create that file. 'Never create AGENTS.md when CLAUDE.md exists (or vice versa)' no longer has 'or vice versa'
- SKILL.md Step 4: added the locked step. CLAUDE.md/AGENTS.md is harness config, so show the exact diff and wait for an explicit yes before saving. Never edit ~/.claude/CLAUDE.md without showing its diff and getting a yes
- SKILL.md Step 4: 'update in place' covers an existing ## mstack block as well as ## Agent skills
- SKILL.md Step 4 block template: removed the '### Triage labels' sub-block and the paragraph that conditioned it
- SKILL.md Step 4: removed 'create each configured label the tracker lacks (gh label create / glab label create)'
- SKILL.md Step 4 seed template list: removed triage-labels.md. Added a final step to write the verify: line to .mstack/notes.md, creating the file if needed
- SKILL.md Step 5: 'which engineering skills' -> 'which mstack skills'. The later-editing note also mentions .mstack/notes.md
- triage-labels.md not copied (mstack has no triage skill)
- agents/openai.yaml not copied
- domain.md: 'engineering skills' -> 'mstack skills'
- domain.md: 'The `/domain-modeling` skill (reached via `/grill-with-docs` and `/improve-codebase-architecture`) creates them' -> 'The `glossary` skill creates them' (the reached-via pointer was dropped: deep-dive does not call glossary in mstack, and improve-codebase-architecture is not in mstack)
- domain.md: 'note it for `/domain-modeling`' -> 'note it for `glossary`'
- issue-tracker-local.md: '(see `triage-labels.md` for the role strings)' -> '(for example `Status: ready-for-agent`)'
- issue-tracker-local.md: 'Used by `/wayfinder`' -> 'Used by `decision-map`'
- issue-tracker-github.md: 'Never file into `mattpocock/skills` (the repo these skills come from)' -> 'Never file into the repos these skills come from (mstack, `mattpocock/skills`)'
- issue-tracker-github.md: removed the 'Pull requests as a triage surface' section (flag, PR read/list/comment/label/close commands; read only by triage)
- issue-tracker-github.md: added the locked step. Every write (create, comment, label, assign, close) sends data off the machine, so show the exact command with its title/body/comment and wait for an explicit yes
- issue-tracker-github.md: 'Used by `/wayfinder`' -> 'Used by `decision-map`'
- issue-tracker-gitlab.md: removed the 'Merge requests as a triage surface' section (read only by triage)
- issue-tracker-gitlab.md: added the same off-machine write confirmation line (create, note, label, assign, close)
- issue-tracker-gitlab.md: 'Used by `/wayfinder`' -> 'Used by `decision-map`'

#### `catch-up` (user-only)

Upstream: `pstack/skills/recall/SKILL.md`

- Frontmatter name: recall -> catch-up (disable-model-invocation: true kept)
- Description: added trigger 'catch up' before the kept 'catch me up', 'recall my work on X', 'what have I been working on' and 'where did I leave off'. Appended 'Origin: pstack's recall.' (358 chars)
- H1: 'Recall' -> 'Catch up'
- Transcript location: the Cursor path `~/.cursor/projects/<slug>/agent-transcripts/<uuid>/<uuid>.jsonl` -> the Claude Code path `~/.claude/projects/<slug>/<uuid>.jsonl`. The slug rule is now 'each "/" (and any other character that is not a letter or digit) turned into "-"', with the example `-Users-you-proj` (the leading dash is kept)
- Added the sentence 'Subagent chats sit under `<uuid>/subagents/`.' so the existing skip-subagent-chats instruction works with Claude Code's layout
- 'Every line is one chat message.' -> 'Every line is one JSON record, most of them chat messages.'
- Step 1: 'One specific prior chat to resume is the `session-pickup` playbook, not this.' -> 'One specific prior chat to resume is not this: resume that chat directly (`claude --resume`).'
- Step 1: 'Turning habits into a durable skill is `automate-me`.' -> 'Turning habits into a durable skill is a different task.'
- Step 1: 'Recall loads working context' -> 'Catch-up loads working context'
- Step 3: the poteto-mode Subagents pointer is replaced by the inlined rule 'Match each subagent's model to the job: the parent model for the hardest or subtlest work, a cheaper one for routine work.'
- Step 4: 'in agent mode because readonly strips MCP access' -> 'as a `general-purpose` subagent so it has the MCP tools'
- Output contract: the **unslop** skill -> the **humanize** skill

#### `quality-bar` (user-only)

Upstream: `skills/constraint-driven-development/SKILL.md`, `skills/constraint-driven-development/scripts/quality-gate.mjs`, `skills/constraint-driven-development/references/floor-guard.md`

- SKILL.md frontmatter name: constraint-driven-development -> quality-bar
- SKILL.md description (now a double-quoted YAML string, 572 chars): the summary was condensed. 'supplies sane default thresholds when they have no number in mind' -> 'supplies sane default thresholds'. The em-dash list became '(new suppressions, skipped or deleted tests, stripped assertions, stubs, lowered thresholds)'. Triggers reduced to 'Use when the user says "quality bar", "set up constraints" or "define our standards", or wants accessibility, web performance or coverage set up as enforced constraints'. Dropped the triggers 'no quality bar is written down', 'agent keeps silencing checks or skipping tests', 'need a threshold and don't know what number', and 'agent writes more code than anyone will read'. Appended 'Origin: Addy Osmani's constraint-driven-development.'
- SKILL.md frontmatter: added disable-model-invocation: true
- SKILL.md H1: 'Constraint-Driven Development' -> 'Quality bar'
- SKILL.md Overview: '`code-review-and-quality` gives you five axes. `test-driven-development` gives you a cycle. `security-and-hardening` gives you a threat list.' -> '`review` gives you two axes. `test-first` gives you a cycle. The built-in `security-review` gives you a threat list.'
- SKILL.md When to Use: 'You're about to run `/build auto` or any autonomous loop' -> 'You're about to run any autonomous loop'
- SKILL.md When NOT to use: '(`code-review-and-quality`) or a CI pipeline built (`ci-cd-and-automation`)' -> '(`review`) or a CI pipeline built'
- SKILL.md Step 2: 'Follow the one-question-at-a-time discipline from `interview-me`, with one change' -> 'Ask one question at a time and wait for the answer before asking the next, with one change'
- SKILL.md CONSTRAINTS.md example: 'Last reviewed: 2026-08-08 by @addy' -> 'Last reviewed: 08/08/2026 by [Reviewer Name]'
- SKILL.md CONSTRAINTS.md example Exceptions row: '@addy | 2026-11-01' -> '[Owner Name] | 01/11/2026'
- SKILL.md Step 3: after the AGENTS.md/CLAUDE.md line, added 'Show the user each file and the exact line first, and edit them only after an explicit yes.' (rule 6, harness config)
- SKILL.md Step 5 lifecycle table: column 'Command' -> 'mstack step'; `/build`, `/test`, `/review`, `/ship` -> `build`, `verify`, `review`, `release-check`
- SKILL.md See Also: removed the `interview-me` and `ci-cd-and-automation` bullets; `code-review-and-quality` -> `review`, `test-driven-development` -> `test-first`, `security-and-hardening` -> 'the built-in `security-review`', `performance-optimization` -> `kpi`
- scripts/quality-gate.mjs and references/floor-guard.md copied byte-identical at the same relative paths

#### `improve-prompt` (user-only)

Upstream: `cursor_plugins/pstack/skills/sharpen/SKILL.md`

- Frontmatter name: sharpen -> improve-prompt
- Frontmatter description: 'Use for /sharpen.' -> 'Use for /mstack:improve-prompt, or when the user asks to improve or sharpen a prompt. Origin: pstack's sharpen.' (the upstream first sentence and double quoting are kept; 168 characters)
- Added the H1 title '# Improve prompt' after the frontmatter (upstream had no H1)
- Everything else is verbatim upstream: disable-model-invocation: true, the four questions, the rewrite instruction and the rule to prototype choices or leave them to the user. There are no supporting files.

### Coexistence changes (30/11/2026)

So mstack can sit next to other skill packs (including the ones it ports from) without taking their requests:

- `deep-dive`, `check-docs`, `proof-of-concept`, `glossary`, `kpi`, `write-for-ai`, `root-cause-analysis`, `test-first`, `review` and `commit` gained `disable-model-invocation: true`. Only `start` and `help` remain model-invoked.
- `build`: "call the Skill tool with `mstack:test-first` / `mstack:review`" became "read and follow `${CLAUDE_SKILL_DIR}/../<skill>/SKILL.md`", since user-only skills cannot be called through the Skill tool.
- `decision-map`: the same change for its calls to `check-docs`, `proof-of-concept`, `deep-dive` and `glossary`; research subagents are given the skill file's path.
- `handoff`: suggested skills are named as `/mstack:<name>` with the path to each `SKILL.md`, not as Skill tool calls.
- `start`: the help reference names `mstack:help`.

## Diffing upstream later

1. Clone each repo outside this tree (`research/` holds analysis notes, not clones):

   ```sh
   mkdir -p ../mstack-upstream && cd ../mstack-upstream
   git clone https://github.com/mattpocock/skills mattpocock
   git clone https://github.com/cursor/plugins cursor-plugins
   git clone https://github.com/addyosmani/agent-skills osmani
   ```

2. List what changed since each pin:

   ```sh
   git -C mattpocock fetch && git -C mattpocock log --oneline 6f7f783..origin/HEAD
   git -C mattpocock diff --stat 6f7f783 origin/HEAD
   ```

   Repeat with `b1fbf4b` for `cursor-plugins` (add `-- <pstack folder>` to limit the diff) and `e997ac5` for `osmani`.

3. For each changed skill, find its source note under `vault/Sources/` and its cluster under `vault/Convergence/Clusters/`, then decide: adopt, adapt or ignore.
4. Update the pinned commit and review date (DD/MM/YYYY) in the table above.
