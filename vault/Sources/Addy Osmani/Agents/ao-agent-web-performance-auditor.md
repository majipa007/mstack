---
type: source-agent
author: Addy Osmani
pack: osmani
name: web-performance-auditor
source_path: agents/web-performance-auditor.md
upstream_commit: e997ac5
lines: 184
phase: testing-verification
invocation: user-only
tier: nice
cluster: "[[Cluster - Performance]]"
converges_into: ["[[mstack-measure]]", "[[mstack-principle-explain-the-number]]"]
tags: [skill, agent, pack/osmani, phase/testing-verification, tier/nice]
updated: 26/11/2026
---

# web-performance-auditor

> Web performance persona with Quick (source-only) and Deep (measured) modes and a Metric-Honesty Rule that forbids fabricated numbers.

## What it does

The best-designed persona in the pack. Audits Core Web Vitals, loading, rendering/JS and network. Every scorecard value carries a source label (Field CrUX / Lab Lighthouse / Trace); static findings are tagged `potential impact`.

## When it fires

User-driven via `/webperf` ([[ao-command-webperf]]) or a direct request. Deliberately excluded from `/ship` because it adds noise for non-web projects.

## How it works

1. **Detect the framework and rendering model** before any framework-specific advice.
2. **Pick the mode**: Quick (no artefacts; scorecard `not measured`, findings `potential impact`) or Deep (Lighthouse/PSI/CrUX JSON, traces, or live capture via Chrome DevTools MCP).
3. Walk CWV, loading, rendering/JS, network, incl. modern APIs (`scheduler.yield()`, LoAF, Speculation Rules, bfcache, `content-visibility`) and per-framework AI anti-patterns.
4. Rate by user impact; report scorecard, summary, findings, recommendations.

## Notable ideas

- "**Never fabricate metrics.** An LLM reading static source code cannot measure real-world LCP, INP, or CLS." (`agents/web-performance-auditor.md:43`)
- "Violating this rule is worse than returning no scorecard at all." (`agents/web-performance-auditor.md:51`)
- "Do not recommend `<Image>` from `next/image` to a Vue app" (`agents/web-performance-auditor.md:55`)
- Routing by applicability: not in `/ship` because perf audits apply to web apps only (`agents/web-performance-auditor.md:183`).

## Strengths / Weaknesses

| Strengths | Weaknesses |
|---|---|
| Metric-Honesty Rule and source labels are the clearest "measured vs inferred" contract in any pack | Web-only |
| Quick vs Deep modes match available evidence | CrUX path needs an API key (`CRUX_API_KEY`) |
| Mandatory framework detection | CWV targets duplicated with [[ao-performance-optimization]] and [[ao-ref-performance-checklist]] |

## Convergence

**Decision: NICE.** The honesty rule generalises beyond web; the web audit itself stays optional.

| Part | Goes into |
|---|---|
| Never fabricate metrics; `not measured` / `potential impact` labels | [[mstack-principle-explain-the-number]] + [[mstack-measure]] reply contract |
| Source-labelled numbers | [[mstack-measure]] (every number names its source) |
| Quick vs Deep mode by evidence available | [[mstack-measure]] mode switch |
| Framework detection first | [[mstack-always-on]] spirit ("discover the stack") / [[mstack-tdd]] |
| Web audit body, modern API list | Optional web bundle (Q8) |

An API key for CrUX is a credential: store it in a secret store, never in prompts or repo files.

**Initiator step:** for "page is slow" tasks, [[mstack-start]] picks [[mstack-flow-hillclimb]] and offers this audit as an unticked Quick-mode pre-step only when no measurements exist yet.

## Related

- Same pack: [[ao-performance-optimization]] · [[ao-ref-performance-checklist]] · [[ao-command-webperf]] · [[ao-browser-testing-with-devtools]] · [[ao-agent-accessibility-auditor]] · [[_Addy Osmani]]
- Cluster: [[Cluster - Performance]]
- Other packs, same job: [[ps-benchmark-checklist]] · [[ps-principle-explain-the-number]] · [[ps-playbook-perf-issue]] · [[ps-playbook-hillclimb]]
