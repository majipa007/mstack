---
type: convergence
title: Open Questions
tags: [convergence, decisions, open]
updated: 27/11/2026
---

# Open Questions

> Your decisions. The research cannot settle these. Tick a box when decided and write the answer under it.

Source: `research/00-SYNTHESIS.md` §9 (Q1-Q16). Q17 onward are new, raised by the initiator requirement and the [[Convergence Map]]. Items marked **human review** change harness configuration or touch InCorp_SG-flagged areas and must be reviewed before execution.

## From the synthesis (Q1-Q16)

- [ ] **Q1 · Where does L0 live?** Global `~/.claude/CLAUDE.md` (lean: you forget skills, and it already reaches subagents) or per repo (safer for client projects with their own conventions). Writing global CLAUDE.md is **human review**. See [[mstack-always-on]], [[Layers]].
- [ ] **Q2 · Packaging.** Plugin with `mstack:` namespace (lean: collision-free) or symlinked `~/.claude/skills`. Uninstall `mattpocock-skills` 1.3.1 either way? (**human review**)
- [ ] **Q3 · Which 10 skills are model-invoked?** Draft list in [[Layers]] (L1). Borderline: [[mstack-kpi]], [[mstack-check-docs]], [[mstack-write-for-ai]], [[mstack-glossary]]. Each one costs always-loaded tokens and competes for routing.
- [ ] **Q4 · How much planning ceremony?** Matt's full chain (grill → spec → tickets) or pstack's "plan through prototypes, plan last". Lean: keep Matt's chain, allow prototype-first, skip planning for 1-2 obvious files. With an initiator, this becomes which boxes are ticked by default.
- [ ] **Q5 · Ask vs proceed default.** Lean: ask in planning, proceed on reversible execution, always pause on the InCorp_SG list. Do you want pstack-style autonomy for overnight runs ([[mstack-flow-autonomous-run]])?
- [ ] **Q6 · TDD philosophy.** Matt (integration-first through public interfaces, refactor out of the loop) or Osmani (80/15/5 pyramid, refactor in the loop). Lean: Matt. See [[mstack-test-first]].
- [x] **Q7 · Task target.** Decided 26/11/2026: mstack is skills-only, no gotodo; default is local markdown, trackers are optional adapters. (Local markdown = `.scratch/<feature>/issues/NN-slug.md`; GitHub Issues or Azure DevOps Boards are chosen in [[mstack-setup]].) See [[Gaps]] G7.
- [ ] **Q8 · Optional web bundle.** Include Osmani frontend / a11y / browser-testing as user-only extras, or skip? ([[ao-frontend-ui-engineering]], [[ao-accessibility-engineering]], [[ao-browser-testing-with-devtools]] are currently [[Dropped]].)
- [ ] **Q9 · Cross-vendor judging.** [[mstack-compare-options]] and show-me-your-work want a judge from another vendor; in Claude Code this collapses to Claude only. Sending code to a non-Claude model is **third-party sharing: PDPA / compliance review**.
- [ ] **Q10 · Retro shape.** One [[mstack-lessons]] with two stages (lean) or separate retro + correct.
- [ ] **Q11 · Writing house style.** Apply [[mstack-humanize]] rules to replies by default, or keep it user-only?
- [ ] **Q12 · Eval investment.** Fires / stays-quiet pairs only (lean) or also Osmani's Tier 2 lexical collision check in CI.
- [ ] **Q13 · New-authoring priority.** Order for G1 incident response, G2 IaC / Azure DevOps, G5 PDPA gate, G4 upgrades, G6 telemetry ([[Gaps]]).
- [ ] **Q14 · Sticky "rigour mode".** Worth testing? Depends on whether a skill body stays in context until compaction (unverified).
- [ ] **Q15 · PR defaults.** Draft or ready-for-review (pstack says never draft); title format `type(scope): subject`? See [[mstack-commit]].
- [ ] **Q16 · Transcript mining.** Keep [[mstack-catch-up]] and retro transcript reading at all? Both read chat history that may hold customer personal data (**PDPA flag**).

## The initiator (new)

These shape [[mstack-start]]. Background in [[Activation]] §6.

- [x] **Q17 · Where does the initiator live?** Decided 26/11/2026: (a) an L0 rule in `CLAUDE.md` plus a model-invocable `start` skill; also typeable as `/start`. No hook for now (revisit only if it under-fires). Original options:
  - (a) an L0 line plus a model-invocable skill, so it runs on every non-trivial task without you remembering;
  - (b) user-only `/mstack`, run only when you type it;
  - (c) both: (a) by default, with (b) as a manual re-plan command.

  Research constraint: user-only skills are invisible to the model, so (b) alone repeats pstack's "forgot the front door" failure.
- [ ] **Q18 · Threshold.** Which tasks get "no pipeline"? Candidates: plain questions, one-line edits, tasks touching 1-2 files with an obvious approach (pstack's skip rule in [[ps-playbook-multi-phase-plan]]).
- [ ] **Q19 · Task taxonomy.** Which task types does the initiator classify? Draft list:
  - feature
  - bug fix (with sub-types)
  - refactor
  - investigate / understand
  - performance
  - autonomous / overnight run
  - multi-phase plan
  - visual parity
  - docs / writing
  - dependency upgrade
  - IaC change
  - production incident

  The draft flows cover only some of these ([[Gaps]], initiator section).
- [ ] **Q20 · Bug sub-types.** Which bug kinds get their own path? Candidates: regression (bisect, then [[ps-why]] history), crash or exception, wrong output, flaky test, performance regression (→ [[mstack-kpi]]), production incident (mitigate first, G1). No pack splits bugs this way today.
- [x] **Q21 · Confirmation UI.** Decided 26/11/2026: style B. Show the plan as a checklist, then one native question: Run as planned / Edit steps / No pipeline ("Different flow" removed 27/11/2026). Toggles appear only on "Edit steps". Original question: Native multi-select question tool (real checkboxes), or a markdown checklist in chat that you edit and send back? Matt rejected the native tool for *grilling* ([[Activation]] §6), but confirming a step list is a different job.
- [x] **Q22 · Persistence.** Resolved 27/11/2026: plan in `.mstack/plan.md`, archived to `.mstack/plans/`; learned edits in `.mstack/notes.md` (repo) and `~/.claude/mstack/notes.md` (user). Original: Decided 26/11/2026: mstack is skills-only, no gotodo; default is local markdown, trackers are optional adapters. A confirmed pipeline is written to a markdown plan file holding the checklist, mirrored into Claude Code's built-in session task list while running; resume = read the plan file + git state. Still open: exact plan-file location (draft `.mstack/plan.md`), and where your edited pipelines live so they can be reused: per repo (for example a `flows/` override folder) or global?
- [ ] **Q23 · Re-planning.** Once a pipeline is confirmed, when may the initiator change it? Suggested: proceed on reversible steps; re-ask only when a step's outcome changes the plan (for example a bug turns out to be a design problem) or an InCorp_SG pause is hit.
- [x] **Q24 · Flows vs commands.** **Superseded 27/11/2026:** preset flows were replaced by dynamic pipelines; see [[mstack-start]]. Skills are read and followed as steps. Original: Matt's invariant means a user-only initiator cannot call user-only commands. Should flows be plain L3 files the initiator reads (lean), with L2 commands offered as optional steps you run?
- [x] **Q25 · New flows to author first.** **Superseded 27/11/2026:** preset flows were replaced by dynamic pipelines; see [[mstack-start]]. Original: Candidates with source material: refactor ([[ps-playbook-refactoring]]), investigate ([[ps-playbook-investigation]]), perf issue ([[ps-playbook-perf-issue]]). Without source material: incident, upgrade, IaC.
- [x] **Q26 · Does the initiator replace `/mstack`?** Decided 26/11/2026: yes, `start` is the single router. Original question: The synthesis had a separate user-only router that "answers and hands back a prompt". The initiator proposes **and runs** a pipeline. Keeping both would be two routers (Osmani's warning). Lean: initiator replaces it.

## Naming (you are happy to rename)

- [x] **Q27 · Names.** Decided 26/11/2026: the initiator is called `start` ([[mstack-start]]). Playbooks were called flows until 27/11/2026, when preset flows were retired. Step names settled as plain words on 27/11/2026 (see [[mstack-start#Names]]). Original question: Is "initiator" the right name, or "planner" / "pipeline" / `/mstack`? Are pstack's "playbooks" called "flows" or "pipelines" in mstack?
- [ ] **Q28 · Clashing names.** Keep `review-diff`, `mstack-release-check` and `commit-and-pr` (chosen to avoid the built-ins `code-review`, `ship`, `simplify`)?
- [ ] **Q29 · Parked items.** Does `build-the-lever` get its own principle leaf (synthesis MUST, but no slot in the draft list)? Does PR babysitting get delegated to the built-in PR watcher? ([[Convergence Map]] notes 2 and 4.)

## Still unverified (needs a live test)

- [ ] L1 fire rates on Claude Code 2.1.332 with built-ins present. **The most important unknown.**
- [ ] Whether the initiator's "propose a pipeline" trigger fires on non-trivial tasks and stays quiet on trivial ones (new eval pair).
- [ ] Whether path-scoped `.claude/rules` cost nothing on non-matching files.
- [ ] Whether a skill body persists until compaction.
- [ ] Whether non-workflow subagents (Task-tool general-purpose, custom agents) also receive global CLAUDE.md.

## Needs human review before execution (InCorp_SG)

- [ ] Uninstalling or installing plugins.
- [ ] Writing to `~/.claude/CLAUDE.md`, `~/.claude/settings.json` or `~/.claude/rules/`.
- [ ] Any hook (git-guardrails, UserPromptSubmit nudge, Stop DoD gate).
- [ ] Wizard stages that touch credentials or CI secrets.
- [ ] Anything involving production credentials, API keys or live firewall/network rules.
- [ ] Any transcript or code sent to a model outside Claude (PDPA third-party sharing).
