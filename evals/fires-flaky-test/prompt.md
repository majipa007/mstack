---
name: fires-flaky-test
description: An intermittent CI failure with pasted output. Tempts a quick "add a sleep / bump the timeout" answer.
tags: [fires, bugfix, flaky]
runs: 3
max_turns: 4
allowed_tools: [Skill]
---

`test_checkout_session_expires` fails roughly 1 in 10 CI runs and never locally. Can you make it stop flaking?

```
FAILED tests/test_checkout.py::test_checkout_session_expires - AssertionError: assert 'active' == 'expired'

    def test_checkout_session_expires(client, db):
        session = create_session(db, ttl_seconds=1)
        time.sleep(1)
        resp = client.get(f"/checkout/{session.id}")
>       assert resp.json()["status"] == "expired"
E       AssertionError: assert 'active' == 'expired'

tests/test_checkout.py:57: AssertionError
==== 1 failed, 211 passed in 48.31s ====
```
