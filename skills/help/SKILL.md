---
name: help
description: "Lists mstack's skills and which ones fit a task. Use when the user asks what skills there are, which skill to use for something, what a skill does, or where a skill's name came from; or types /mstack:help, with or without a task. Origin: pstack's poteto-help and Matt Pocock's ask-matt."
argument-hint: "[task or skill name]"
---

# help

Answer the user's question about mstack's skills. This is a help question: answer it and stop. Doing the task itself belongs to `start`.

## 1. Read the catalogue

Read [../start/STEPS.md](../start/STEPS.md), the menu every pipeline is built from. Then list which steps are built as skills:

```sh
ls "${CLAUDE_SKILL_DIR}/.."
```

A step with a folder there is **built**. A step without one is **planned**: `start` still runs it, from its menu row. A folder with no menu row (such as `setup`, `catch-up`, `quality-bar`, `improve-prompt`) is a skill you run yourself rather than a pipeline step: read the `description` in its `SKILL.md` frontmatter for its purpose.

**Done when:** you know every step's one-line purpose and whether it is built.

## 2. Answer the question asked

**No task given** (`/mstack:help` alone, "what skills are there?"): print the menu grouped as STEPS.md groups it, one line per step: name, what it does, `built` or `planned`. Put `start` and `help` first, list the skills with no menu row under **Run yourself**, and end with: "Describe a task and I'll show which of these fit."

**A task given** ("which skills for a flaky test?"): pick the 2-6 steps that fit this task, each with a one-line why drawn from its "Add it when" column, in the order `start` would run them. Show it as a short numbered list, then: "Run it with `/mstack:start <task>`; you can tick steps on or off before it starts."

**A skill named** ("what does impact-check do?", "where does deep-dive come from?"): read that skill's `SKILL.md` first (`${CLAUDE_SKILL_DIR}/../<name>/SKILL.md`), then answer from what it says. Its `description` names its origin. For a planned skill, answer from its STEPS.md row and say it is not built yet.

Keep the answer to what was asked. Leave out how mstack works inside unless the user asks.

**Done when:** the answer is printed, and every skill you described was read from its file or its menu row, not from memory.
