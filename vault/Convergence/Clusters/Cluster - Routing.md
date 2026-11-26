---
type: cluster
name: Routing
cluster_no: 19
members: ["[[mp-ask-matt]]", "[[ps-poteto-mode]]", "[[ps-poteto-help]]", "[[ao-using-agent-skills]]", "[[ps-setup-pstack]]", "[[mp-setup-matt-pocock-skills]]", "[[ps-agent-poteto-agent]]"]
base: "[[ps-poteto-mode]]"
target: ["[[mstack-start]]", "[[mstack-always-on]]", "[[mstack-setup]]", "[[mstack-flow-feature]]", "[[mstack-flow-bug-fix]]", "[[mstack-flow-hillclimb]]", "[[mstack-flow-autonomous-run]]", "[[mstack-flow-pause-safely]]", "[[mstack-flow-multi-phase-plan]]", "[[mstack-flow-visual-parity]]"]
tags: [cluster, cluster/routing, phase/meta-routing]
updated: 26/11/2026
---

# Cluster - Routing

> How work finds the right skills. Each pack has one router, each with a different bet: Matt a user-typed **map**, pstack a user-typed **hub that runs playbooks**, Osmani a description-fired **flowchart**. None of them makes every task go through a confirmed pipeline. That is the job of [[mstack-start]]: classify the task, propose an editable step list as checkboxes, then run it.

## Members

| Pack | Note | Approach (one line) |
|---|---|---|
| Matt Pocock | [[mp-ask-matt]] | 97 lines + `PHASE-BOUNDARIES.md`. User-only map: one main flow, on-ramps, codebase health, vocabulary layer, phase-boundary tree |
| pstack | [[ps-poteto-mode]] | 110 lines. User-only hub: non-negotiable triggers, principles index, autonomy rules, 22 playbooks; copies the matched playbook's steps into the todo list |
| pstack | [[ps-poteto-help]] | 163 lines. Help mode: answer, hand back a prompt, don't start the work |
| Addy Osmani | [[ao-using-agent-skills]] | 194 lines. Description-fired meta-skill: phase flowchart, six core behaviours, lifecycle sequence |
| pstack | [[ps-setup-pstack]] | 80 lines. Per-role model rule + offers to generate verification skills |
| Matt Pocock | [[mp-setup-matt-pocock-skills]] | 120 lines. Writes tracker, glossary and triage config into the repo |
| pstack | [[ps-agent-poteto-agent]] | 10 lines. Subagent persona that carries poteto-mode's style |

## Side by side

| Element | [[mp-ask-matt]] (map) | [[ps-poteto-mode]] (hub + playbooks) | [[ao-using-agent-skills]] (flowchart) |
|---|---|---|---|
| Invocation | User-only | User-only; sticky only via Cursor Custom Mode | Model-invoked by description; SessionStart hook deliberately unwired on Claude Code |
| Unit of routing | A path through skills ("flow") | A playbook (fixed step list) | A phase → one skill |
| Task typing | Main flow vs 3 on-ramps (triage, broken, foggy) | 22 named playbooks (Bug fix, Feature, Perf issue, Hillclimb, Refactoring ...) | Decision tree on "what is happening now" |
| Runs the work? | No, it orients | Yes: "Copy its steps into the todolist tool first" | Yes, by firing the next skill |
| Skips steps? | Branches ("multi-session build?") | Steps marked `n/a: <reason>` are kept, not dropped | "Not every task needs every skill" |
| Always-on rules | None | Non-negotiables while the mode is on | Six core behaviours |
| Phase boundaries | Five-option tree | `pause-safely`, `session-pickup` playbooks | Not covered |
| Grounding rule | "read that skill's SKILL.md" before describing it | "Read the leaf skill in full for any principle you apply" | n/a |

Quotes:

- "Before stating what a skill does or recommending a step be skipped, read that skill's SKILL.md" (`skills/engineering/ask-matt/SKILL.md:11`, Matt)
- "Match the task to a playbook ... Copy its steps into the todolist tool first." (`skills/poteto-mode/SKILL.md:108`, pstack)
- "It doesn't list skills, because a hand-written sequence tends to drop or reorder steps the playbook would keep." (`skills/poteto-help/SKILL.md:52`, pstack)
- "Not every task needs every skill. A bug fix might only need: `debugging-and-error-recovery` → `test-driven-development` → `code-review-and-quality`." (`skills/using-agent-skills/SKILL.md:165`, Osmani)
- "That creates two routers for the same task." (`docs/getting-started.md:47`, Osmani)
- "A user-invoked skill may invoke model-invoked skills, but it can never reach another user-invoked skill." (`.agents/invocation.md:8`, Matt)

## How each router informs [[mstack-start]]

| Initiator concern | Borrowed from | What it becomes |
|---|---|---|
| **Task types → flow templates** | [[ps-poteto-mode]] playbooks | Each task type maps to one flow file (`mstack-flow-*`). Flows are plain files with a "You own X" opener and a **Reply:** contract, like pstack playbooks |
| **Plan shown before running** | [[ps-poteto-mode]] "copy steps into the todolist" | The initiator copies the flow's steps into a checklist and shows it **before** step 1. pstack runs immediately; mstack asks first, because the user wants to add/remove steps |
| **Why a template, not a free list** | [[ps-poteto-help]] | Templates protect steps users tend to drop. User edits are diffs against a template, not a blank page |
| **Branching inside a type** | [[mp-ask-matt]] main flow + on-ramps | Sub-type questions pick the variant ("multi-session build?" → spec + tickets; "can every question be settled in conversation?" → prototype detour) |
| **Phase-at-a-glance classifier** | [[ao-using-agent-skills]] flowchart | First-pass classification ("something broke?", "have a spec, need tasks?", "deploying?") with a stated confidence |
| **Minimum viable pipeline** | [[ao-using-agent-skills]] line 165 | Every flow declares its core steps and its optional ones; small tasks get the short path |
| **Skipped steps stay visible** | [[ps-poteto-mode]] feature playbook (`n/a: <reason>`) | An unticked box stays in the plan with a reason, so retro can see what was skipped |
| **Phase boundaries** | [[mp-ask-matt]] `PHASE-BOUNDARIES.md` | Checkpoint rows between phases: continue / clear / handoff / subagent / compact |
| **Grounding** | [[mp-ask-matt]] line 11 | The initiator reads each step's SKILL.md (or flow file) before describing or skipping it |
| **Help mode** | [[ps-poteto-help]] | `/mstack help <question>` answers and hands back a prompt without starting work |
| **Always-on rules** | [[ao-using-agent-skills]] core behaviours + [[ps-poteto-mode]] non-negotiables | Moved to [[mstack-always-on]] (L0). The initiator does not restate them |
| **One router only** | [[ao-using-agent-skills]] (two-routers warning) | The initiator **is** the `/mstack` router. No second router, no SessionStart injection |
| **Calling user-only steps** | [[mp-ask-matt]] invariant + [[ps-poteto-mode]] read-by-path | Flows reference L2 skills by file path and the initiator follows them, the way poteto-mode reads `../<name>/SKILL.md`. Needs a live test in Claude Code |

## Draft initiator shape (for discussion with the user)

1. **Classify.** Task type + sub-type + confidence, e.g. `bug-fix / flaky, ~70%`. Below ~70%, ask one multiple-choice question instead of guessing (poteto-help's single-question rule).
2. **Instantiate.** Load the flow template for that type; apply sub-type variants; pre-tick defaults.
3. **Confirm with checkboxes.** Show the steps; the user unticks, adds, or reorders. Locked rows cannot be removed: InCorp_SG pauses (production credentials, API keys, live firewall/network rules, PDPA retention / cross-border / third-party sharing) and the Definition of Done row.
4. **Persist.** Write the confirmed checklist to a markdown plan file (draft `.mstack/plan.md`; location open) and mirror it into Claude Code's built-in session task list while running; tick each step in the plan file as it finishes. The plan file plus git state is the resume artefact for [[mstack-handoff]].
5. **Run.** Step by step; L1 skills fire natively, L2 steps are read by path. At each phase boundary, show the boundary row.
6. **Close.** [[mstack-ref-definition-of-done]], [[mstack-commit-and-pr]], then offer [[mstack-retro]]. Retro findings about the flow itself become edits to the template.

Illustrative checklist (bug-fix, flaky sub-type):

```
Task: bug-fix / flaky  (confidence ~70%)  edit, then confirm
- [x] Restate goal and smallest change
- [x] diagnose: raise repro rate until one red-capable command exists
- [x] why: regression history (commits/PRs)
- [ ] attack-the-premise check (auto-adds after 2 failed fixes)
- [x] tdd: failing repro committed before the fix
- [x] review-diff (Standards, Spec, Correctness)
- [x] commit-and-pr
- [x] LOCKED  Prove it on the real artefact + Definition of Done
- [ ] /retro
+ add a step: ____
```

Draft sub-type paths for bugs (each a variant of [[mstack-flow-bug-fix]]):

| Bug sub-type | Path |
|---|---|
| Reproducible logic bug | diagnose → tdd (repro first) → fix → review-diff → commit-and-pr |
| Flaky / non-reproducible | diagnose with Osmani's non-repro tree (timing / environment / state / random) → same tail |
| Regression with a known-good commit | why → bisect (diagnose) → same tail |
| Performance regression | diagnose perf branch → [[mstack-measure]] → same tail |
| Visual / UI regression | [[mstack-flow-visual-parity]] |
| Production incident | **No flow exists** (G1 in [[Gaps]]); locked pause rows apply |

Feature paths: small (1-2 files) → restate → tdd → review-diff → commit-and-pr. Standard → grilling → spec → tickets → implement → review-diff → commit-and-pr → ship. Multi-session → [[mstack-flow-multi-phase-plan]]. Unattended → [[mstack-flow-autonomous-run]].

## Best base

[[ps-poteto-mode]] for the mechanism (task → playbook → steps into a todo list), because it is the only router that turns a task into an executable step list. [[mp-ask-matt]] supplies the map content and phase-boundary tree. [[ao-using-agent-skills]] supplies the classifier shape and the always-on behaviours (which move to L0, not into the router).

## Grafts

| Element | Source | Lands in |
|---|---|---|
| Playbook matching + steps into todo list | [[ps-poteto-mode]] | [[mstack-start]] |
| Main flow, on-ramps, phase-boundary tree, "read the SKILL.md first" | [[mp-ask-matt]] | [[mstack-start]] + flow files |
| Answer-and-hand-back help mode; one multiple-choice question when unclear | [[ps-poteto-help]] | [[mstack-start]] help mode |
| Phase flowchart; minimum pipeline per task | [[ao-using-agent-skills]] | [[mstack-start]] classifier |
| Core behaviours (assumptions, push back, scope discipline, verify) | [[ao-using-agent-skills]] | [[mstack-always-on]] |
| Non-negotiables, autonomy list ("Always pause for irreversible writes"), "No is an acceptable answer" | [[ps-poteto-mode]] | [[mstack-always-on]] (widened for InCorp_SG) |
| Name the principle that changed a decision | [[ps-poteto-mode]] line 15 | [[mstack-always-on]] |
| Write tracker / glossary / verify config into the repo | [[mp-setup-matt-pocock-skills]] + [[ps-setup-pstack]] | [[mstack-setup]] |
| Subagent kickoff "Read worker.md first" | [[ps-poteto-mode]] line 20 | [[mstack-ref-worker]] + [[mstack-always-on]] |

## Rejected

- Osmani's SessionStart router hook: two routers; ~2,500 tokens every session; edits harness config (human review).
- A second router alongside the initiator (e.g. keeping `ask-matt` installed): uninstall `mattpocock-skills` 1.3.1 when mstack goes in (**human review**, InCorp_SG).
- pstack per-role model slugs and multi-vendor panels ([[ps-setup-pstack]]): Cursor-specific; cross-vendor judging is third-party sharing (**PDPA review**).
- [[ps-agent-poteto-agent]]: Cursor persona. [[Dropped]]; [[mstack-ref-worker]] carries the rules.
- Osmani's "When in doubt, start with a spec" as a blanket rule: the initiator sizes the task first.

## Converges into

- [[mstack-start]]: classifier + flow instantiation + checkbox confirmation + help mode.
- [[mstack-always-on]]: core behaviours and non-negotiables.
- [[mstack-setup]]: repo setup.
- Flow templates the initiator instantiates: [[mstack-flow-feature]], [[mstack-flow-bug-fix]], [[mstack-flow-hillclimb]], [[mstack-flow-autonomous-run]], [[mstack-flow-pause-safely]], [[mstack-flow-multi-phase-plan]], [[mstack-flow-visual-parity]].

## Open questions

1. **Activation: how does "every task goes through the pipeline" happen?** The research lean was a user-only `/mstack`, which the user would have to remember. Options: (a) an L0 line in [[mstack-always-on]] "before non-trivial work, run the initiator" (cheap, model discretion); (b) a model-invoked initiator with an eval-tuned description (competes with built-ins); (c) a `UserPromptSubmit` hook (deterministic, but a second router and a harness edit needing **human review**). Lean: (a) + typed `/mstack`, then measure.
2. **Trivial-task bypass.** pstack skips the plan for "one or two files with an obvious approach"; Osmani says single-file changes need no plan. What counts as trivial, so one-line edits are not slowed by a checklist?
3. **Checkbox UI.** A multi-select question tool in Claude Code (to verify: option and question limits) vs a printed Markdown checklist the user edits in reply. The first is faster; the second allows free-text additions and reordering.
4. **Missing task types.** pstack has Investigation, Refactoring, Perf issue, Prototype and Eval playbooks with no canonical mstack flow. Add flows, or route them to the nearest flow? Logged in [[Gaps]].
5. **Where flow templates live and how the user edits them:** files in the mstack repo (versioned, shared) vs per-repo overrides (e.g. a client repo that needs an extra PDPA step).
6. **Read-by-path for L2 steps:** confirm in a live test that the initiator can follow a user-only skill's SKILL.md by path in Claude Code without the invocation invariant blocking it.
7. Renaming is open: "initiator", "planner" or `/mstack` as the typed name.

## Related

[[Cluster - Handoff and Resume]] · [[Cluster - Definition of Done]] · [[Cluster - Retro]] · [[Cluster - Grilling and Intent]] · [[Cluster - Implementation]] · [[Cluster - Debugging]] · [[_Matt Pocock]] · [[_pstack]] · [[_Addy Osmani]]
