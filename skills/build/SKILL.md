---
name: build
description: "Implement a piece of work based on a spec or set of tickets. Use when the user types /mstack:build or asks to build or implement a spec or tickets. Origin: Matt Pocock's implement."
disable-model-invocation: true
---

# Build

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Call the Skill tool with "mstack:test-first" where possible, at pre-agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, call the Skill tool with "mstack:review" to review the work.

Commit your work to the current branch.
