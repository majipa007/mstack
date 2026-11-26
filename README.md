# mstack

A Claude Code plugin of skills. mstack converges three skill packs into one: Matt Pocock's [skills](https://github.com/mattpocock/skills), Lauren Tan's pstack ([cursor/plugins](https://github.com/cursor/plugins)) and Addy Osmani's [agent-skills](https://github.com/addyosmani/agent-skills). It keeps the strongest version of each job and routes every task through one initiator, `start`.

The design notes (source inventory, job clusters, gaps, flows) live in the Obsidian vault: [vault/Home.md](vault/Home.md).

## The start pipeline

```text
task ─▶ gate ─▶ gather facts ─▶ classify ─▶ load flow ─▶ instantiate
                                                            │
        close ◀─ execute (evidence gates) ◀─ record ◀─ confirm
                      │                                     │
                      └──── re-plan on class change ────────┘
```

`start` classifies the task, builds a pipeline from a flow (Define, Build, Prove, Ship), and asks: **Run as planned** / **Edit steps** / **Different flow** / **No pipeline**. Each step passes only on evidence. Locked safety steps (push, deploy, data deletion, external sends, secrets, live network rules, PDPA personal data) are added automatically and always pause for a human yes.

## Install for local testing

```sh
claude plugin validate .
python3 -I scripts/check_flows.py   # flow format, plugin.json and eval frontmatter
claude --plugin-dir .
```

Inside the session, run `/reload-plugins` after edits, then `/mstack:start <task>`.

To make Claude use `start` unprompted, paste the rule in [rules/claude-md-block.md](rules/claude-md-block.md) into `~/.claude/CLAUDE.md`. This changes harness config loaded into every session; review the diff before saving.

## Flows and overrides

Bundled flows are in [skills/start/flows/](skills/start/flows/); the format is in [FLOW-FORMAT.md](skills/start/FLOW-FORMAT.md). `start` takes the first match:

1. `.mstack/flows/<id>.md` (repo)
2. `~/.claude/mstack/flows/<id>.md` (user)
3. bundled

The first file found wins whole. When you make the same edit to a flow twice, `start` offers to save it as a repo override.

## Plan file

The live pipeline is recorded in `.mstack/plan.md`; finished plans move to `.mstack/plans/<DD-MM-YYYY>-<slug>.md`. When the plan files are not ignored, `start` adds them to `.git/info/exclude`. To share the rule, gitignore the plans and commit the flows:

```gitignore
.mstack/plan.md
.mstack/plans/
```

## Evals

```sh
claude plugin eval . --ablation none --runs 3 --no-publish --model claude-opus-5-5
```

See [evals/README.md](evals/README.md).

## Status

v0.1.0. Only `start` exists. Flows name skills that are not built yet (`diagnose`, `tdd`, `review-diff` and others); until each one ships, `start` carries out that step's instruction directly.

## License

MIT, see [LICENSE](LICENSE). Upstream credits are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and pinned commits in [UPSTREAM.md](UPSTREAM.md).
