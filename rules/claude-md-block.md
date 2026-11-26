# CLAUDE.md rule for mstack

The always-on rule that makes Claude reach for `start` without being asked.

**Install:** copy the block below into `~/.claude/CLAUDE.md` (all repos) or a repo's `CLAUDE.md` (one repo).

**Review it first:** `~/.claude/CLAUDE.md` is harness config loaded into every session. Read the diff before saving.

**Fallback:** if trigger evals show the rule under-fires, add a `UserPromptSubmit` hook that injects the same reminder. Deferred until evals justify it. The hook is a `settings.json` change: review it the same way before saving.

---

```markdown
## mstack

Before any task that changes code, config, infra or docs, use the `start` skill (`/mstack:start`) to classify it, propose a pipeline and get approval. This holds even when the fix looks obvious. Skip it for plain questions and for one-line edits the user fully specified. Whether or not you use `start`, pause for an explicit yes before force-push, push to a shared branch, deploy, data deletion, external sends, production credentials or API keys, live firewall or network rules; flag personal-data retention, cross-border transfer or third-party sharing for PDPA review.
```
