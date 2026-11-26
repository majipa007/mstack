---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: setup-matt-pocock-skills
source_path: skills/engineering/setup-matt-pocock-skills/SKILL.md
upstream_commit: 6f7f783
lines: 120
phase: meta-routing
invocation: user-only
tier: nice
converges_into: ["[[mstack-setup]]"]
tags: [skill, pack/mattpocock, phase/meta-routing, tier/nice]
updated: 26/11/2026
---

# setup-matt-pocock-skills

> One-time, user-only repo bootstrap that writes the issue-tracker adapter, triage label map and domain-doc layout the engineering skills assume.

## What it does

Acts as an **adapter layer**: skills say "publish to the issue tracker" or "fetch the ticket", and `docs/agents/issue-tracker.md` translates that into `gh`, `glab` or local-file operations. Seed files: `issue-tracker-github.md` (50), `issue-tracker-gitlab.md` (46), `issue-tracker-local.md` (30), `triage-labels.md` (15), `domain.md` (51).

## When it fires

User only (`disable-model-invocation: true`; `agents/openai.yaml` sets `allow_implicit_invocation: false`). "Run once before first use of the other engineering skills." [[mp-implement-spec]] and [[mp-code-review]] tell the user to run it if the tracker config is missing.

## How it works

1. **Explore**: `git remote`, root `CLAUDE.md`/`AGENTS.md` and any `## Agent skills` block, `GLOSSARY.md` (or legacy `CONTEXT.md`), `docs/adr/`, `docs/agents/`, `.scratch/`, whether `triage` is installed, monorepo signals.
2. **Ask one section at a time**, leading with the recommended answer: A tracker (GitHub default, GitLab, local `.scratch/`, Other as prose; verify `gh/glab repo view`), B triage labels (only if `triage` installed; one yes/no), C domain docs (single-context unless monorepo).
3. **Confirm drafts**, let the user edit.
4. **Write**: edit whichever of `CLAUDE.md`/`AGENTS.md` exists (update `## Agent skills` in place); write `docs/agents/*.md` from seeds; create missing labels.
5. Report which skills now read these files.

## Notable ideas

- "Lead each section with the recommended answer so the user can accept it in a word." (`skills/engineering/setup-matt-pocock-skills/SKILL.md:36`)
- "Never create `AGENTS.md` when `CLAUDE.md` already exists (or vice versa)" (`skills/engineering/setup-matt-pocock-skills/SKILL.md:82`)
- Seeds define **wayfinding operations** (map, child ticket, blocking, frontier query, claim, resolve) used by [[mp-wayfinder]] and implicitly by [[mp-implement-spec]]'s frontier.
- GitHub seed guards against filing into upstream from a fork; local seed is a remote-free tracker (`.scratch/<feature>/issues/NN-slug.md`).
- `domain.md`: if glossary/ADR files are missing, "proceed silently".

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Same skills run on GitHub, GitLab or local markdown | No Azure DevOps Boards, Jira or Linear seeds; "Other" is freeform prose |
| `## Agent skills` block holds pointers only, matching [[mp-retro]] | Manual one-time step; dependent skills just error out with no fallback |
| Recommended-answer-first questioning | Tightly tied to Matt's triage labels |

## Convergence

**Decision:** NICE, merged into [[mstack-setup]] (`00-SYNTHESIS.md` §8.4 Setup; `research/mattpocock/02` Merge list).

What goes where:
- **Explore → ask one section at a time with recommended answer → confirm draft → write in place** → [[mstack-setup]] interaction pattern.
- **Tracker adapter** (`docs/agents/issue-tracker.md`, verbs translated per backend) → [[mstack-setup]] writes a task-target pointer; backends: local markdown `.scratch/` (default), GitHub Issues (optional), and **new** Azure DevOps Boards seed (no pack has one; Q7) consumed by [[mstack-tickets]], [[mstack-implement]], [[mstack-wayfinder]].
- **Domain docs layout + "proceed silently"** → pointer consumed by [[mstack-domain-model]].
- **Edit-existing-file, pointers-only `## Agent skills` block** → how [[mstack-setup]] writes the L0 block ([[mstack-always-on]]).
- **Drop:** triage label section (Matt's `triage` is not adopted as core) → [[Dropped]] for that part.
- **Add:** a default fallback (local markdown in `.scratch/`) so skills never hard-fail when setup has not run; offer to generate a `verify-<app>` skill. Writing global `~/.claude/CLAUDE.md` or settings needs **human review** (InCorp_SG).

Pipeline role ([[mstack-start]]): if the initiator finds no task-target or verify-command config in the repo, it prepends "run setup" as a checked first step.

## Related

- Same pack: [[mp-ask-matt]] · [[mp-triage]] · [[mp-to-tickets]] · [[mp-wayfinder]] · [[mp-domain-modeling]] · [[mp-implement-spec]] · [[mp-code-review]] · [[_Matt Pocock]]
- Cluster: none (closest: [[Cluster - Routing]])
- Same job elsewhere: [[ps-setup-pstack]] · [[ao-using-agent-skills]]
- mstack: [[mstack-setup]] · [[mstack-tickets]] · [[mstack-domain-model]] · [[mstack-always-on]] · [[Dropped]]
