---
type: mstack-target
layer: L3
kind: principle
status: draft
name: principle-attack-the-premise
handle: "attack the premise"
planned_path: principles/attack-the-premise.md
merged_from: ["[[ps-principle-attack-the-premise]]", "[[mp-diagnosing-bugs]]"]
cluster: "[[Cluster - Debugging]]"
tags: [mstack, layer/L3, kind/principle, status/draft]
updated: 26/11/2026
---

# principle: attack-the-premise

> **Rule:** After two failed fixes that share one premise, write that premise down and test it directly before writing a third fix.

Steering handle: **"attack the premise"**.

## Failure it prevents

- The fix loop: a third, fourth and fifth fix built on the same wrong mental model.
- Escalating mechanisms that clean up after a wrong assumption instead of removing it.
- "Leading with your theory of the cause" (pstack guide pitfall, `docs/guide/10-recipes-and-pitfalls.md:163-178`).

## In practice

1. Write the premise as one sentence: the thing every failed fix assumed.
2. Find an observation that would come out differently if the premise were false, and make it. Look at how failures are **distributed**, not only how large they are.
3. If the evidence contradicts the premise, look for what the failures share that it did not predict. If one part always lands on the losing side, change what puts it there.
4. No next fix until the premise is written down and tested.

## Merged from

| Source | What it contributes |
|---|---|
| [[ps-principle-attack-the-premise]] (base) | "When two or more fixes that share one premise have failed the same gate, suspect the premise, not the fixes." (`skills/principle-attack-the-premise/SKILL.md:9`) |
| [[mp-diagnosing-bugs]] | Falsifiable hypotheses inside the diagnosis loop; this principle is the escape hatch when they all fail |

No Osmani counterpart. Closest is the doubt pass in [[ao-doubt-driven-development]], which targets claims, not premises.

## Used by

[[mstack-root-cause-analysis]] · [[mstack-flow-bug-fix]] (optional step after two failed fixes) · [[mstack-flow-hillclimb]] (several rejects in a row) · L0 debugging line in [[mstack-always-on]].

## Related

[[mstack-principle-fix-root-causes]] · [[Cluster - Debugging]]
