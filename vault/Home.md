---
type: home
title: Home
tags: [home, moc]
updated: 27/11/2026
---

# mstack

> One best-of-three agent-skill pack for Claude Code, built from Matt Pocock's `mattpocock/skills`, Lauren Tan's pstack and Addy Osmani's `agent-skills`. Every non-trivial task goes through one planner that builds a step pipeline for that task and lets you confirm or edit it with checkboxes.

**Status: DRAFT.** Skill names were settled on 27/11/2026 as plain words (each note says where its name and idea came from). All skills are built as close ports of their upstream originals.

## Purpose

- **Converge**: keep the strongest version of each job from the three packs (173 source items), merge the overlaps, drop the rest with a reason.
- **Make it usable**: you should never have to remember a skill name. [[mstack-start]] looks at each task, builds the shortest pipeline that gets it done and proves it, from a menu of skills, and shows the plan:

```text
Task:  Raise the document intake limit from 10 to 25
1. impact-check     Find every read of MAX_DOCS     why: shared constant, 6 hits
2. deep-dive quick  Per-user or global limit?       why: 2 unknowns only you can answer
3. build            Change MAX_DOCS and the message
4. verify           Run intake tests, upload 25 files
Suggested: test-first · review · commit
Run as planned / Edit steps / No pipeline?
```

- **Dynamic, not templated**: no preset flows. Every step needs a reason from this task's facts, so a hotfix gets 3-4 steps and a large feature gets more. You tick suggested steps on or untick planned ones; edits you repeat can become per-repo defaults in `.mstack/notes.md`.

## How to navigate

1. **Sources**: one note per source skill, playbook, principle, agent, command and reference, grouped by pack. Start at a pack overview.
2. **Convergence**: how the packs compare, the 19 job clusters where they overlap, and where every source item lands.
3. **mstack**: the draft target pack, by layer, plus the planner `start`.

Each source note ends with a **Convergence** section (what goes where) and **Related** links to the same job in the other packs.

## Sources (pack overviews)

| Pack | Author | Overview | Notes |
|---|---|---|---|
| `mattpocock/skills` @ 6f7f783 | Matt Pocock | [[_Matt Pocock]] | 39 skills |
| pstack (`cursor/plugins`) @ b1fbf4b | Lauren Tan | [[_pstack]] | 38 skills, 24 principles, 22 playbooks, 2 agents |
| `addyosmani/agent-skills` @ e997ac5 | Addy Osmani | [[_Addy Osmani]] | 26 skills, 5 agents, 10 commands, 7 references |

## Convergence

- [[Pack Comparison]]: what each pack owns, and the DEFINE, BUILD, PROVE, GATE/SHIP, LEARN model.
- [[Common Ground]]: ideas all packs share, written once.
- [[Convergence Map]]: every source item and its mstack target.
- [[Layers]]: the L0 to L4 shape of mstack.
- [[Activation]]: how rigour gets applied at the right moment; where the initiator fits.
- [[Gaps]]: what none of the packs covers.
- [[Open Questions]]: decisions only you can make.
- [[Dropped]]: everything not adopted, and why.
- [[Delegated to Built-ins]]: jobs left to Claude Code's `/simplify` and `security-review`.

### Clusters

| Define | Build | Prove / Gate | Ship / Learn | Meta |
|---|---|---|---|---|
| [[Cluster - Grilling and Intent]] | [[Cluster - Architecture]] | [[Cluster - TDD]] | [[Cluster - PR and Commit]] | [[Cluster - Routing]] |
| [[Cluster - Spec]] | [[Cluster - Prototype]] | [[Cluster - Debugging]] | [[Cluster - Handoff and Resume]] | [[Cluster - Writing]] |
| [[Cluster - Tickets]] | [[Cluster - Implementation]] | [[Cluster - Code Review]] | [[Cluster - Retro]] | [[Cluster - Research]] |
| | [[Cluster - Simplification]] | [[Cluster - Definition of Done]] | | [[Cluster - Teach]] |
| | | [[Cluster - Performance]] | | |

## mstack (draft targets)

**Planner**: [[mstack-start]] · **Help**: [[mstack-help]]

**Built (27/11/2026)**: every skill below. See `README.md` for the list and `UPSTREAM.md` for what changed from each original.

**L0 always-on**: [[mstack-always-on]]

**L1 model-invoked**: [[mstack-start]] · [[mstack-help]] (the only two since 30/11/2026, so mstack never takes another pack's requests)

**L2 user-only**: [[mstack-requirements]] · [[mstack-task-list]] · [[mstack-decision-map]] · [[mstack-improve-prompt]] · [[mstack-build]] · [[mstack-compare-options]] · [[mstack-herd]] · [[mstack-release-check]] · [[mstack-stress-test]] · [[mstack-impact-check]] · [[mstack-quality-bar]] · [[mstack-lessons]] · [[mstack-handoff]] · [[mstack-catch-up]] · [[mstack-setup]] · [[mstack-humanize]] · [[mstack-deep-dive]] · [[mstack-glossary]] · [[mstack-proof-of-concept]] · [[mstack-check-docs]] · [[mstack-test-first]] · [[mstack-root-cause-analysis]] · [[mstack-kpi]] · [[mstack-review]] · [[mstack-commit]] · [[mstack-write-for-ai]]

**L3 principles**: [[mstack-principle-prove-it-works]] · [[mstack-principle-fix-root-causes]] · [[mstack-principle-attack-the-premise]] · [[mstack-principle-subtract-first]] · [[mstack-principle-data-shape-and-boundaries]] · [[mstack-principle-test-behavior]] · [[mstack-principle-explain-the-number]] · [[mstack-principle-sequence-verifiable-units]] · [[mstack-principle-separate-before-serializing]] · [[mstack-principle-encode-lessons-in-structure]] · [[mstack-principle-minimize-reader-load]]

**L3 references**: [[mstack-ref-worker]] · [[mstack-ref-definition-of-done]] · [[mstack-ref-security]] · [[mstack-ref-orchestration]] · [[mstack-ref-idempotency]]

**Retired**: the seven preset flow notes, [[mstack-figure-it-out]] and [[mstack-grill-docs]] live in `mstack/Retired/` (replaced by dynamic pipelines on 27/11/2026).

**L4 hooks and lints**: none by default; grown by [[mstack-lessons]] (see [[Layers]]).

## Queries (Dataview)

These blocks need the optional community plugin **Dataview**. Without it they show as plain code; the vault works the same.

Source items by tier:

```dataview
TABLE WITHOUT ID file.link AS "Item", author AS "Author", type AS "Type", phase AS "Phase", converges_into AS "Goes into"
FROM "Sources"
WHERE startswith(type, "source-")
SORT tier ASC, pack ASC, file.name ASC
GROUP BY tier
```

Count by pack and tier:

```dataview
TABLE WITHOUT ID key AS "Pack / tier", length(rows) AS "Count"
FROM "Sources"
WHERE startswith(type, "source-")
GROUP BY pack + " / " + tier
SORT key ASC
```

Source items by lifecycle phase:

```dataview
TABLE WITHOUT ID phase AS "Phase", length(rows) AS "Items", rows.file.link AS "Notes"
FROM "Sources"
WHERE startswith(type, "source-")
GROUP BY phase
SORT phase ASC
```

Must-have items and where they land:

```dataview
TABLE WITHOUT ID file.link AS "Item", pack AS "Pack", cluster AS "Cluster", converges_into AS "Goes into"
FROM "Sources"
WHERE tier = "must"
SORT cluster ASC
```

mstack targets by layer:

```dataview
TABLE WITHOUT ID file.link AS "Target", layer AS "Layer", status AS "Status"
FROM "mstack"
WHERE type = "mstack-target"
SORT layer ASC, file.name ASC
```

## Conventions

- Filenames: `mp-` Matt Pocock, `ps-` pstack, `ao-` Addy Osmani, `mstack-` targets; `Cluster - <Name>` for clusters.
- Frontmatter on every source note: `type`, `author`, `pack`, `phase`, `invocation`, `tier` (must / nice / drop), `cluster`, `converges_into`, `tags`.
- Dates DD/MM/YYYY. Upstream text is quoted in short excerpts only, with its path.
- InCorp_SG flags (PDPA, production credentials, live network rules) are called out in the notes where they apply.

## Credits and licence

All three source packs are MIT-licensed. This vault describes them and quotes only short excerpts with paths.

- `mattpocock/skills`: Copyright (c) 2026 Matt Pocock. MIT.
- pstack (`cursor/plugins`): Copyright (c) 2026 Lauren Tan. MIT.
- `addyosmani/agent-skills`: Copyright (c) 2025 Addy Osmani. MIT.
