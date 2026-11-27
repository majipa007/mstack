---
type: mstack-target
name: mstack-help
aliases: [help, /mstack:help]
layer: L1
status: built
invocation: model
sources: ["[[ps-poteto-help]]", "[[mp-ask-matt]]"]
cluster: "[[Cluster - Routing]]"
tags: [mstack, layer/L1, status/built]
updated: 27/11/2026
---

# mstack-help

> Lists mstack's skills and which ones fit a task. `/mstack:help` alone prints the menu with built or planned status; `/mstack:help <task>` picks the 2-6 steps that fit, in order; `/mstack:help <skill>` reads that skill's file and explains it, including where its name came from.

*Origin: pstack's poteto-help ("for a help question, don't start the work"; read the file you route to before you quote it) and Matt Pocock's ask-matt (read a skill's SKILL.md before stating what it does).*

Built in `skills/help/`. It reads `skills/start/STEPS.md` as the catalogue, so the menu has one source of truth. [[mstack-start]] hands questions about skills to it.
