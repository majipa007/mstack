---
type: mstack-target
name: mstack-kpi
aliases: [kpi, measure, mstack-measure]
formerly: mstack-measure
layer: L1
status: built
invocation: user-only
sources: ["[[ps-benchmark-checklist]]", "[[ps-principle-explain-the-number]]", "[[ps-playbook-hillclimb]]", "[[ps-playbook-perf-issue]]", "[[ps-playbook-eval]]", "[[ps-playbook-trace-forensics]]", "[[ao-performance-optimization]]", "[[ao-ref-performance-checklist]]"]
cluster: "[[Cluster - Performance]]"
tags: [mstack, layer/L1, status/built, phase/testing-verification]
updated: 27/11/2026
---

> [!note] User-only since 30/11/2026
> Only `start` and `help` are model-invoked, so mstack never takes a request from another skill pack. Run it as `/mstack:kpi` or as a `start` step.

# mstack-kpi

> Vet any measured number before reporting or acting on it: name the limiter, check the arithmetic bound, run both sides at least five times alternating, and confirm the work actually happened.

*Formerly `measure`. Origin: pstack's benchmark-checklist, pstack's principle explain-the-number, pstack's playbook hillclimb, pstack's playbook perf-issue and others.*

> [!success] Built 27/11/2026
> A close port of `pstack/skills/benchmark-checklist/SKILL.md`, in `skills/kpi/`. Every change from upstream is listed in `UPSTREAM.md`. The wider merge this note describes is not in the built skill; it stays as a future option.

## Purpose

pstack's measurement checks are the strictest in any pack; Osmani supplies the improvement loop and ledger around them. "Explain the number" is the principle; this is the procedure. Long improvement runs use [[mstack-flow-hillclimb]].

## Fires on / stays quiet on

| Fires on | Stays quiet on |
|---|---|
| "X% faster", "p95 dropped", a benchmark or eval result | "make it fast" with no number yet ([[mstack-root-cause-analysis]] perf branch) |
| Comparing two options by a number | Correctness bugs |
| Before claiming a perf win in a PR | Ballpark curiosity with no decision riding on it |

**Draft description:** "Vet performance and eval numbers before they are reported or acted on. Use when a benchmark, timing, percentage gain or eval score appears, even when the number is pasted inline and looks convincing. The skill names the limiter and repeats the run before any claim, never reports a single run alone."

## Built from

| Role | Source | What moves |
|---|---|---|
| Base | [[ps-benchmark-checklist]] | Seven questions; "Removing a piece that takes 10% of the run can make the run at most about 11% faster." (`PS/skills/benchmark-checklist/SKILL.md:23`); ≥5 alternating runs; "inconclusive" verdict rules |
| Principle | [[ps-principle-explain-the-number]] | "Why not double? Name the limiter" → [[mstack-principle-explain-the-number]] |
| Flow | [[ps-playbook-hillclimb]] | One change, one measurement, keep or revert; frozen harness → [[mstack-flow-hillclimb]] |
| Graft | [[ps-playbook-perf-issue]] | Seven mantras, cheapest first ("Don't do it" ... "Do it cheaper") |
| Graft | [[ps-playbook-eval]] | Blinding rules for eval numbers (closest target) |
| Graft | [[ao-performance-optimization]] | MEASURE → IDENTIFY → FIX → VERIFY → GUARD; keep/revert ledger; "Neutral is a revert"; correctness gates the metric |
| Reference | [[ao-ref-performance-checklist]], [[ps-playbook-trace-forensics]] | Web perf checklist; reading traces |

## Steps sketch

1. Write the claim you would ship ("export is 30% faster at p50 on the 60k-row dataset").
2. Read the measurement script; check machine load (`uptime`, core count).
3. Seven questions: why not double, was it tuned, does it break a limit, did it error, does it reproduce, does it matter end to end, did the work happen.
4. Run each side ≥5 times alternating; report median and range.
5. Verdict first: confirmed, refuted or inconclusive.
6. Improvement work: MEASURE → IDENTIFY (mantras in order) → FIX → VERIFY → GUARD, one ledger row per attempt, neutral means revert.
7. Many attempts → hand over to [[mstack-flow-hillclimb]].

## Open questions

1. L1 or not (Q3 borderline)? Perf numbers are rare in some repos.
2. Ledger format: `decision.tsv` (pstack) or a Markdown table?
3. Windows / .NET tooling equivalents for `uptime` and `nproc` (G9).

## Related

[[Cluster - Performance]] · [[mstack-flow-hillclimb]] · [[mstack-root-cause-analysis]] · [[mstack-principle-explain-the-number]] · [[ao-agent-web-performance-auditor]] · [[ao-command-webperf]]
