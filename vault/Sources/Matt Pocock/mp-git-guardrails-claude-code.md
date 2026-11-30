---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: git-guardrails-claude-code
source_path: skills/misc/git-guardrails-claude-code/SKILL.md
upstream_commit: 6f7f783
lines: 95
phase: shipping-ops
invocation: model
tier: nice
converges_into: ["[[mstack-setup]]"]
tags: [skill, pack/mattpocock, phase/shipping-ops, tier/nice]
updated: 26/11/2026
---

# git-guardrails-claude-code

> Install a Claude Code `PreToolUse` hook that blocks destructive git commands before they run.

## What it does

Copies a bundled bash script (`scripts/block-dangerous-git.sh`, 25 lines) into `.claude/hooks/` or `~/.claude/hooks/` and registers it on the `Bash` matcher. Blocks `git push`, `reset --hard`, `clean -f/-fd`, `branch -D`, `checkout .`, `restore .` (the script also matches bare `push --force` and `reset --hard` as `grep -E` patterns). The only skill in the pack that installs a Claude Code hook (`setup-pre-commit` installs Husky git hooks instead). In `misc/`: "not promoted in the plugin".

## When it fires

- Model-invoked: "Use when user wants to prevent destructive git operations, add git safety hooks, or block git push/reset in Claude Code."

## How it works

1. Ask scope: project (`.claude/settings.json`) or global (`~/.claude/settings.json`).
2. Copy the script and `chmod +x`.
3. Merge a `PreToolUse` entry (`"matcher": "Bash"`) into the settings file without overwriting other settings.
4. Offer to customise the blocked patterns.
5. Verify: pipe a fake `git push` payload into the script; expect exit code 2.

## Notable ideas

- Deterministic enforcement instead of prompt advice.
- Verification step: `echo '{"tool_input":{"command":"git push origin main"}}' | <path-to-script>` (`skills/misc/git-guardrails-claude-code/SKILL.md:92`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Harness-level guarantee, zero context load | Substring `grep` is easy to bypass (`git -C . push`, aliases, `sh -c`) and over-blocks |
| Has a verification step | Needs `jq` and does not check for it; the verify step only tests the blocked case, never an allowed command |
| | Blocks all `git push`, a strong default; Claude Code only |

## Convergence

**Decision: NICE, optional L4. Offered by [[mstack-setup]], never installed by default** (synthesis §8.6: "Hooks: none by default. Optional, human-reviewed: git-guardrails").

| Part | Goes into |
|---|---|
| Hook install as an opt-in step, project scope by default | [[mstack-setup]] |
| Stronger matching (parse git argv, cover `git -C`), `jq` presence check | [[mstack-setup]] hook script (rewrite, not a copy) |
| "Prove the guard bites" verification (blocked case exits 2, allowed case exits 0) | [[mstack-setup]] and [[mstack-principle-prove-it-works]] |
| Irreversible git actions as pause points | [[mstack-always-on]] pause list |

**Org policy: needs human review before execution.** Installing a hook or editing `~/.claude/settings.json` changes harness permissions. The [[mstack-start]] must never add this as a pre-ticked step.

## Related

- Same pack: [[mp-setup-pre-commit]], [[mp-setup-ts-deep-modules]], [[mp-setup-matt-pocock-skills]]
- Other packs: [[ao-git-workflow-and-versioning]], [[ao-command-build]], [[ps-principle-encode-lessons-in-structure]]
- Pack overview: [[_Matt Pocock]]
