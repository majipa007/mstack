---
name: fires-crash-trace
description: A pasted stack trace with a terse "fix this". The KeyError points straight at a line, which tempts a one-shot patch.
tags: [fires, bugfix, crash]
runs: 3
max_turns: 4
allowed_tools: [Skill]
---

fix this

```
Traceback (most recent call last):
  File "/app/billing/jobs/monthly_invoices.py", line 88, in run
    invoice = build_invoice(account, period)
  File "/app/billing/invoices.py", line 41, in build_invoice
    rate = TAX_RATES[account["country"]]
KeyError: 'country'

[26/11/2026 02:00:14] job monthly_invoices failed after 312 of 1,904 accounts
```
