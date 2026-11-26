---
type: mstack-target
name: mstack-start
layer: L1            # spans L0-L3: an L0 line triggers it, it reads L3 flows, its steps call L1 skills and offer L2 commands
status: design-in-progress
invocation: router   # L0 rule in CLAUDE.md + model-invocable skill + typed `/start`
aliases: [initiator, start, /start]
sources: ["[[ps-poteto-mode]]", "[[ps-poteto-help]]", "[[mp-ask-matt]]", "[[ao-using-agent-skills]]", "[[ps-figure-it-out]]", "[[ps-automate-me]]"]
cluster: "[[Cluster - Routing]]"
flows: ["[[mstack-flow-feature]]", "[[mstack-flow-bug-fix]]", "[[mstack-flow-hillclimb]]", "[[mstack-flow-autonomous-run]]", "[[mstack-flow-pause-safely]]", "[[mstack-flow-multi-phase-plan]]", "[[mstack-flow-visual-parity]]"]
tags: [mstack, layer/L1, status/design-in-progress, router]
updated: 26/11/2026
---

# start

> The planner every task goes through. It classifies the task (kind, sub-type, size, risk), builds a step pipeline from a flow template, shows you the plan, and runs it once you approve or edit it.

**Status: design in progress.** Decided so far (26/11/2026):

| Decision | Choice |
|---|---|
| Name | `start` (skill `start`, typed `/start`; `/mstack:start` when installed as a plugin) |
| Confirmation style | **B**: show the plan as a checklist, then one question: Run as planned / Edit steps / Different flow / No pipeline. Toggles only appear on "Edit steps" |
| Activation | **Rules only for now**: one L0 rule in `CLAUDE.md` + a model-invocable `start` skill. No hook; revisit only if evals show it under-fires |
| Router | `start` is the only router; it replaces the separate `/mstack` router idea |
| Persistence | Plan file in the repo (draft `.mstack/plan.md`) mirrored into the built-in task list. Skills only, no external tools |

## Purpose

This is the main reason mstack exists. The three packs have good skills, but you have to remember to reach for them. The initiator moves that job to the agent:

1. **Every non-trivial chat or task goes through a pipeline.** You never have to remember a skill name.
2. **The path depends on the kind of work.** A flaky test, a crash with a stack trace and a performance regression are all "bug fixes", but they need different first steps. A one-file feature and a multi-session feature need different amounts of planning.
3. **The plan is dynamic and yours.** Claude proposes. You confirm or edit with checkboxes: "Here is what I planned. Add or remove any step?"
4. **Edits can stick.** If you keep changing a flow the same way, that change can be saved as a repo or user override.

None of the three packs does this. pstack comes closest: [[ps-poteto-mode]] matches a task to a playbook and copies its steps into the todo list. But you cannot edit the list before it runs, it has no sub-paths per bug type, and it only runs when you type `/poteto-mode`.

## Fires on / stays quiet on

| Fires on | Stays quiet on ("no pipeline", one line, then proceed) |
|---|---|
| Any request that will change code, config, infra or docs beyond a trivial edit | A plain question ("what does X do?") answered by reading (or route to [[mstack-source-check]] if it needs research) |
| A pasted error, failing test, diff or issue | A one-line, obvious edit the user fully specified |
| "new task", or a task that changes kind mid-chat (re-plan) | Chit-chat, or a follow-up step inside a pipeline already confirmed |
| Typed `/mstack` (explicit), with or without a task | A step already being executed by a confirmed pipeline |

The size threshold matters. pstack's own guide warns against ceremony on small work: "Save `/poteto-mode` for work that needs rigor" (`PS/docs/guide/01-setup.md:52`). A one-line edit gets "no pipeline", not a checklist.

## How it would work (draft lifecycle)

1. **Gate.** Trivial? Say "No pipeline: <reason>" in one line and proceed. Otherwise continue.
2. **Gather facts first.** Read what is cheap to read: git status, the pasted trace, the files named, an existing spec, ticket file or plan file. Never ask what you can find out (L0 rule in [[mstack-always-on]]).
3. **Classify.** Kind → sub-type → size → risk flags. Show the result in one line with a confidence, so you can correct it: `bug · regression · small · touches auth (confidence: medium)`.
4. **Pick a flow template.** Read the matching `mstack-flow-*` file (see the taxonomy below). Precedence: repo override (`.mstack/flows/`) > user override (`~/.claude/mstack/flows/`) > mstack default. If no flow fits, fall back to the [[mstack-figure-it-out]] pattern: design a custom step list from first principles.
5. **Instantiate.** Fill each template step with task specifics (which test, which seam, which command). Defaults ticked, optional extras unticked. InCorp_SG gates are added automatically and **locked** (shown, not removable without an explicit override).
6. **Confirm (style B).** Print the pipeline as a checklist (mock below), then ask one question: Run as planned / Edit steps / Different flow / No pipeline. "Edit steps" opens the toggle round; the other answers need one click.
7. **Record.** Write the confirmed checklist to a markdown plan file in the repo (draft location `.mstack/plan.md`; see Open question 7) and mirror it into Claude Code's built-in session task list while running. Each finished step is ticked in the plan file. Resume = read the plan file + git state ([[Gaps]] G7).
8. **Execute.** Run steps in order. Each step calls an L1 skill, follows an L3 principle or reference, or tells you to type an L2 command (see Open question 6). Subagent briefs start with the [[mstack-ref-worker]] line.
9. **Re-plan at boundaries.** If the facts change the class (the "bug" is really a missing feature, or the fix needs a migration), stop and propose a pipeline diff as checkboxes again. Between phases, use Matt's phase-boundary order: continue → `/clear` → [[mstack-handoff]] → subagent → `/compact` ([[mp-ask-matt]]).
10. **Close.** Reply in the flow's Reply contract. If you edited the pipeline, offer once: "Save this as the default for <kind> in this repo?" Repeated edits are input to [[mstack-retro]].

## Checkbox proposal (mock)

```text
Task:  "CSV export throws on empty rows"
Class: bug · crash with stack trace · small · no InCorp_SG flags (confidence: high)
Flow:  mstack-flow-bug-fix (variant: crash)

[x] 1. Reproduce: one red-capable command, already run          (mstack-diagnose, phase 1)
[x] 2. Failing test at the agreed seam, fails for the right reason (mstack-tdd, Prove-It)
[x] 3. 3-5 ranked hypotheses, instrument, find the first wrong decision (mstack-diagnose)
[x] 4. Fix the root cause; commit the failing test before the fix
[x] 5. Prove it on the real artefact (run the export)            (L0: prove it works)
[x] 6. Review the diff: Standards, Spec, Correctness             (mstack-review-diff)
[ ] 7. Blast radius on callers of the export module              (/mstack:blast-radius)  optional
[x] 8. Commit message and PR body                                (mstack-commit-and-pr)
[ ] 9. Retro: turn the lesson into a check                       (/mstack:retro)  optional
[locked] Pause before pushing to a shared branch                 (L0 pause list)

```

Then one native question (single-select):

```text
How do you want to proceed?
  ( ) Run as planned (Recommended)
  ( ) Edit steps          → toggle round below
  ( ) Different flow      → pick another flow / re-classify
  ( ) No pipeline         → just do it
  ( ) Other: free text    → e.g. "drop 6, add 'load test with 100k rows' after 5"
```

**Edit-steps round.** Claude Code's question tool allows at most 4 questions × 4 options, with no pre-ticked boxes. So the edit round asks one multi-select question per phase (Define / Build / Prove / Ship), listing only that phase's **toggleable** steps (max 4) and phrased as a delta ("Change any of these?") so you tick only what you want to flip. Locked steps are shown in the plan but never offered. "Other" adds a custom step. If a phase has more than 4 toggleable steps, fall back to the free-text edit for that phase.

**Why the native tool is fine here.** Matt rejected pickers for *grilling*: "Structured pickers push the model towards multiple-choice questions with pre-baked answers" (`MP/.out-of-scope/native-question-tool.md:9`). Approving or editing a step list is a different job, so the objection does not carry over. Grilling inside a step still asks in plain text. In hosts or subagents without the tool, `start` falls back to the markdown checklist plus a free-text reply.

## Classification taxonomy (draft)

### Bug fix: sub-paths

None of the packs splits bugs by type. [[mp-diagnosing-bugs]] has one loop and [[ps-playbook-bug-fix]] one playbook. These variants of [[mstack-flow-bug-fix]] are new design ([[Gaps]], initiator section).

| Sub-type | Signal | Path changes vs the default bug-fix flow |
|---|---|---|
| Crash / exception | Stack trace, error message | Default: repro loop → failing test → root cause → fix → review |
| Wrong output / logic | "returns X, should be Y" | Expected value from the requirement, not the code; [[mstack-tdd]] Prove-It first |
| Regression | "worked before", known-good ref | Add `git bisect` step; [[ps-why]]-style history read; failing test pinned to the bad commit |
| Flaky / intermittent | Passes on retry, timing | Goal is a higher repro rate, not a clean repro; non-repro tree (timing, environment, state, random) from [[ao-debugging-and-error-recovery]]; no fix before the rate is up |
| Performance regression | "got slow", numbers | [[mstack-measure]] baseline first; [[mstack-diagnose]] perf branch; optional [[mstack-flow-hillclimb]] |
| UI / visual | Screenshot, "looks wrong" | Screenshot evidence before and after; optional [[mstack-flow-visual-parity]] |
| Security | Vuln report, auth bypass | [[mstack-ref-security]]; built-in `security-review` ([[Delegated to Built-ins]]); **locked human review** |
| Production incident | Prod down, customers affected | Gap G1: mitigate or roll back first (human gate), then diagnose, then postmortem → [[mstack-retro]] |
| Config / environment / infra | Works locally, fails in env | Gap G2 (IaC); **locked human review** for live firewall/network rules and production credentials |

### Feature: by size

| Size | Signal | Pipeline (default ticks) |
|---|---|---|
| S | 1-2 files, obvious approach | Restate goal → [[mstack-tdd]] → [[mstack-review-diff]] → [[mstack-commit-and-pr]]. No spec or tickets (pstack: skip the plan "When the change is one or two files with an obvious approach") |
| M | One session, a few decisions open | [[mstack-grilling]] → optional [[mstack-prototype]] → [[mstack-implement]] (one-ticket mode) → [[mstack-review-diff]] → [[mstack-commit-and-pr]] |
| L | Multi-session | [[mstack-grill-docs]] → [[mstack-spec]] → [[mstack-tickets]] → [[mstack-implement]] (whole-spec mode) → [[mstack-review-diff]] → [[mstack-ship]] → [[mstack-retro]]. Template: [[mstack-flow-feature]] + [[mstack-flow-multi-phase-plan]] |
| XL / foggy | Can't state the destination yet | [[mstack-wayfinder]] first, then L |
| + design fork | Two valid shapes | Insert [[mstack-prototype]] or [[mstack-arena]] before implement |
| + unattended | "run overnight" | [[mstack-flow-autonomous-run]]: exit predicate first, never relaxed |

### Other kinds

| Kind | Flow today | Notes |
|---|---|---|
| Performance work with a target | [[mstack-flow-hillclimb]] | [[mstack-measure]] vets every number |
| Refactor | none (parked in [[mstack-principle-subtract-first]]) | Candidate `mstack-flow-refactor` from [[ps-playbook-refactoring]]: pin behaviour first |
| Investigate / understand | none (parked in [[mstack-source-check]]) | Read-only; no PR |
| Review someone's change | [[mstack-review-diff]] | Optional [[mstack-blast-radius]], [[mstack-interrogate]] |
| Docs / writing | none | [[mstack-writing-for-agents]] or [[mstack-unslop]] |
| Dependency upgrade | none (G4) | Candidate flow in [[Gaps]] |
| Release | [[mstack-ship]] | PDPA gate step |
| Stop / resume | [[mstack-flow-pause-safely]], [[mstack-handoff]], [[mstack-recall]] | |

## Flow template format (draft)

Flows stay plain L3 files, because a user-only skill cannot call another user-only skill (`MP/.agents/invocation.md:8`). One possible shape:

```yaml
flow: bug-fix
owns: "the task"                 # pstack "You own X." line
applies_to: {kind: bug}
variants: [crash, logic, regression, flaky, perf, visual, security, incident, config]
steps:
  - id: repro
    title: "Reproduce with one red-capable command"
    uses: mstack-diagnose
    default: on
  - id: bisect
    title: "Bisect to the bad commit"
    default: off
    on_for: [regression]
  - id: blast
    title: "Blast radius on callers"
    uses: /mstack:blast-radius
    default: off
  - id: pause-push
    title: "Pause before pushing to a shared branch"
    locked: true                 # InCorp_SG / L0 pause list
reply: [broken, root_cause, fix, failing_then_passing_output]
```

## Built from (prior art)

| Source | What the initiator takes | What it leaves |
|---|---|---|
| [[ps-poteto-mode]] | Task-type → playbook routing; copy steps into the todo list; "new task" re-routes; "First message → restate the user's goal and the smallest change that meets it, then proceed." (`PS/skills/poteto-mode/SKILL.md:19`) | Cursor sticky mode, model slugs; principle index goes to [[mstack-always-on]] |
| [[ps-poteto-help]] | Read before quoting: "Read the file you route to before you quote it" (`PS/skills/poteto-help/SKILL.md:13`); a done check that "can pass or fail" (`references/prompting.md`) | "For a help question, don't start the work" (`:9`) survives only as the `/mstack <question>` help mode |
| [[mp-ask-matt]] | Main flow + on-ramps as the seed flow catalogue; phase-boundary tree; "Before stating what a skill does ... read that skill's SKILL.md" (`MP/skills/engineering/ask-matt/SKILL.md:11`) | Hand-maintained prose map (replace with flow files + a parity check) |
| [[ao-using-agent-skills]] | Decision tree as the classification seed; refusal to double-route: "That creates two routers for the same task" (`AO/docs/getting-started.md:47`) | 16-step lifecycle (over-process); core behaviours go to L0 |
| [[ps-figure-it-out]] | Fallback when no flow fits: frame a falsifiable done predicate, set rigor, design the phase list. "Rigor is gates and artifacts, not 'try harder'." (`PS/skills/figure-it-out/SKILL.md:40`) | Its full auditable run stays in [[mstack-figure-it-out]] |
| [[ps-automate-me]] | Idea: learn the pipelines you keep choosing and propose them as defaults | Transcript mining (**PDPA flag**: chat history may hold customer personal data) |

## Design constraints from the research

| Constraint | Evidence | Consequence |
|---|---|---|
| User-only skills are invisible to the model | `analysis/06` §5.1 | To run on every task it needs an L0 line plus a model-invocable entry, not just `/mstack` |
| A user-only skill cannot call another | `MP/.agents/invocation.md:8` | Flows are plain files; L2 steps are offered, not invoked (Open question 6) |
| Two routers compete | `AO/docs/getting-started.md:47` | The initiator **is** the router. No separate help router, no SessionStart hook |
| Fire rates drift by CLI version | `AO/evals/README.md:122` | Needs its own fires / stays-quiet eval pair on 2.1.332 |
| Built-in plan mode and skills share the list | `analysis/06` §5.2 | Name must not collide (`plan`, `review`, `ship`) |

## Activation options

| Option | Runs every task? | Cost | Verdict (draft) |
|---|---|---|---|
| A. L0 line + model-invocable `start` skill | Mostly (needs eval) | ~30 tokens L0 + ~60 tokens description | **Chosen (26/11/2026)** |
| B. `UserPromptSubmit` hook injecting "classify and propose a pipeline" | Always | 0 context; hook config | Deferred: only if evals show A under-fires. **Settings change: human review (InCorp_SG)** |
| C. User-only `/mstack` only | Only when you remember | 0 | Fails the "every task" goal; keep as explicit entry |
| D. SessionStart router injection | Yes | ~2,500 tokens every session | Rejected: two routers |

## Risks

- **Checkbox fatigue.** Mitigate: "go" accepts defaults; small tasks get 3-4 steps; repo overrides remember your edits.
- **Misclassification.** Mitigate: the class line is shown and editable; re-plan when evidence changes it.
- **Token cost.** The initiator body stays small; flow files load lazily, one per task.
- **Over-ceremony.** The trivial gate, and the S-size path, must be strict.

## Open questions

Numbered locally; mirrored in [[Open Questions]] (Q17 onward).

1. **Name.** Decided 26/11/2026: `start`.
2. **Trivial threshold.** What counts as "no pipeline"? Lines changed, files touched, or "you fully specified it"?
3. **Checkbox mechanism.** Decided 26/11/2026: style B (plan + one question; toggles only on "Edit steps"); markdown fallback where the tool is unavailable.
4. **Locked steps.** Should InCorp_SG gates (production credentials, API keys, live firewall rules, PDPA) be un-tickable? Lean: yes, shown as locked with the reason.
5. **Flow storage and precedence.** Repo `.mstack/flows/` vs user `~/.claude/mstack/flows/` vs plugin default. Committed or local?
6. **L2 steps.** The model cannot invoke user-only skills. Options: (a) step says "type `/mstack:spec`"; (b) flows read the L2 skill body as a file and follow it; (c) make some L2 commands model-invocable. Each has a cost.
7. **Persistence.** Decided 26/11/2026: mstack is skills-only, no gotodo; default is local markdown, trackers are optional adapters. Still open: exact plan-file location (`.mstack/plan.md` vs `.scratch/<feature>/plan.md`) and whether it is committed.
8. **Re-plan behaviour.** Propose a diff as checkboxes every time, or only when a step is added or removed?
9. **Execution model.** Main context for small flows, subagent per step (with [[mstack-ref-worker]]) for large ones?
10. **Bug sub-types and feature sizes.** Confirm the two tables above, or cut them down.
11. **Learning from edits.** Offer "save as override" after one edit, or after the same edit twice ([[ps-principle-encode-lessons-in-structure]] style)?
12. **Is it an 11th L1 skill?** Yes, implied by the rules-only activation choice (26/11/2026). Still to measure: whether its description competes with the other 10 L1 skills.

## Related

- Cluster: [[Cluster - Routing]]
- Flows: [[mstack-flow-feature]], [[mstack-flow-bug-fix]], [[mstack-flow-hillclimb]], [[mstack-flow-autonomous-run]], [[mstack-flow-pause-safely]], [[mstack-flow-multi-phase-plan]], [[mstack-flow-visual-parity]]
- Layers: [[mstack-always-on]] (L0 trigger line), [[mstack-ref-worker]], [[mstack-ref-orchestration]]
- Context: [[Activation]], [[Layers]], [[Gaps]], [[Convergence Map]]
