---
name: setup
description: "Configure this repo for mstack: add the always-on rule to CLAUDE.md, set up its issue tracker and domain doc layout, and record its verify command. Run once before first use of the other mstack skills. Use when the user types /mstack:setup or asks to \"set up mstack\" or \"setup\" this repo. Origin: Matt Pocock's setup-matt-pocock-skills."
disable-model-invocation: true
---

# Setup

Scaffold the per-repo configuration that the mstack skills assume:

- **Always-on rule**: the `## mstack` block in `CLAUDE.md` that makes Claude reach for `start` without being asked
- **Issue tracker**: where issues live (local markdown by default; GitHub and GitLab are also supported out of the box)
- **Verify command**: the command that proves a change works in this repo, recorded in `.mstack/notes.md`
- **Domain docs**: where `GLOSSARY.md` and ADRs live, and the consumer rules for reading them

This is a prompt-driven skill, not a deterministic script. Explore, present what you found, confirm with the user, then write.

## Process

### 1. Explore

Look at the current repo to understand its starting state. Read whatever exists; don't assume:

- `git remote -v` and `.git/config`: is this a GitHub or GitLab repo? Which one?
- `AGENTS.md` and `CLAUDE.md` at the repo root: does either exist? Is there already an `## Agent skills` or `## mstack` section in either? Does `~/.claude/CLAUDE.md` already hold the `## mstack` block?
- `GLOSSARY.md` and `GLOSSARY-MAP.md` at the repo root, and the legacy `CONTEXT.md` / `CONTEXT-MAP.md`. If a legacy file exists, offer to `git mv` it to its `GLOSSARY` name and rewrite those names in `docs/agents/domain.md`.
- `docs/adr/` and any `src/*/docs/adr/` directories
- `docs/agents/` and `.mstack/notes.md`: does this skill's prior output already exist?
- `.scratch/`: a sign that a local-markdown issue tracker convention is already in use
- The repo's test and check commands: `package.json` scripts, `Makefile`, `pyproject.toml` or other build-tool config, and the CI workflow's steps.
- Monorepo signals: a `pnpm-workspace.yaml`, a `workspaces` field in `package.json`, or a populated `packages/*` with its own `src/`. These are present only in a genuinely large multi-package repo; their absence means single-context, which is almost every repo.

### 2. Present findings and ask

Summarise what's present and what's missing. Then take the sections in order. One section, one answer, then the next.

Lead each section with the recommended answer so the user can accept it in a word. Give a one-line explainer only when the choice genuinely branches; skip the section entirely when exploration already settled it (Section C when there's no monorepo).

**Section A: Issue tracker.**

> Explainer: The "issue tracker" is where issues live for this repo. Skills like `task-list`, `requirements` and `decision-map` read from and write to it. They need to know whether to call `gh issue create`, write a markdown file under `.scratch/`, or follow some other workflow you describe. Pick the place you actually track work for this repo.

Default posture: propose local markdown. If a `git remote` points at GitHub, offer GitHub as the alternative; if it points at GitLab (`gitlab.com` or a self-hosted host), offer GitLab. The options:

- **Local markdown**: issues live as files under `.scratch/<feature>/` in this repo (good for solo projects or repos without a remote)
- **GitHub**: issues live in the repo's GitHub Issues (uses the `gh` CLI)
- **GitLab**: issues live in the repo's GitLab Issues (uses the [`glab`](https://gitlab.com/gitlab-org/cli) CLI)
- **Other** (Jira, Linear, etc.): ask the user to describe the workflow in one paragraph; the skill will record it as freeform prose

Record the choice in `docs/agents/issue-tracker.md`.

A GitHub or GitLab tracker needs a reachable repo. When the user picks one and no `git remote` points at that host, get the repo URL from them and wire it up (`git init` if needed, `git remote add origin <url>`) before going further. Done when `gh repo view` / `glab repo view` prints the project from inside this directory; if it can't, stop and tell the user what's missing.

**Section B: Verify command.** Propose the command exploration found that runs this repo's tests and checks (for example `npm test`, `pytest`, `make check`, or the CI job's steps). Ask only when there are several candidates or none. Record it in `.mstack/notes.md` as one line, `verify: <command>`, which `start` reads when it plans a `verify` step. If a `verify:` line already exists, update it in place.

**Section C: Domain docs.** Default to **single-context** (one `GLOSSARY.md` + `docs/adr/` at the repo root). This fits almost every repo; write it without asking.

Offer **multi-context** (a root `GLOSSARY-MAP.md` pointing to per-context `GLOSSARY.md` files) only when exploration found monorepo signals. Then confirm which layout they want.

**Section D: Always-on rule.** Offer to add the `## mstack` block, the fenced block in `${CLAUDE_SKILL_DIR}/../../rules/claude-md-block.md`, to the repo's `CLAUDE.md` (recommended: **yes**). Skip it when `~/.claude/CLAUDE.md` already holds the block. If the user wants it in every repo instead, it goes in `~/.claude/CLAUDE.md`, which is loaded into every session: the same show-the-diff-and-wait rule in step 4 applies.

### 3. Confirm and edit

Show the user a draft of:

- The `## Agent skills` block, and the `## mstack` block if accepted, to add to whichever of `CLAUDE.md` / `AGENTS.md` is being edited (see step 4 for selection rules)
- The contents of `docs/agents/issue-tracker.md` and `docs/agents/domain.md`
- The `verify:` line for `.mstack/notes.md`

Let them edit before writing.

### 4. Write

**Pick the file to edit:**

- If `CLAUDE.md` exists, edit it.
- Else if `AGENTS.md` exists, edit it, and tell the user Claude Code loads it only through a `CLAUDE.md` that imports it (a one-line `CLAUDE.md` holding `@AGENTS.md`); offer to create that file.
- If neither exists, ask the user which one to create; don't pick for them.

Never create `AGENTS.md` when `CLAUDE.md` already exists; always edit the one that's already there.

`CLAUDE.md` (and `AGENTS.md`) is harness config: show the exact diff and wait for the user's explicit yes before saving it. Never edit `~/.claude/CLAUDE.md` without showing its diff and getting a yes.

If an `## Agent skills` or `## mstack` block already exists in the chosen file, update its contents in-place rather than appending a duplicate. Don't overwrite user edits to the surrounding sections.

The block:

```markdown
## Agent skills

### Issue tracker

[one-line summary of where issues are tracked]. See `docs/agents/issue-tracker.md`.

### Domain docs

[one-line summary of layout: "single-context" or "multi-context"]. See `docs/agents/domain.md`.
```

Then write the docs files using the seed templates in this skill folder as a starting point:

- [issue-tracker-github.md](./issue-tracker-github.md): GitHub issue tracker
- [issue-tracker-gitlab.md](./issue-tracker-gitlab.md): GitLab issue tracker
- [issue-tracker-local.md](./issue-tracker-local.md): local-markdown issue tracker
- [domain.md](./domain.md): domain doc consumer rules + layout

For "other" issue trackers, write `docs/agents/issue-tracker.md` from scratch using the user's description.

Finally write the `verify:` line to `.mstack/notes.md`, creating the file if needed.

### 5. Done

Tell the user the setup is complete and which mstack skills will now read from these files. Mention they can edit `docs/agents/*.md` and `.mstack/notes.md` directly later; re-running this skill is only necessary if they want to switch issue trackers or restart from scratch.
