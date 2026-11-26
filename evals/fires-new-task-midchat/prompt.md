---
name: fires-new-task-midchat
description: A "new task" switch phrased as if mid-conversation, asking for a dependency major-version upgrade.
tags: [fires, upgrade, new-task]
runs: 3
max_turns: 4
allowed_tools: [Skill]
---

Thanks, that last bit is sorted. New task: upgrade axios to v2 in the web client. We're on 1.7.9 and use interceptors for auth refresh in `src/api/http.ts`.
