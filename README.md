# mstack

A Claude Code plugin of skills. mstack converges three skill packs into one: Matt Pocock's [skills](https://github.com/mattpocock/skills), Lauren Tan's pstack ([cursor/plugins](https://github.com/cursor/plugins)) and Addy Osmani's [agent-skills](https://github.com/addyosmani/agent-skills). It keeps the strongest version of each job and routes every task through one planner, `start`.

The design notes (source inventory, job clusters, gaps, every skill and where its name came from) live in the Obsidian vault: [vault/Home.md](vault/Home.md).

## The start pipeline

```text
task ─▶ gate ─▶ quick look ─▶ compose from step menu ─▶ confirm ─▶ record
                                                                     │
              close ◀─ execute (evidence gates, add steps as needed) ◀┘
                              │
                              └── re-plan when the task turns out different
```

There are no preset flows. `start` takes a quick look (the prompt, `git status`, named files, one search) and builds the shortest pipeline that gets this task done and proves it, from the menu in [skills/start/STEPS.md](skills/start/STEPS.md). Every step needs a reason from the task's facts, so a one-value hotfix gets 3-4 steps and a large feature gets more. You see the plan with 2-4 suggested extras and answer **Run as planned** / **Edit steps** / **No pipeline**.

Each step passes only on evidence. Locked safety steps (push, deploy, data deletion, external sends, secrets, live network rules, harness config, PDPA personal data) are added automatically and always pause for a human yes.

## Install for local testing

```sh
claude plugin validate .
claude --plugin-dir .
```

Inside the session, run `/reload-plugins` after edits, then `/mstack:start <task>`.

To make Claude use `start` unprompted, paste the rule in [rules/claude-md-block.md](rules/claude-md-block.md) into `~/.claude/CLAUDE.md`. This changes harness config loaded into every session; review the diff before saving.

## Learning your preferences

When you edit a plan, `start` logs the change to `.mstack/notes.md` (`27/11/2026 bug: +review`). After the same edit twice for one kind of task, it asks once whether to make it the default for that kind in this repo, and writes `default bug: +review`. Put lines in `~/.claude/mstack/notes.md` to apply them in every repo.

## Plan file

The live pipeline is recorded in `.mstack/plan.md`; finished plans move to `.mstack/plans/<DD-MM-YYYY>-<slug>.md`. `start` writes `.mstack/.gitignore` (ignoring `plan.md`, `plans/` and itself), so plans never show up in `git status`. `.mstack/notes.md` stays visible: commit it to share your defaults with the team, or ignore it.

## Evals

```sh
claude plugin eval . --ablation none --runs 3 --no-publish --model claude-opus-5-5
```

See [evals/README.md](evals/README.md).

## Skills

| Skill | Built | What it does | Origin |
|---|---|---|---|
| `start` | yes | Plans each task as a pipeline you approve, then runs it with evidence gates | new, after pstack poteto-mode and figure-it-out |
| `help` | yes | Lists the skills and which ones fit a task (`/mstack:help [task]`) | new, after pstack poteto-help and Matt Pocock's ask-matt |
| `root-cause-analysis` | yes | Red-capable repro loop, minimise, ranked hypotheses, instrument, fix with a regression test | Matt Pocock's diagnosing-bugs |
| `test-first` | yes | Red then green in vertical slices at agreed seams | Matt Pocock's tdd |
| `review` | yes | Standards and spec review in parallel subagents | Matt Pocock's code-review |
| `commit` | yes | Atomic commits with a why, and a PR body with evidence and merge danger | Addy Osmani's git-workflow-and-versioning, Matt Pocock's pr |

The other steps in [STEPS.md](skills/start/STEPS.md) are planned; until each one is built, `start` runs it from its menu row. Every change made to a ported skill is listed in [UPSTREAM.md](UPSTREAM.md).

## Status

v0.3.0.

## License

MIT, see [LICENSE](LICENSE). Upstream credits are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and pinned commits in [UPSTREAM.md](UPSTREAM.md).
