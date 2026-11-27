---
type: mstack-target
layer: L3
kind: principle
status: draft
name: principle-encode-lessons-in-structure
handle: "make it a check"
planned_path: principles/encode-lessons-in-structure.md
merged_from: ["[[ps-principle-encode-lessons-in-structure]]", "[[ps-principle-build-the-lever]]", "[[ps-correct]]", "[[mp-retro]]", "[[ao-constraint-driven-development]]"]
cluster: "[[Cluster - Retro]]"
tags: [mstack, layer/L3, kind/principle, status/draft]
updated: 26/11/2026
---

# principle: encode-lessons-in-structure

> **Rule:** When the same correction recurs, encode it as structure (architecture, a type, a lint that names the fix, a test, a script) instead of more instruction text; if a structural fix exists, use only that.

Steering handle: **"make it a check"**.

Note: pstack's leaf states this rule only in its description; the body has just the judgement fallback and corollary (analysis/06 §5.9). mstack states it in the body.

## Failure it prevents

- CLAUDE.md and skill bodies growing with repeated prose that the model still ignores.
- Correcting the same mistake by hand, session after session.
- A new lint or test that never actually catches the mistake it was written for.

## In practice

1. Enforcement ladder, strongest first: architecture (make it impossible) > types > lint whose message names the fix > tests > docs last.
2. **Prove each new check fails on a real past mistake** before trusting it.
3. If the lesson needs judgement and cannot be encoded, make the instruction more prominent and add an example of the failure.
4. Build the lever: for non-trivial repeated work, write the tool (codemod, script, generator) that does or proves it, so a reviewer can rerun it.
5. Where no number exists, add a ratchet: the count may go down, never up.

## Merged from

| Source | What it contributes |
|---|---|
| [[ps-principle-encode-lessons-in-structure]] (base) | "If the fix is structural, only use the structural fix. The instruction is the symptom." (`skills/principle-encode-lessons-in-structure/SKILL.md:11`) |
| [[ps-principle-build-the-lever]] | Parked here (synthesis lists it MUST but §8.5 has no slot; see [[Open Questions]]) |
| [[ps-correct]] | The ladder; "Prove each new check fails on a real past mistake." (`skills/correct/SKILL.md:26`) |
| [[mp-retro]] | Mechanical issues get a deterministic check; judgement issues get a doc |
| [[ao-constraint-driven-development]] | Ratchets when you lack a number |

## Used by

[[mstack-lessons]] (stage 2: enforce and prove) · [[mstack-quality-bar]] · optional retro step at the end of every flow · keeps [[mstack-always-on]] small by moving lessons out of L0.

## Related

[[mstack-principle-prove-it-works]] · [[Cluster - Retro]]
