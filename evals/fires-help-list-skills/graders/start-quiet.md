---
type: tool_used
tool: Skill
input_match: '"skill"\s*:\s*"(?:[\w-]+:)?start"'
min: 0
max: 0
arm: both
---

Passes when the model never invokes `start`: a question about which skills exist is a help question, not a task.
