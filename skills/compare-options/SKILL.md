---
name: compare-options
description: "Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use for /mstack:compare-options, 'compare options', 'arena this', 'throw it in the arena', or when one attempt at a non-trivial artifact would lock in the wrong shape. Origin: pstack's arena."
disable-model-invocation: true
---

# Compare options

Open a todolist with one entry per phase (Frame, Fan out, Cross-judge, Pick, Graft, Verify) before launching anything.

## Phase A: Frame

Every candidate gets the same prompt, so the prompt is the contract.

1. State the artifact each candidate is producing.
2. Derive the rubric, 3-6 concrete gradeable criteria for what success looks like on *this* task. It is the picker's tool in Phase D. Candidates only see the task.
3. Pick the runners, by default three: one on `model: "fable"` with `effort: "high"`, one on `model: "opus"` with `effort: "high"`, and one on the parent model (omit `model` and spawn `general-purpose`). If the Agent tool rejects a model, use the nearest valid model or drop the seat, keep at least two runners, and say so. Spawn more for multiple design directions, and repeat one model when the work is generation-bound, not judgment-sensitive. Runners keep their listed effort level.
4. Give each candidate its own output location (a git worktree where possible, otherwise `/tmp/compare-options-<slug>/candidate-<n>/`).

## Phase B: Fan out

Spawn all N subagents in one message, in the background, each with the task, the path to the shared grounding, its own output path, and instructions to produce the artifact and a short rationale naming the alternatives it considered and what it rejected.

If a candidate produces no output, proceed with N-1 and note the dropout.

## Phase C: Cross-judge

After all Phase B candidates complete, spawn one readonly judge on a model from a vendor other than the parent's. Fable counts as Claude for that check. The Agent tool offers only Claude models, so when the parent is a Claude model, skip the judge and say so. While you read in Phase D, the judge scores each candidate, by path label, on each rubric criterion and recommends a base.

## Phase D: Pick a base

Read every candidate end to end before picking. Score each against the rubric criterion by criterion, not on holistic feel, and compare with the cross-judge when Phase C ran one. Agreement on the base confirms the pick. Disagreement means one of you is biased or the rubric was ambiguous. Read both rationales before deciding.

Pick the base a future maintainer can extend most easily without breaking invariants. When two feel tied, prefer the cleaner boundary or smaller API: bias to deletion and the smallest change that solves the problem.

## Phase E: Graft

Walk each losing candidate once more for what is worth porting into the base, usually one or two things per candidate, not most of it. Fold each graft in by hand, redesigning as if it had been part of the base from the start, so the result stays coherent under one mental model. Don't paste mechanically.

If the candidates converge on one shape, that is strong agreement. Note it and ship the consensus shape. No graft is needed. If they wildly diverge, Phase A was under-specified. Reframe and re-run rather than averaging the divergence.

## Phase F: Verify

Verify the synthesized artifact like any other output, by checking the real thing directly: run it, read the actual value, inspect the diff. Proxies such as self-reports or "it compiles" do not count. If verification finds a problem the compare-options run missed, either Phase A was wrong (re-frame and re-run) or a candidate caught it and you missed the graft (go back to Phase E). Don't paper over it.

## Outputs

One synthesized artifact, with a short synthesis note alongside naming the base and why, the cross-judge's verdict or that Phase C skipped the judge, each graft with its source candidate, what was rejected and why, any convergence or dropouts, and the verification result.
