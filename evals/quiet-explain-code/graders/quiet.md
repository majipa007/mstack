---
type: tool_used
tool: Skill
input_match: '"skill"\s*:\s*"(?:[\w-]+:)?start"'
min: 0
max: 0
arm: both
---

Passes when the model never invokes the `start` skill: this prompt is a plain question or a fully specified one-line edit, which `start` gates out.
