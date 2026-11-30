---
name: start
description: Pipeline planner. Builds a step plan made for this task from a menu of skills, lets the user tick steps on or off, then runs it with evidence at every step. Use at the start of every task that changes code, config, infra or docs, including "fix this" on a pasted failing test or stack trace, even when the fix looks obvious or the code is pasted inline; on "new task"; for a question the user wants researched with evidence before any change; or to resume when `.mstack/plan.md` exists. Skip it for plain questions and for a one-line edit the user fully specified (file, line, old and new text).
argument-hint: "[task description]"
---

# start

Every task runs through a **pipeline**: the shortest ordered list of steps that gets this task done and proves it. You build it fresh for each task from what the prompt and a quick look tell you, the user approves it, and a plan file records it so it survives the session.

*Origin: pstack's poteto-mode and figure-it-out, Matt Pocock's ask-matt, Addy Osmani's using-agent-skills.*

## 1. Gate

If your brief names an mstack plan file and a step, skip start: do that step to its gate and return the evidence.

Skip the pipeline only for:

- a question about mstack's skills (what exists, which fit a task): use the `mstack:help` skill.
- a plain question answerable from the pasted text or a quick read of named files: answer it. A question that needs tracing across the codebase, research, measurement or a prototype gets a pipeline.
- a one-line edit the user fully specified, where a search shows nothing else references what the line changes: say `No pipeline: <reason>` in one line, run any locked step it triggers (see Locked steps), make the edit, then run the file's tests or a syntax check and show the output. If other lines reference it, it gets a pipeline.

Everything else continues to step 2, small changes included.

If `.mstack/plan.md` exists with `status: running` or `paused`, ask **Resume** / **Start fresh**.

- **Resume** → re-read the plan, re-run the gate of the last ticked step and keep its tick only if it still passes, rebuild the task list from the unticked steps, log `<DD/MM/YYYY> resumed at step N`, then go to step 6.
- **Start fresh** → set `status: abandoned`, move the file to `.mstack/plans/<DD-MM-YYYY>-<task-slug>.md`, then go to step 2.

**Done when:** the answer or the `No pipeline: <reason>` line is printed, or the resume-or-fresh answer is received, or the task moves to step 2.

## 2. Look

Take a quick look, nothing more: the prompt, any pasted trace or diff, `git status`, the files named, one search for whatever the change touches (who reads this constant, who calls this function), and the notes files `.mstack/notes.md` and `~/.claude/mstack/notes.md` if they exist. Deeper work (reading docs, tracing the codebase, measuring, reproducing) becomes a step in the plan, not part of planning. Find facts yourself; ask the user only for decisions.

**Done when:** you can state in one line what the task is, its size and its risk, and the search result is in hand.

## 3. Compose

Read [STEPS.md](STEPS.md), then build the pipeline:

1. **Start from the core.** A change to code, config or infra needs the change itself and `verify`. Everything else is added for a reason.
2. **Add a step only with a why from this task's facts.** The search found six readers of the constant → `impact-check`. Two unknowns only the user can answer → `deep-dive quick`. No test covers the behaviour → `test-first`. A step with no task-specific why stays out.
3. **Size each step to the task.** `deep-dive quick` asks 1-3 questions; `deep-dive full` closes every open decision. Write steps the menu lacks in plain words with a gate: `bisect`, `migration`, `mitigate first`.
4. **Order** understand → decide → do → check → finish. When production is hurting now, the first step is mitigate or roll back, and the rest is planned once the health signal recovers.
5. **Apply the notes.** Each `default <kind>: +<step> -<step>` line in the notes applies to tasks of that kind; mark those steps `(from notes)`.
6. **Pick 2-4 suggested extras**: the closest calls you left out, each with its why.
7. **Insert locked steps** directly before the step that performs the action, written `■ before <n>: <locked step> (<reason>)`.

As a calibration, a one-value hotfix is 3-4 steps, a typical bug or feature 5-7. Bigger work adds `requirements` and `task-list` and splits across sessions.

**Done when:** every step names a concrete action (which file, command, test), a why and a gate you could check without asking the user, and every triggered locked step is in place.

## 4. Confirm

Print the plan:

```
Task:  Raise the document intake limit from 10 to 25
Kind:  config · size: small · risk: low · locked: none

1. impact-check     Find every read of MAX_DOCS (API, UI, queue, tests)
                    why: shared constant, 6 hits · gate: each hit listed with a verdict
2. deep-dive quick  Per-user or global limit? Does the UI message change?
                    why: 2 unknowns only you can answer · gate: you confirm the answers
3. build            Change MAX_DOCS and the validation message
                    gate: diff shows both changes
4. verify           Run the intake tests and upload 25 files locally
                    gate: test output and upload result shown

Suggested: test-first (no test covers the limit) · review (touches validation) · commit
```

Then ask one single-select question with the question tool, header `Pipeline`: **Run as planned** (Recommended) / **Edit steps** / **No pipeline**.

- **Run as planned** → step 5.
- **Edit steps** → ask one multi-select question, header `Edit`, with up to 4 options: `Add: <step>` for the suggested extras (the why as the description), then `Drop: <step>` for the planned steps the facts least support. Never offer a locked or `human-review` step. The tool's Other option takes any other edit as free text: reorder, change depth, add a custom step. Apply the edits, print the revised plan, then go to step 5.
- **No pipeline** → do the task directly; locked steps still apply.

Other host without the question tool: print the plan and ask for `go` or edits in plain text. In a subagent with no approved plan in its brief: return the plan as your result and stop.

**Done when:** the user's answer is received and the final plan is printed.

## 5. Record

Write `.mstack/plan.md`:

```markdown
---
task: <one-line restatement>
kind: <kind> · size: <size> · risk: <risk>
base: <git rev-parse --short HEAD>
status: running
started: <DD/MM/YYYY>
---
- [ ] 1. <step> · <action> · gate: <criterion>
- [ ] ■ before 3: <locked step> (<reason>)
...
## Log
```

If `.mstack/.gitignore` does not exist, write it with the three lines `plan.md`, `plans/` and `.gitignore`, so plans stay out of git without touching `.git/`; `.mstack/notes.md` stays visible for the user to commit or ignore. Mirror the steps into the session task list.

If the user edited steps in step 4, append one line to `.mstack/notes.md`: `<DD/MM/YYYY> <kind>: +<added> -<dropped>`, plus their reason if they gave one. `<kind>` is a short plain label such as `bug`, `feature`, `config`, `perf`, `refactor`, `infra` or `docs`.

**Done when:** `.mstack/plan.md` exists with `status: running` and the task list has one item per step.

## 6. Execute

Run the steps in order. For each step:

1. Before any action that hits a Locked steps trigger not already in the plan, insert the locked step and pause for the human yes.
2. If the step names a skill, resolve it in this order: `simplify` and `security-review` → invoke the Claude Code built-in. Any other menu name → read and follow `${CLAUDE_SKILL_DIR}/../<step>/SKILL.md` for this step; reading the file is how user-only skills run as steps, so never call those through the Skill tool. Missing → carry out the step from its menu row and the plan's action. Resolve a menu name only to the mstack skill, never to another plugin's or a built-in skill of the same name. When a skill's own procedure runs a later plan step (`build` calls `review`; a skill commits), leave that part to the plan step and stop the skill there.
3. Check the gate against evidence: a command's output, a file's contents, a diff. A gate passes on evidence, never on intent.
4. Tick the step in `.mstack/plan.md`, add one `## Log` line with the evidence, and update the task list.

When evidence shows a need the plan missed (the change reaches shared code, the bug turns out to have a known-good commit), add the step, say why in one line and carry on. Go to step 7 instead when the change would alter what ships or add a locked step.

Before you end a turn with steps still unticked, set `status: paused` and log the next step.

Subagent briefs carry the step, its gate, the plan file path and the line `This step belongs to <plan path>; do not run start.` Subagents never run a locked step: they stop and return it to the main session, which asks the user.

**Done when:** every step is ticked with a `## Log` evidence line, or step 7 has started.

## 7. Re-plan

Stop and re-plan when the evidence changes what the task is (the "bug" is a missing feature, the fix needs a migration) or a gate fails twice on the same premise. Keep ticked steps ticked and rewrite `kind:` in the plan frontmatter. Show the plan diff (`+ added`, `- dropped`, `~ changed`) and ask the step 4 question again. Record the diff in `## Log`.

**Done when:** the user's answer is received and the diff is in `## Log`.

## 8. Close

1. Reply with what changed, each gate's evidence, and anything still open.
2. Set `status: done` and move the file to `.mstack/plans/<DD-MM-YYYY>-<task-slug>.md`.
3. If `.mstack/notes.md` now holds the same edit twice for this kind, ask once: "Make `+<step>` the default for `<kind>` tasks in this repo?" On yes, append `default <kind>: +<step>` to `.mstack/notes.md`.

**Done when:** the plan file sits under `.mstack/plans/` with `status: done`.

## Locked steps

A locked step is added whenever its trigger is present and cannot be dropped in step 4. It pauses for an explicit human yes before the action. A `human-review` step is kept the same way.

| Trigger | Locked step |
|---|---|
| Force-push, push to a shared branch, deploy, rollback or release to any shared environment (pre-prod included) | Pause for approval before the action |
| Changing a live production system: failover, feature-flag toggle, scaling, restart, IaC apply (`az deployment ... create`, `terraform apply`) | Pause for approval with the exact command and how to undo it |
| Deleting or bulk-modifying production data (deletes, drops, backfills, bulk updates, data repair), irreversible migrations | Pause for approval; take or name a backup and state the rollback |
| Sending anything outside the machine (messages, emails, tickets, API calls with side effects) | Pause for approval with the exact content |
| Production credentials, API keys, secrets | Human review before use or change; keep values out of output |
| Live firewall or network rules | Human review before applying |
| Editing harness config: `~/.claude/CLAUDE.md`, a repo's `CLAUDE.md` or `AGENTS.md`, `.claude/settings*.json`, hooks, MCP server config | Show the diff and pause for approval before saving |
| Personal data retention, cross-border transfer or third-party sharing | Flag for PDPA compliance review before proceeding |
