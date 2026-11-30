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

## Install

```text
/plugin marketplace add majipa007/mstack
/plugin install mstack@mstack
```

On Claude Code 2.1.275 or later, one line does both: `/plugin install mstack --marketplace majipa007/mstack`.

To make Claude use `start` unprompted, paste the rule in [rules/claude-md-block.md](rules/claude-md-block.md) into `~/.claude/CLAUDE.md`. This changes harness config loaded into every session; review the diff before saving.

For local testing from a clone:

```sh
claude plugin validate .
claude --plugin-dir .
```

Inside the session, run `/reload-plugins` after edits, then `/mstack:start <task>`.

## Alongside other skill packs

mstack is built to sit next to other plugins, including the packs it ports from, without taking their requests:

- **Two entry points.** Only `start` (plan a task) and `help` (which mstack skill fits) can be picked by Claude on its own. The other 26 are user-only: run them as `/mstack:<name>`, or `start` runs them as plan steps. A request like "review my branch" or "grill me" goes to whichever skill you already use for it.
- **Steps run from mstack's own files.** `start` reads `skills/<step>/SKILL.md` from this plugin for each step, so a step named `review` or `verify` never resolves to another plugin's skill or a Claude Code built-in of the same name. Skills that hand off to each other (`build` to `test-first` and `review`, `decision-map` to `deep-dive`) do the same.
- **Namespaced.** Every skill is `/mstack:<name>`, so names never clash with other plugins.

`start` itself still claims code-changing tasks, which is its job. If another plugin also claims them (for example `mattpocock-skills`' `tdd` or `diagnosing-bugs`), Claude picks between the two; the always-on rule in `CLAUDE.md` settles it in favour of `start`.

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

All skills are built. Every port is a close copy of its upstream original, and every change is listed in [UPSTREAM.md](UPSTREAM.md). **auto or you**: Claude may pick the skill itself. **you or start**: run it with `/mstack:<name>`, or `start` runs it as a step. Only `start` and `help` are auto (see [Alongside other skill packs](#alongside-other-skill-packs)).

| Skill | Runs | What it does | Origin |
|---|---|---|---|
| `start` | auto or you | Plans each task as a pipeline you approve, then runs it with evidence gates | new, after pstack's poteto-mode and figure-it-out |
| `help` | auto or you | Lists the skills and which ones fit a task (`/mstack:help [task]`) | new, after pstack's poteto-help and Matt Pocock's ask-matt |
| `deep-dive` | you or start | Grill the user relentlessly about a plan, decision, or idea. | Matt Pocock's grilling |
| `check-docs` | you or start | Grounds every implementation decision in official documentation. | Addy Osmani's source-driven-development |
| `proof-of-concept` | you or start | Build a throwaway prototype to answer a design question. | Matt Pocock's prototype |
| `compare-options` | you or start | Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. | pstack's arena |
| `glossary` | you or start | Build and sharpen a project's domain model (glossary). | Matt Pocock's domain-modeling |
| `requirements` | you or start | Turn the current conversation into a spec of the requirements and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed. | Matt Pocock's to-spec |
| `task-list` | you or start | Break a plan, spec, or the current conversation into a task list of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker). | Matt Pocock's to-tickets |
| `decision-map` | you or start | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear. | Matt Pocock's wayfinder |
| `root-cause-analysis` | you or start | Root-cause analysis for hard bugs and performance regressions. | Matt Pocock's diagnosing-bugs, plus pstack's attack-the-premise rule |
| `test-first` | you or start | Test-first development (TDD). | Matt Pocock's tdd |
| `build` | you or start | Implement a piece of work based on a spec or set of tickets. | Matt Pocock's implement |
| `herd` | you or start | Fan out N parallel workers, drain them, and return one report. | pstack's swarm |
| `kpi` | you or start | Vet a perf measurement (limiter, tuning, limits, errors, repeatability, relevance, and whether the work happened) before you report or act on it. | pstack's benchmark-checklist |
| `impact-check` | you or start | Find what a change could break somewhere else before it ships, beyond the diff, and prove the one fact it's safe because of by running real code instead of writing it up. | pstack's blast-radius |
| `review` | you or start | Review the changes since a fixed point (commit, branch, tag, or merge-base), committed or not, along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/spec asked for?). | Matt Pocock's code-review |
| `stress-test` | you or start | Use for "stress test", "interrogate", "adversarial review", "multi-model review", "challenge this", "stress test this code", "find blind spots", or "tear this apart". | pstack's interrogate |
| `release-check` | you or start | Prepares production launches. | Addy Osmani's shipping-and-launch |
| `commit` | you or start | Commits and PR descriptions. | Addy Osmani's git-workflow-and-versioning (commits) and Matt Pocock's pr (PR body) |
| `lessons` | you or start | Conduct a retrospective on a coding session: suggest improvements to the agent's environment (navigation, automated checks, coding standards, CLAUDE.md, tool economy) so future runs go better. | Matt Pocock's retro |
| `humanize` | you or start | Cut AI tells from any writing. | pstack's unslop |
| `write-for-ai` | you or start | Writing documents for agents (write for AI). | Matt Pocock's writing-for-agents |
| `handoff` | you or start | Compact the current conversation into a handoff document for another agent to pick up. | Matt Pocock's handoff |
| `setup` | you or start | Configure this repo for mstack: add the always-on rule to CLAUDE.md, set up its issue tracker and domain doc layout, and record its verify command. | Matt Pocock's setup-matt-pocock-skills |
| `catch-up` | you or start | Reconstruct your recent working context from your own chat history, live state, and the shared record (user reports, prior fixes, incidents), then hand back a tight current-state brief. | pstack's recall |
| `quality-bar` | you or start | Establishes a project's quality bar as a written contract and stops agents quietly lowering it. | Addy Osmani's constraint-driven-development |
| `improve-prompt` | you or start | Make a task deeper, not bigger, then rewrite the prompt. | pstack's sharpen |

## Status

v0.5.0.

## License

MIT, see [LICENSE](LICENSE). Upstream credits are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and pinned commits in [UPSTREAM.md](UPSTREAM.md).
