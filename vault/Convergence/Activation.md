---
type: convergence
title: Activation
tags: [convergence, activation]
updated: 26/11/2026
---

# Activation

> "I don't use skills all the time, but I need them when it matters." How each pack gets its rigour applied at the right moment, what it costs, where it fails silently, and what that means for mstack and its initiator.

Source: `research/00-SYNTHESIS.md` §7 and `analysis/05-activation-and-usage.md`, with the live harness facts in `analysis/06` §5.1-5.2. See also [[Layers]], [[Gaps]] (G10), [[Open Questions]].

## 1. Three opposite bets

| Pack | Bet | What fires on its own | Weak spot |
|---|---|---|---|
| Matt ([[_Matt Pocock]]) | Split by one test: "_could the model usefully reach for this autonomously?_" (`MP/.agents/invocation.md:6`). Disciplines are model-invoked, orchestrators user-only | 11 disciplines ([[mp-grilling]], [[mp-tdd]], [[mp-diagnosing-bugs]], [[mp-code-review]] ...) | 16 commands to remember; nested Skill calls load unreliably |
| Osmani ([[_Addy Osmani]]) | Every skill model-invoked; descriptions engineered and **measured** with evals | All 26 skills | About 2,570 tokens of descriptions always loaded; many niche skills |
| pstack ([[_pstack]]) | One front door ([[ps-poteto-mode]]); 58 of 59 skills user-only | Nothing, unless you type `/poteto-mode` | The exact failure you described: forget the door and no rigour applies |

**Verdict:** Matt's split is the skeleton, Osmani's description wording makes the model-invoked half fire, and pstack's compact principle index is the right content for an always-on layer.

## 2. The biggest silent failure: the model just does the task

When code or a diff is pasted inline, the model answers directly and the skill fires about 0-25% of the time. Osmani measured the fix:

- One clause, "applies even when the diff is pasted inline", took review prompts from 7/27 to 21/27, with 0/27 false fires on neighbouring prompts (`AO/evals/README.md:116`).
- TDD and debugging also needed an "answer may look obvious" clause **plus** a sentence on what the skill does first, never the shortcut alone (`AO/evals/README.md:126`).
- **Fire rates drift between CLI versions.** An unchanged TDD description fell from 6/6 to 1/12 (`:122`). Osmani's last tuning ran on 2.1.319; this machine runs **2.1.332**. mstack must re-measure, not inherit his numbers.

## 3. Mechanisms compared

| Mechanism | Fires without you remembering? | Always-loaded cost | Failure mode |
|---|---|---|---|
| Plain model-invoked description | Rarely on pasted work (0-25%) | Per description | Model answers the task itself |
| Description + "pasted inline / looks obvious" clause + "does X first" sentence | Mostly (78-100% on measured prompts) | +1-2 sentences | Drifts with CLI versions |
| User-only slash command | No | 0 | You must remember; invisible to subagents and routers |
| Router injected at SessionStart | Yes | ~2,500 tokens every session | Two routers; Osmani refuses to wire it (`AO/docs/getting-started.md:47`) |
| Always-on principle index | Yes | ~15 tokens per rule | In pstack it loads only through the front door |
| `worker.md` kickoff pointer | Yes, recursively in subagents | ~350 tokens per subagent | Parent must remember the first line |
| Deterministic hook or lint | Always | 0 | Narrow; editing settings needs human review |

Measured always-loaded description cost: Matt ~540 tokens, Osmani ~2,570, pstack ~70 (`analysis/05` §3).

## 4. Live harness facts (this machine)

From `analysis/06` §5.1-5.2:

- Global `~/.claude/CLAUDE.md` **reaches workflow subagents** (the user's global CLAUDE.md content was observed inside one).
- Model-invoked plugin skills are visible to subagents; **user-only ones are not**.
- Built-in `code-review`, `simplify`, `security-review` and `ship` sit in the same skill list and compete for the same prompts. Hence the names `review-diff` and `mstack-release-check`, and [[Delegated to Built-ins]].
- The installed `mattpocock-skills` 1.3.1 plugin duplicates 11 descriptions. Uninstall it when mstack goes in (harness change: human review).

## 5. Recommended strategy (synthesis §7.2)

1. **Rules go always-on, procedures go in skills, flows go behind commands.** One-line rules need no firing ([[mstack-always-on]]); a six-phase diagnosis needs a trigger ([[mstack-root-cause-analysis]]); a spec → tickets → implement chain is your decision.
2. **Fire on the moment, not the topic.** Model-invoke only where the model's default shortcut is the problem: a pasted bug, a pasted diff, "what broke", an underspecified ask, a design fork, a measured number, a commit or PR message.
3. **One description template for every L1 skill:** "<what it does>. Use when <the moment>, even when <the thing> is pasted inline and <the answer> looks obvious. The skill <does X first>, never <the shortcut> alone."
4. **A fires / stays-quiet eval pair per L1 skill**, run on 2.1.332 with the built-ins present, model pinned, CLI version recorded. Re-run after every CLI update.
5. **One router only.** No SessionStart router hook. The router reads a static manifest plus the target file, because user-only skills are hidden from the model's skill list (`MP/docs/engineering/ask-matt.md:57`).
6. **Human steering handles.** Give each L0 rule a 2-4 word name you can type mid-session: "prove it", "root cause", "attack the premise", "noticed not touching", "grill me". pstack's guide: "You rarely need more words. You need the right name" (`PS/docs/guide/10-recipes-and-pitfalls.md:143`).
7. **Make use visible.** When a rule or skill changed a decision, the reply names it in one clause. That is your evidence activation happened.
8. **Propagate to subagents.** Every subagent brief starts with `Read <abs path>/worker.md first.` ([[mstack-ref-worker]]).
9. **Turn repeated corrections into structure.** [[mstack-lessons]] moves recurring lessons from L0 text into lints, tests and hooks, so L0 stays small.

## 6. Where the initiator fits (draft, under discussion)

Your new requirement changes the picture: **every non-trivial chat or task goes through a pipeline** that [[mstack-start]] proposes and you confirm with checkboxes. That is a stronger answer to "I don't reach for skills" than any single description, because the initiator chooses the skills for you and you only edit a list. The research raises five constraints the design must respect:

| Constraint | Evidence | Consequence for the initiator |
|---|---|---|
| A user-only skill is invisible to the model | `analysis/06` §5.1; `MP/docs/engineering/ask-matt.md:57` | If the initiator is user-only (`/mstack`), it only runs when you remember it. To run on every task it needs an L0 line in [[mstack-always-on]] that tells the model to propose a pipeline, and a model-invocable entry point |
| A user-only skill cannot call another user-only skill | `MP/.agents/invocation.md:8` | Flows should be **plain L3 files** (`mstack-flow-*`) the initiator reads and runs step by step, calling L1 skills. L2 commands become optional steps, not things the initiator invokes |
| Two routers compete | `AO/docs/getting-started.md:47` | The initiator **is** the router. Do not also ship a separate `/mstack` help router or a SessionStart hook |
| Ceremony on trivial work backfires | `PS/docs/guide/01-setup.md:52` ("Save `/poteto-mode` for work that needs rigor"); Osmani's "even 1% chance" OpenCode wording over-fires | Needs a size threshold: a one-line edit or a question gets "no pipeline", not a checklist |
| Fire rates drift | `AO/evals/README.md:122` | The "propose a pipeline" trigger needs its own fires / stays-quiet eval pair |

**Checkbox UI.** Matt rejected the native question tool for *grilling*, because pickers push towards multiple-choice answers:

> "Structured pickers push the model towards multiple-choice questions with pre-baked answers" (`MP/.out-of-scope/native-question-tool.md:9`)

Confirming a step list is a different job: you are editing a list, not answering open questions. Multi-select checkboxes suit it. Grilling inside a step can still ask in plain text.

**Suggested shape (for discussion, not decided):**

1. L0 line: "Before non-trivial work, classify the task and run the `start` skill (decided 26/11/2026). Trivial edits and plain questions: say 'no pipeline' and proceed."
2. The initiator classifies the task (feature, bug fix and its sub-type, refactor, investigation, performance, autonomous run ...), picks the matching `mstack-flow-*` file, and fills in task-specific steps.
3. It shows the steps as checkboxes (pre-ticked defaults, optional extras unticked), and you add, remove or reorder steps.
4. The confirmed pipeline is written to a markdown plan file holding the checklist (draft `.mstack/plan.md`) and mirrored into Claude Code's built-in session task list while running, so it is visible, resumable (plan file + git state) and editable later ([[Gaps]] G7).
5. Edited pipelines you reuse can be saved as repo-level flow overrides.

The open decisions are in [[Open Questions]] (Q17 onward).

## 7. Do and don't

| Do | Don't |
|---|---|
| Keep L0 under about 400 tokens and review it like code | Paste a skill catalogue into CLAUDE.md |
| Use the "pasted inline / looks obvious" clause on every L1 description | Rely on describing what the skill adds |
| Write skip conditions as stays-quiet eval cases | Put "use only when explicitly asked" in a model-invoked description |
| Make the router read a manifest and the target file | Let it infer availability from the skill list |
| Start every subagent brief with the worker.md pointer | Assume user-only rules reach subagents |
| Pick names that avoid built-ins | Reuse `/review`, `/ship`, `/simplify`, `/code-review` |
| Keep costly fan-out (`arena`, `swarm`, `interrogate`, ship) user-confirmed | Let multi-agent flows auto-fire |
| Pin model and CLI version in eval reports | Trust a fire rate measured on an older harness |

## 8. Still unverified

- L1 fire rates on 2.1.332 with built-ins competing. **The single most important number.**
- Whether path-scoped `.claude/rules` cost nothing on non-matching files.
- Whether a skill body stays in context until compaction (needed for any sticky "rigour mode").
- Whether non-workflow subagents (Task-tool general-purpose, custom agents) also receive global CLAUDE.md.
