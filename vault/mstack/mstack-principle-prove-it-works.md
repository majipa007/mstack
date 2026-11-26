---
type: mstack-target
layer: L3
kind: principle
status: draft
name: principle-prove-it-works
handle: "prove it"
planned_path: principles/prove-it-works.md
merged_from: ["[[ps-principle-prove-it-works]]", "[[ao-ref-definition-of-done]]", "[[ps-create-verification-skill]]", "[[ps-playbook-session-pickup]]", "[[mp-diagnosing-bugs]]"]
cluster: "[[Cluster - Definition of Done]]"
tags: [mstack, layer/L3, kind/principle, status/draft]
updated: 26/11/2026
---

# principle: prove-it-works

> **Rule:** Verify against the real artefact (run it, read the value, inspect the diff). Proxies such as "it compiles", a green build, cached output or a self-report do not count.

Steering handle: **"prove it"**. Also an L0 line in [[mstack-always-on]], because it has no distinct trigger moment (synthesis §8.3, analysis/06 C2).

## Failure it prevents

- Declaring done off a green build or a typecheck.
- Reporting a result nobody observed ("should work now").
- Handing the human a check the agent could have run itself.
- Trusting an inherited claim (a subagent report, a previous session) without re-checking it.

## In practice

1. Run the change on the **matching surface** (CLI, API, UI, deployed slot). Wrong surface or "inconclusive" is not a pass: say so.
2. When a check fails, suspect the observation method before the system.
3. Script the check when you can, so it reruns. Keep its output visible to the human.
4. Label each claim **measured / inferred / guess**.
5. Re-verify inherited claims against the original goal on the real artefact before building on them.

## Merged from

| Source | What it contributes |
|---|---|
| [[ps-principle-prove-it-works]] (base) | The rule: "Proxies (file mtimes, self-reports, cached output, "it compiles") do not count." (`skills/principle-prove-it-works/SKILL.md:9`) |
| [[ao-ref-definition-of-done]] | "verified at runtime, not just compiled or typechecked" (`references/definition-of-done.md:23`) as a standing DoD line |
| [[ps-create-verification-skill]] | Verification as infrastructure: a generated `verify-<app>` check, offered by [[mstack-setup]] |
| [[ps-playbook-session-pickup]] | "A passing prior self-report is not the proof." (`skills/poteto-mode/playbooks/session-pickup.md:9`) |
| [[mp-diagnosing-bugs]] | Show the invocation and its output (redacted) as proof a command was actually run |

## Used by

Every flow's verify step ([[mstack-flow-feature]], [[mstack-flow-bug-fix]], [[mstack-flow-hillclimb]], [[mstack-flow-autonomous-run]], [[mstack-flow-visual-parity]]), [[mstack-ref-definition-of-done]], [[mstack-ref-worker]], [[mstack-handoff]] (resume side).

## Related

[[mstack-principle-explain-the-number]] · [[mstack-principle-test-behavior]] · [[Cluster - Definition of Done]] · [[Layers]]
