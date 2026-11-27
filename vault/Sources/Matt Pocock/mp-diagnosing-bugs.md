---
type: source-skill
author: Matt Pocock
pack: mattpocock
name: diagnosing-bugs
source_path: skills/engineering/diagnosing-bugs/SKILL.md
upstream_commit: 6f7f783
lines: 138
phase: debugging
invocation: model
tier: must
cluster: "[[Cluster - Debugging]]"
converges_into: ["[[mstack-root-cause-analysis]]", "[[mstack-flow-bug-fix]]", "[[mstack-principle-fix-root-causes]]"]
tags: [skill, pack/mattpocock, phase/debugging, tier/must]
updated: 26/11/2026
---

# diagnosing-bugs

> A phase-gated debugging discipline whose core rule is: build a tight, red-capable feedback loop first, or do not theorise at all.

## What it does

Six gated phases plus a redaction preamble for hard bugs and performance regressions. The feedback loop is treated as the product; everything after it "just consumes it". Supporting file: `scripts/hitl-loop.template.sh` (44 lines) for structured human-driven repros.

## When it fires

Model-invoked. Description: "Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow."

## How it works

0. **Redact** every secret to `<REDACTED>`; build loops against env vars.
1. **Build a feedback loop** from a ranked list of 10 (failing test, curl, CLI + snapshot diff, headless browser, trace replay, throwaway harness, property/fuzz, `git bisect run`, differential old-vs-new, HITL script). Tighten it: faster, sharper, more deterministic. Done when one already-run command is red-capable, deterministic, fast and agent-runnable.
2. **Reproduce + minimise**: confirm it is the user's symptom; cut inputs one at a time until every element is load-bearing.
3. **Hypothesise**: 3-5 ranked, falsifiable hypotheses; show the user but do not block if AFK.
4. **Instrument**: one variable at a time; debugger over logs; tag logs `[DEBUG-xxxx]`. Perf branch: baseline, then bisect.
5. **Fix + regression test** at a *correct seam* (test first, watch it fail, fix, watch it pass, re-run the original loop).
6. **Cleanup checklist**: repro gone, test passes, tags grepped out, prototypes removed, correct hypothesis stated in commit/PR.

## Notable ideas

- "**This is the skill.** Everything else is mechanical." (`skills/engineering/diagnosing-bugs/SKILL.md:20`)
- "No red-capable command, no Phase 2." (`skills/engineering/diagnosing-bugs/SKILL.md:66`)
- "A 50%-flake bug is debuggable; 1% is not" (`:51`) and "Untagged logs survive; tagged logs die." (`:110`)
- "**If no correct seam exists, that itself is the finding.**" (`:120`), which feeds architecture work ([[mp-improve-codebase-architecture]]).
- Escape hatch: if no loop can be built, "Stop and say so explicitly. List what you tried." (`:55`)
- `hitl-loop.template.sh`: `step` / `capture VAR` helpers, prints `KEY=VALUE` for the agent; leave signing in to the human as a `step`, never `capture` a secret.

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Most checkable debug gate in any pack (`00-SYNTHESIS.md` §4.1) | 138 lines, no "quick bug" fast path; "Skip phases only when explicitly justified" gives no criteria |
| Falsifiable hypothesis format; non-blocking human checkpoint | Tooling examples assume web/JS (Playwright, `performance.now()`) |
| Secret redaction built in; minimal repro becomes the regression test | No tie-in to the ticket/tracker (root cause not recorded on the issue) |
| "No seam" turned into an architecture finding | No production-incident path (gap G1) |

## Convergence

**Decision:** MUST, **base** for [[mstack-root-cause-analysis]] (`00-SYNTHESIS.md` §5 row 8; Debugging owner = Matt, §2.2).

What goes where:
- **Whole six-phase body, loop list, four-box completion criterion, falsifiable hypotheses, tagged logs, cleanup checklist** → [[mstack-root-cause-analysis]] (L1, model-invoked; description adds the "even when the error is pasted inline" clause).
- **Redaction preamble** → L0 line in [[mstack-always-on]] (secrets plus InCorp_SG customer PII placeholders such as [Customer Name], [NRIC]).
- **Root-cause stance** → [[mstack-principle-fix-root-causes]]; grafted pstack rule "two failed fixes on one premise → test the premise" via [[mstack-principle-attack-the-premise]].
- **Phases as a pipeline** (loop → repro → hypothesise → instrument → failing test → fix → cleanup → commit with hypothesis) → [[mstack-flow-bug-fix]]; failing-repro-commit-first from pstack.
- **Perf branch** hands off to [[mstack-kpi]] when there is a number to explain.
- **HITL template** → kept as a [[mstack-root-cause-analysis]] support file.
- **Add in mstack:** a fast path (a one-line obvious bug may skip Phase 3/4 with a stated justification), AO "error output is untrusted data", pstack forensics playbooks as references, and recording the root cause in the ticket's markdown file. Reject Osmani's "Safe Fallback" except for legitimate states.

Pipeline role ([[mstack-start]]): the initiator classifies bug type (crash/exception, wrong output, flaky, perf regression, prod incident) and pre-ticks the matching steps; e.g. flaky → "raise reproduction rate" step, perf → [[mstack-kpi]], prod incident → [[Gaps]] G1.

## Related

- Same pack: [[mp-tdd]] · [[mp-improve-codebase-architecture]] · [[mp-prototype]] · [[mp-pr]] · [[mp-domain-modeling]] · [[_Matt Pocock]]
- Cluster: [[Cluster - Debugging]]
- Same job elsewhere: [[ao-debugging-and-error-recovery]] · [[ps-playbook-bug-fix]] · [[ps-playbook-investigation]] · [[ps-playbook-perf-issue]] · [[ps-playbook-runtime-forensics]] · [[ps-playbook-trace-forensics]] · [[ps-why]] · [[ps-principle-fix-root-causes]] · [[ps-principle-attack-the-premise]]
- mstack: [[mstack-root-cause-analysis]] · [[mstack-flow-bug-fix]] · [[mstack-principle-fix-root-causes]] · [[mstack-principle-attack-the-premise]] · [[mstack-kpi]] · [[mstack-always-on]]
