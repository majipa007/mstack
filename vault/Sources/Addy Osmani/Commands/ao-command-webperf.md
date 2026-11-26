---
type: source-command
author: Addy Osmani
pack: osmani
name: /webperf
source_path: .claude/commands/webperf.md
upstream_commit: e997ac5
lines: 33
phase: domain-specific
invocation: user-only
tier: nice
cluster: "[[Cluster - Performance]]"
converges_into: ["[[mstack-measure]]", "[[mstack-principle-explain-the-number]]", "[[Dropped]]"]
tags: [skill, command, pack/osmani, phase/domain-specific, tier/nice]
updated: 26/11/2026
---

# /webperf

> Single-persona web performance audit: Deep mode when real measurements exist (Lighthouse, PSI, CrUX, trace, DevTools MCP), Quick mode from source otherwise, with every unmeasured finding labelled "potential impact".

## What it does

Spawns [[ao-agent-web-performance-auditor]] with the files, artefacts, URL and expected mode. Unlike most commands it names no skill; the persona carries the procedure. Web apps only: "Do not use it for utility libraries, CLIs, or server-only code" (`.claude/commands/webperf.md:6`).

## When it fires

Only when the user types `/webperf` (`disable-model-invocation: true`).

## How it works

1. **Pick the mode.** Deep if any of: Lighthouse JSON, PSI JSON, CrUX response (needs `CRUX_API_KEY` or `GOOGLE_API_KEY`), DevTools trace, live URL plus the chrome-devtools MCP, or the DevTools MCP CLI. Otherwise Quick.
2. **Spawn the persona**, passing scope, artefact paths or pasted JSON, target URL, and the expected mode so missing Deep inputs get surfaced.
3. **Return the report as-is:** scorecard (sourced values only), ranked findings, positives, recommendations. No merge step.

## Notable ideas

- Quick mode honesty: the agent "labels every finding as `potential impact`" (`.claude/commands/webperf.md:18`).
- Passing the expected mode so the persona can say what is missing (`.claude/commands/webperf.md:27`).
- Not part of `/ship`'s fan-out: `.claude/commands/ship.md:14-18` spawns only code-reviewer, security-auditor and test-engineer, so the web-perf persona is reached only via `/webperf`. (`docs/comparison.md:54` wrongly lists `web-performance-auditor` among `/ship`'s personas; upstream gives no stated reason for the exclusion.)

## Strengths / Weaknesses

- **Strengths:** the measured-vs-inferred split is the best "don't fabricate numbers" rule in the pack.
- **Weaknesses:** web-only; depends on external tools and an API key. The CrUX path sends URLs to a Google API (third-party sharing; only public URLs, never internal hostnames or customer data, PDPA review if in doubt). Overlaps with [[ao-performance-optimization]].

## Convergence

**Decision:** command and persona parked with the optional web bundle (synthesis Q8). Its honesty rule converges into [[mstack-measure]].

| Part | Goes to |
|---|---|
| Measured vs `potential impact` labelling; source label on every number | [[mstack-measure]] and [[mstack-principle-explain-the-number]] |
| Quick / Deep mode selection by available evidence | [[mstack-measure]] (state which evidence exists before claiming) |
| Persona, Lighthouse / CrUX tooling | [[Dropped]] (parked, web bundle) |

**Initiator role:** a "perf" task type routes to [[mstack-flow-hillclimb]]; for a web front end the initiator may offer a "web vitals audit" checkbox only if the web bundle is installed.

## Related

- Same pack: [[ao-agent-web-performance-auditor]] · [[ao-performance-optimization]] · [[ao-ref-performance-checklist]] · [[ao-browser-testing-with-devtools]] · [[ao-command-a11y]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Performance]]
- Other packs: [[ps-benchmark-checklist]] · [[ps-principle-explain-the-number]] · [[ps-playbook-hillclimb]] · [[ps-playbook-perf-issue]] · [[mp-diagnosing-bugs]]
