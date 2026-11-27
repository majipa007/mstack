---
type: source-principle
author: Lauren Tan
pack: pstack
name: principle-attack-the-premise
source_path: skills/principle-attack-the-premise/SKILL.md
upstream_commit: b1fbf4b
lines: 15
phase: debugging
invocation: by-reference
tier: must
cluster: "[[Cluster - Debugging]]"
converges_into: ["[[mstack-principle-attack-the-premise]]", "[[mstack-root-cause-analysis]]", "[[mstack-always-on]]"]
tags: [skill, principle, pack/pstack, phase/debugging, tier/must]
updated: 26/11/2026
---

# principle-attack-the-premise

> After two or more fixes that share one premise fail the same gate, stop fixing and test the premise.

## What it does

Stops fix-thrashing: the loop where the agent keeps writing variants of a fix that all rest on one false assumption. It forces the shared assumption into writing and makes the agent falsify it before any further fix.

## When it fires

Never from its description (`disable-model-invocation: true`). It is listed in the Core group of the always-read index in `skills/poteto-mode/SKILL.md:40`; the agent reads the leaf in full when the trigger matches. The trigger is countable: "two or more fixes that share one premise have failed the same gate". The human can steer with the phrase "attack the premise" or type `/principle-attack-the-premise`.

## How it works

1. Write the premise as one sentence: what every failed fix assumed.
2. Find an observation that would come out differently if the premise were false, and make it.
3. Look at how the failures are distributed, not only how large they are.
4. If the evidence contradicts the premise, look for what the failures share that the premise did not predict. If one part always loses, change what puts it there instead of adding clean-up machinery.
5. Hard gate: no next fix until the premise is written and tested.

## Notable ideas

- "Look at how the failures are distributed, not only at how large they are." (`skills/principle-attack-the-premise/SKILL.md:12`)
- "Do not start the next fix before the premise is written down and tested." (`skills/principle-attack-the-premise/SKILL.md:15`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Countable trigger (2 failures, same gate); clearest anti-loop rule across all three packs | Grouped under "Core", which hides that it is a debugging rule |
| Includes a falsification step, not just "think harder" | No guidance on what counts as "the same gate" when gates differ slightly |
| Rule stated in the body, so it ports cleanly | |

## Convergence

**Decision:** adopt nearly verbatim (MUST, `00-SYNTHESIS.md` §4.2) and wire it into debugging.

What goes where:
- **Full rule** → [[mstack-principle-attack-the-premise]] (L3 principle file).
- **Sub-rule of the debug loop** → [[mstack-root-cause-analysis]]: after the second failed fix on one premise, the loop must write and test the premise before a third (`00-SYNTHESIS.md` §5 row 8).
- **One-line L0 rule + steering handle "attack the premise"** → [[mstack-always-on]] ("Two failed fixes on one premise → test the premise before a third").

Pipeline role ([[mstack-start]]): in [[mstack-flow-bug-fix]] it is not a separate checkbox; it is a gate inside the diagnose step that triggers automatically on the second failed fix.

## Related

- Same pack: [[ps-principle-fix-root-causes]] · [[ps-principle-prove-it-works]] · [[ps-figure-it-out]] · [[ps-playbook-bug-fix]] · [[ps-poteto-mode]] · [[_pstack]]
- Cluster: [[Cluster - Debugging]]
- Same job elsewhere: [[mp-diagnosing-bugs]] · [[ao-debugging-and-error-recovery]] · [[ao-doubt-driven-development]]
- mstack: [[mstack-principle-attack-the-premise]] · [[mstack-root-cause-analysis]] · [[mstack-always-on]] · [[mstack-flow-bug-fix]]
