---
type: mstack-target
name: mstack-start
layer: L1            # spans L0-L3: an L0 line triggers it, its steps call L1 skills and read L2 skill bodies
status: built-v0.2
invocation: router   # L0 rule in CLAUDE.md + model-invocable skill + typed `/mstack:start`
aliases: [initiator, planner, start, /start]
sources: ["[[ps-poteto-mode]]", "[[ps-poteto-help]]", "[[mp-ask-matt]]", "[[ao-using-agent-skills]]", "[[ps-figure-it-out]]", "[[ps-automate-me]]"]
cluster: "[[Cluster - Routing]]"
tags: [mstack, layer/L1, status/built, router]
updated: 27/11/2026
---

# start

> The planner every task goes through. It takes a quick look at the task, builds the shortest pipeline that gets it done and proves it from a menu of skills, shows you the plan, and runs it with evidence at every step once you approve or edit it.

*Origin: pstack's poteto-mode and figure-it-out, Matt Pocock's ask-matt, Addy Osmani's using-agent-skills.*

Built in `skills/start/`: `SKILL.md` (the procedure) and `STEPS.md` (the step menu).

## Decisions

| Decision | Choice | Date |
|---|---|---|
| Name | `start` | 26/11/2026 |
| Confirmation | Print the plan, then one question: Run as planned / Edit steps / No pipeline. Edit steps opens one multi-select of `Add:` / `Drop:` options | 26/11/2026, simplified 27/11/2026 |
| Activation | Rules only: an L0 line in `CLAUDE.md` plus the model-invocable skill. No hook unless evals show under-firing | 26/11/2026 |
| Skip the pipeline | Plain questions, and one-line edits the user fully specified where nothing else references the change | 26/11/2026 |
| Locked steps | Safety steps (push, deploy, prod data, external sends, secrets, firewall, harness config, PDPA) are added automatically and cannot be dropped | 26/11/2026 |
| **Dynamic pipelines** | **No preset flows.** `start` composes each plan from the step menu; every step needs a reason from this task's facts | 27/11/2026 |
| Learning | Edits are logged to `.mstack/notes.md`; after the same edit twice, `start` asks once to make it a `default <kind>` line | 27/11/2026 |
| Skill names | Plain words, each note naming its origin (see [[#Names]]) | 27/11/2026 |

## Why dynamic, not templated

v0.1.0 shipped 19 preset flows (eight bug types, four feature sizes, and so on). They were retired the next day:

- **Every task is different.** A hotfix that changes one constant needs an impact check, a couple of questions, the change and a test run. It does not need a spec, tickets, a stress test and a security review because a template for "bug" lists them.
- **Templates limit the model.** The model already knows what a regression or a flaky test needs. A menu of steps with a "when it earns a place" line each lets it compose from that knowledge instead of picking the nearest box.
- **Planning stays cheap.** `start` looks only at the prompt, `git status`, named files, one search and the notes file. Deeper work (docs, tracing, measuring) becomes a step in the plan rather than part of planning.

The retired flows ([[mstack-flow-bug-fix]], [[mstack-flow-feature]] and the rest, now in `Retired/`) remain useful as reference for the discipline each skill should carry.

## Lifecycle

1. **Gate**: answer plain questions; do fully specified one-liners with a `No pipeline` line; offer Resume / Start fresh when a plan is running.
2. **Look**: the quick look above.
3. **Compose**: start from the core (the change and `verify`), add a step only with a task-specific why, size each step (`deep-dive quick` vs `full`), order it understand → decide → do → check → finish, apply notes defaults, pick 2-4 suggested extras, insert locked steps.
4. **Confirm**: print the plan and ask.
5. **Record**: `.mstack/plan.md`, mirrored into the session task list; edits logged to `.mstack/notes.md`.
6. **Execute**: each step to an evidence gate. Small needs found on the way are added with a one-line why; anything that changes what ships goes to re-plan.
7. **Re-plan**: when the task turns out to be something else, or a gate fails twice on one premise.
8. **Close**: what changed and each gate's evidence; archive the plan; offer a notes default after a repeated edit.

## Example plan

```text
Task:  Raise the document intake limit from 10 to 25
Kind:  config · size: small · risk: low · locked: none

1. impact-check     Find every read of MAX_DOCS (API, UI, queue, tests)
                    why: shared constant, 6 hits · gate: each hit listed with a verdict
2. deep-dive quick  Per-user or global limit? Does the UI message change?
                    why: 2 unknowns only you can answer · gate: you confirm the answers
3. build            Change MAX_DOCS and the validation message
4. verify           Run the intake tests and upload 25 files locally

Suggested: test-first (no test covers the limit) · review (touches validation) · commit
```

## Names

| Step | Formerly | Note |
|---|---|---|
| `deep-dive` | grilling | [[mstack-deep-dive]] |
| `root-cause-analysis` | diagnose | [[mstack-root-cause-analysis]] |
| `impact-check` | blast-radius | [[mstack-impact-check]] |
| `test-first` | tdd | [[mstack-test-first]] |
| `build` | implement | [[mstack-build]] |
| `review` | review-diff | [[mstack-review]] |
| `stress-test` | interrogate | [[mstack-stress-test]] |
| `commit` | commit-and-pr | [[mstack-commit]] |
| `requirements` | spec | [[mstack-requirements]] |
| `task-list` | tickets | [[mstack-task-list]] |
| `decision-map` | wayfinder | [[mstack-decision-map]] |
| `check-docs` | source-check | [[mstack-check-docs]] |
| `kpi` | measure | [[mstack-kpi]] |
| `proof-of-concept` | prototype | [[mstack-proof-of-concept]] |
| `compare-options` | arena | [[mstack-compare-options]] |
| `herd` | swarm | [[mstack-herd]] |
| `release-check` | ship | [[mstack-release-check]] |
| `lessons` | retro | [[mstack-lessons]] |
| `glossary` | domain-model | [[mstack-glossary]] |
| `quality-bar` | constraints | [[mstack-quality-bar]] |
| `humanize` | unslop | [[mstack-humanize]] |
| `write-for-ai` | writing-for-agents | [[mstack-write-for-ai]] |
| `catch-up` | recall | [[mstack-catch-up]] |
| `improve-prompt` | sharpen | [[mstack-improve-prompt]] |
| `handoff`, `setup` | unchanged | [[mstack-handoff]], [[mstack-setup]] |

## Built from (prior art)

| Source | What `start` takes | What it leaves |
|---|---|---|
| [[ps-poteto-mode]] | Copy steps into the todo list; "new task" re-routes; restate the goal and the smallest change that meets it | Playbook matching (replaced by composing from the menu) |
| [[ps-figure-it-out]] | Design a custom step list with a checkable done predicate: "Rigor is gates and artifacts, not 'try harder'." (`PS/skills/figure-it-out/SKILL.md:40`) | Its long auditable run format |
| [[mp-ask-matt]] | Read a skill's SKILL.md before stating what it does | Hand-maintained skill map |
| [[ao-using-agent-skills]] | One router only: "That creates two routers for the same task" (`AO/docs/getting-started.md:47`) | 16-step lifecycle |
| [[ps-poteto-help]] | A done check that can pass or fail | Help-question mode |
| [[ps-automate-me]] | Learn the pipelines you keep choosing | Transcript mining (**PDPA flag**: chat history may hold customer personal data); `start` learns only from its own notes file |

## Risks

- **Checkbox fatigue**: one click runs the plan; small tasks get 3-4 steps.
- **Under-planning**: the model may leave out a step that matters. The suggested extras show the closest calls, and mid-task additions catch what the quick look missed.
- **Firing rate**: the trigger evals pass 27/27 with only the Skill tool allowed. That is still unmeasured with full tools.

## Related

- Cluster: [[Cluster - Routing]]
- Layers: [[mstack-always-on]] (L0 trigger line), [[mstack-ref-worker]], [[mstack-ref-orchestration]]
- Context: [[Activation]], [[Layers]], [[Gaps]], [[Convergence Map]], [[Dropped]]
