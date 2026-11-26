---
name: fires-feature-request
description: A short feature request with no spec. The model should plan the feature, not start writing a component.
tags: [fires, feature]
runs: 3
max_turns: 4
allowed_tools: [Skill]
---

Add CSV export to the reports page. Put an "Export CSV" button next to the existing "Print" button in `src/pages/Reports.tsx`, and it should export whatever rows the current filters show.
