---
type: mstack-target
name: mstack-setup
layer: L2
status: built
invocation: user-only
sources: ["[[mp-setup-matt-pocock-skills]]", "[[ps-create-verification-skill]]", "[[ps-maintain-verification-skill]]", "[[ps-create-formal-verification-skill]]", "[[ps-maintain-formal-verification-skill]]", "[[mp-git-guardrails-claude-code]]", "[[ao-context-engineering]]"]
cluster: "[[Cluster - Routing]]"
tags: [mstack, layer/L2, status/built, phase/meta-routing]
updated: 26/11/2026
---

# mstack-setup

> [!success] Built 27/11/2026
> A close port of `mattpocock_skills/skills/engineering/setup-matt-pocock-skills/SKILL.md`, `mattpocock_skills/skills/engineering/setup-matt-pocock-skills/domain.md`, `mattpocock_skills/skills/engineering/setup-matt-pocock-skills/issue-tracker-local.md`, `mattpocock_skills/skills/engineering/setup-matt-pocock-skills/issue-tracker-github.md`, `mattpocock_skills/skills/engineering/setup-matt-pocock-skills/issue-tracker-gitlab.md`, `cursor_plugins/pstack/skills/setup-pstack/SKILL.md (reference only, nothing taken)`, in `skills/setup/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

> One-time per-repo (and per-user) setup: write the L0 block and a pointer block in place, record the task target, glossary path and verify command, and offer to generate a `verify-<app>` skill.

**Human review:** writing `~/.claude/CLAUDE.md`, `settings.json`, `.claude/rules/` or any hook changes harness config (org policy). Setup proposes each write and waits.

## Purpose

Other skills say "publish to the tracker" or "run the verify command". Setup records what those mean in this repo, so skills stay generic. It also installs the L0 block ([[mstack-always-on]]) and repo flow overrides for the [[mstack-start]].

## Typed as / offered when

- Typed: `/mstack-setup` (or `/mstack:setup`).
- Offered by [[mstack-start]] the first time it finds no mstack config in a repo.

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[mp-setup-matt-pocock-skills]] | Explore first; one section at a time with a recommended answer; update an existing block in place; "Never create `AGENTS.md` when `CLAUDE.md` already exists" |
| Graft | [[ps-create-verification-skill]] | Offer a `verify-<app>` skill: "A generated skill that was never executed is a draft, not a deliverable" |
| Reference | [[ps-maintain-verification-skill]], [[ps-create-formal-verification-skill]], [[ps-maintain-formal-verification-skill]] | Optional |
| Reference | [[mp-git-guardrails-claude-code]] | Optional PreToolUse git guardrail hook (human review) |
| Graft | [[ao-context-engineering]] | Context hierarchy: what belongs in CLAUDE.md vs rules vs skills |

## Steps sketch

1. Explore: git remote, CLAUDE.md / AGENTS.md, glossary, ADR folder, test and verify commands, existing `.scratch/` issue files.
2. Task target: local markdown in `.scratch/<feature>/issues/` (default); optional tracker adapter: GitHub Issues or Azure DevOps Boards.
3. Draft the L0 block and a short repo pointer block (tracker, glossary, verify command, flow override path).
4. Show every write as a diff; wait for approval (human review for global files).
5. Offer: `verify-<app>` skill (must be executed once), [[mstack-quality-bar]], optional git guardrail hook.
6. Record decisions; re-runs update in place (idempotent).

## Open questions

1. Q1: L0 global or per repo?
2. Q2: plugin packaging; uninstall the installed `mattpocock-skills` 1.3.1 first (**human review**).
3. Azure DevOps Boards seed (Matt has GitHub, GitLab and local only).

## Related

[[Cluster - Routing]] · [[mstack-always-on]] · [[mstack-start]] · [[mstack-quality-bar]] · [[mstack-write-for-ai]] · [[ps-setup-pstack]]
