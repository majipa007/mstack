---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: improve-codebase-architecture
source_path: skills/engineering/improve-codebase-architecture/SKILL.md
upstream_commit: 6f7f783
lines: 71
phase: design
invocation: user-only
tier: nice
cluster: "[[Cluster - Architecture]]"
converges_into: ["[[mstack-domain-model]]", "[[mstack-start]]"]
tags: [skill, pack/mattpocock, phase/design, tier/nice]
updated: 26/11/2026
---

# improve-codebase-architecture

> Scans a codebase for **deepening opportunities**, renders them as a visual HTML report with before/after diagrams, then grills through the one the user picks.

## What it does

A codebase-health survey. It finds shallow modules worth consolidating, ranks them (`Strong` / `Worth exploring` / `Speculative`), and hands the chosen one to a grilling loop that updates the glossary and ADRs. Supporting file `HTML-REPORT.md` (123 lines) holds the report scaffold and diagram patterns.

## When it fires

User-only. The router positions it "whenever you have a spare moment", and as the follow-up when a retro finds a bug had no good seam to lock it down.

## How it works

1. **Scope before you scan (YAGNI):** take the user's direction, or find hot spots from `git log --oneline`.
2. Read the glossary and ADRs; spawn a fresh-context exploration subagent to note friction (bouncing between small modules, shallow interfaces, test-only extractions, seam leaks, untested areas) and apply the deletion test.
3. Write a self-contained HTML report to the OS temp dir: one card per candidate (Files, Problem, Solution, Benefits, Before/After diagram, strength badge) plus a Top recommendation. Do not propose interfaces yet.
4. Grilling loop on the chosen candidate; glossary updated inline; offer an ADR when the user rejects a candidate for a load-bearing reason; design-it-twice for alternative interfaces.

## Notable ideas

- "put extra weight on the parts of the codebase that have recently changed" (`skills/engineering/improve-codebase-architecture/SKILL.md:20`)
- Rejected candidate → ADR "so future architecture reviews don't re-suggest it" (`skills/engineering/improve-codebase-architecture/SKILL.md:70`)
- "If the diagram needs a paragraph to be understood, redraw the diagram." (`skills/engineering/improve-codebase-architecture/HTML-REPORT.md:55`)
- Wins in glossary terms; "Don't write *"easier to maintain"* or *"cleaner code"*" (`skills/engineering/improve-codebase-architecture/HTML-REPORT.md:121`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Hot-spot scoping from git history | No quantitative signal (churn x complexity, coverage) |
| Closed loop: rejected idea becomes an ADR | Report loads Tailwind and Mermaid from CDNs with `securityLevel: "loose"` (`HTML-REPORT.md:13-16`) |
| Visual before/after per candidate | Report in temp dir is ephemeral |
| Vocabulary discipline in the output | Heavy for small repos |

## Convergence

**Decision:** NICE. The draft mstack lineup has **no dedicated command** for it. Closest home: a survey mode inside [[mstack-domain-model]], reached through an "architecture upkeep" task type in [[mstack-start]]. Whether it deserves its own L2 command is open (logged in [[Gaps]]).

**What goes where:**

| Part | Target |
|---|---|
| Hot-spot scoping, friction checklist, deletion test, strength badges | [[mstack-domain-model]] reference (`deepening-survey.md`) |
| Fresh-context exploration subagent | Same; brief starts with the [[mstack-ref-worker]] pointer |
| Rejected candidate → ADR | [[mstack-domain-model]] ADR rule |
| Grilling loop on the pick | [[mstack-grilling]] |
| Alternative interfaces | Design-it-twice reference, or [[mstack-arena]] for a real bake-off |
| Task type "architecture upkeep" with default steps: survey → pick → grill → spec/tickets | [[mstack-start]] |
| CDN HTML report with loose Mermaid | [[Dropped]]; use a markdown report with inline diagrams, or an offline HTML file with no external scripts |

## Related

- Same pack: [[mp-codebase-design]] · [[mp-domain-modeling]] · [[mp-grill-with-docs]] · [[mp-retro]] · [[mp-ask-matt]]
- Cluster: [[Cluster - Architecture]]
- Same job elsewhere: [[ps-architect]] · [[ps-arena]] · [[ps-playbook-refactoring]] · [[ao-code-simplification]] · [[ps-principle-minimize-reader-load]]
- Pack overview: [[_Matt Pocock]]
