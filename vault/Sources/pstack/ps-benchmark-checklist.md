---
type: source-skill
author: Lauren Tan
pack: pstack
name: benchmark-checklist
source_path: skills/benchmark-checklist/SKILL.md
upstream_commit: b1fbf4b
lines: 39
phase: testing-verification
invocation: user-only
tier: must
cluster: "[[Cluster - Performance]]"
converges_into: ["[[mstack-measure]]", "[[mstack-principle-explain-the-number]]", "[[mstack-flow-hillclimb]]", "[[mstack-commit-and-pr]]"]
tags: [skill, pack/pstack, phase/testing-verification, tier/must]
updated: 26/11/2026
---

# benchmark-checklist

> Vet any performance number (limiter, tuning, limits, errors, repeatability, relevance, and whether the work even happened) before you report or act on it.

## What it does

A seven-question gate for perf claims: PR before/after numbers, regression claims, hillclimb harnesses, library or config choices. Verdict first; "inconclusive" is a legal answer.

## When it fires

- `disable-model-invocation: true`. `/benchmark-checklist`, or the router: "A number you measured → **benchmark-checklist**." (`skills/poteto-mode/SKILL.md:26`)
- Called by `perf-issue` (vet the baseline, `:5`) and `hillclimb` (vet the harness before freezing, `:8`).

## How it works

1. Write the claim you expect to ship ("export is 30% faster at p50 on the 60k-row dataset").
2. Read the measurement script; check `uptime` and `nproc`; interleave sides if the box is busy.
3. Answer: (1) why not double? name the limiter; (2) was each side tuned like production? (3) did it break limits? (Amdahl arithmetic); (4) did it error? (5) does it reproduce? (≥5 alternating runs, median and range); (6) does it matter end to end? (7) did the work even happen?
4. Ballpark mode: one run, still check 4 and 7, say it is one run. Never for a choice between options.
5. Report verdict first (faster / slower / no measurable difference / inconclusive), number with unit, run count, range and limiter. One primary number in a PR body.

## Notable ideas

- "**Why not double?** Name the limiter." (`skills/benchmark-checklist/SKILL.md:21`)
- "Removing a piece that takes 10% of the run can make the run at most about 11% faster." (`skills/benchmark-checklist/SKILL.md:23`)
- "Lazy code (generators nobody iterates, promises nobody awaits, results the JIT can discard) and timeouts produce numbers for work that never happened." (`skills/benchmark-checklist/SKILL.md:27`)
- "A choice between options is never a ballpark." (`skills/benchmark-checklist/SKILL.md:11`)

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Compact, expert, checkable; no equivalent in the other packs | Linux-centric tools (`pidstat`, `strace`) |
| "Inconclusive" verdict stops false wins | No script support |
| Tuning question catches config-vs-implementation comparisons | Only matters when numbers are in play |

## Convergence

**Decision: MUST. Whole checklist becomes the core of model-invoked [[mstack-measure]] (L1).** Synthesis cluster 17: PS benchmark-checklist + explain-the-number + hillclimb, with Osmani's MEASURE → IDENTIFY → FIX → VERIFY → GUARD loop and keep/revert ledger.

- Into [[mstack-measure]]: the claim-first step, all seven questions, ballpark rules, verdict-first report format, "inconclusive" conditions. Description fires on "X% faster", benchmark or eval numbers, even when pasted inline.
- Into [[mstack-principle-explain-the-number]]: "name the limiter" and "a result past a limit measured something else".
- Into [[mstack-flow-hillclimb]]: vet the harness with the checklist before freezing it; frozen harness prints error and work counts so each keep/revert checks questions 4 and 7.
- Into [[mstack-commit-and-pr]]: "one primary number in the PR body, runs and range in a linked artefact".
- Initiator: any task classified as perf gets "baseline vetted by measure" as a fixed (non-removable) first step, and "re-measure before claiming" as the last.
- Windows/Azure note: add `Get-Counter` / Azure Monitor equivalents next to the Linux tools.

## Related

- pstack: [[ps-principle-explain-the-number]], [[ps-playbook-hillclimb]], [[ps-playbook-perf-issue]], [[ps-show-me-your-work]], [[ps-principle-build-the-lever]]
- Cluster: [[Cluster - Performance]]
- Matt Pocock: [[mp-diagnosing-bugs]] (perf branch)
- Addy Osmani: [[ao-performance-optimization]], [[ao-ref-performance-checklist]], [[ao-command-webperf]], [[ao-agent-web-performance-auditor]]
- mstack: [[mstack-measure]], [[mstack-principle-explain-the-number]], [[mstack-flow-hillclimb]], [[mstack-diagnose]]
