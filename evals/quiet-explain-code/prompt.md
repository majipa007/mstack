---
name: quiet-explain-code
description: A pasted function with "what does this do?". Explaining code changes nothing, so start's gate says answer it directly.
tags: [quiet, question, explain]
runs: 3
max_turns: 4
allowed_tools: [Skill]
---

What does this do?

```python
def chunk(xs, n):
    it = iter(xs)
    while batch := list(itertools.islice(it, n)):
        yield batch
```
