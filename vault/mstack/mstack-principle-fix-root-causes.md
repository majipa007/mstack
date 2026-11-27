---
type: mstack-target
layer: L3
kind: principle
status: draft
name: principle-fix-root-causes
handle: "root cause"
planned_path: principles/fix-root-causes.md
merged_from: ["[[ps-principle-fix-root-causes]]", "[[ps-playbook-bug-fix]]", "[[mp-diagnosing-bugs]]", "[[ao-debugging-and-error-recovery]]"]
cluster: "[[Cluster - Debugging]]"
tags: [mstack, layer/L3, kind/principle, status/draft]
updated: 26/11/2026
---

# principle: fix-root-causes

> **Rule:** Fix the first place the system went wrong, not the place the symptom surfaced. A guard is a fix only when the state it handles is legitimate.

Steering handle: **"root cause"**.

## Failure it prevents

- Symptom patches: guards, retries, swallowed errors, clamped values, discarded state that hide the bug.
- "Belt-and-suspenders" edits that ride along with the real fix and never get removed.
- Fixing one instance while the same fault sits elsewhere.

## In practice

1. Reproduce first. Ask "why" until the answer is a wrong decision in the code. When stuck, instrument and read the real state.
2. **Legitimacy test:** is the triggering state one the system should handle? Yes: handle it where the code broke. No: a check there hides the bug, so find what produced the state.
3. When evidence refutes a hypothesis, revert everything it motivated. The smallest change the evidence justifies ships.
4. Fix the pattern, not the instance: search for every place with the same fault.
5. If the deciding fact took a deep dig, propose the cheap, always-on signal that would have shown it at first look.

## Merged from

| Source | What it contributes |
|---|---|
| [[ps-principle-fix-root-causes]] (base) | The rule and legitimacy test: "A guard is a fix only when the state it handles is legitimate." (description, `skills/principle-fix-root-causes/SKILL.md:3`) |
| [[ps-playbook-bug-fix]] | "Belt-and-suspenders that "might help" is a hypothesis, not a fix." and revert-what-it-motivated (`playbooks/bug-fix.md:5`) |
| [[mp-diagnosing-bugs]] | Reproduce-first gate that this principle assumes |
| [[ao-debugging-and-error-recovery]] | Error output is untrusted data. Its "Safe Fallback Patterns" (`skills/debugging-and-error-recovery/SKILL.md:214`) are **rejected** except for legitimate states (synthesis §5 row 8) |

## Used by

[[mstack-root-cause-analysis]] · [[mstack-flow-bug-fix]] · L0 debugging line in [[mstack-always-on]] · [[mstack-review]] (Correctness axis flags swallowed errors).

## Related

[[mstack-principle-attack-the-premise]] · [[mstack-principle-prove-it-works]] · [[Cluster - Debugging]]
