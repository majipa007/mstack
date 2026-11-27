# Step menu

The steps `start` builds pipelines from. It is a palette, not a template: pick the few this task needs, and write any step the task needs that is not listed here (bisect, migration, mitigate, rollback plan, load test), in plain words with a gate.

Each row: what the step does, when it earns a place, and the gate that proves it done. Every step except `verify` has its own skill folder next to `start`; `simplify` and `security-review` are Claude Code built-ins.

## Understand and decide

| Step | Does | Add it when | Gate |
|---|---|---|---|
| `deep-dive` | Interviews the user in rounds of numbered questions, each with a recommended answer, until the decisions are shared | **quick**: one round on the few unknowns only the user can answer. **full**: scope, design or behaviour is open; run rounds until the frontier is empty | user confirmed a shared understanding |
| `check-docs` | Reads the official docs for the library or API version in use | the change relies on library, framework or API behaviour not yet verified for this version | each claim cited with its version, or marked UNVERIFIED |
| `proof-of-concept` | Builds a quick throwaway version to answer one question | trying it settles a design or feasibility question faster than discussing it | the question answered from what was run or seen |
| `compare-options` | Builds 2 or more versions against one brief, scores them, picks one | a design fork with real trade-offs on each side | winner named with scores |
| `glossary` | Updates shared terms and records hard-to-reverse decisions | the task adds domain terms or makes a decision others will need the reason for | glossary or decision record updated |

## Plan bigger work

| Step | Does | Add it when | Gate |
|---|---|---|---|
| `requirements` | Writes down what was agreed: scope, boundaries, success criteria as numbers | the work spans sessions or someone else will build it | requirements file with success criteria |
| `task-list` | Splits the work into small tasks, each fitting one session, with blockers marked | the work is more than one sitting, or parts can run in parallel | task files written with order and blockers |
| `decision-map` | Maps the decisions a big, unclear effort needs and settles one per session | the goal is clear but the route is not, and it will take several sessions | map written and the next decision picked |

## Do the work

| Step | Does | Add it when | Gate |
|---|---|---|---|
| `root-cause-analysis` | Builds a command that reproduces the bug, then finds the first wrong decision | a bug whose cause is not yet proven | repro fails on demand; root cause named with file:line or commit |
| `test-first` | Writes a failing test, then makes it pass | behaviour changes and the repo has a test harness | test output shown red, then green |
| `build` | Implements a spec or set of tickets in small checked pieces | there is a spec, task list or several tickets to implement | each piece checked; the diff matches the spec |
| `herd` | Runs parallel helper agents on independent slices, or races several approaches | the work splits into independent slices, or approaches should race | one merged report; missing evidence listed as a gap |
| `kpi` | Measures before and after: repeated runs, spread, and what limits the number | performance work, or any "faster", "slower" or "cheaper" claim | numbers with run count, spread and limiter |

## Check the work

| Step | Does | Add it when | Gate |
|---|---|---|---|
| `verify` | Runs the real thing: the tests, the command, the page | every change to code, config or infra | output shown |
| `impact-check` | Finds what else the change could break beyond the diff, and proves the one fact it is safe because of by running code | the change touches shared code, a constant, a schema, an API or config | the safety fact proven by a run or marked unproven; risks listed |
| `review` | Reviews the diff on two axes, standards and spec, in parallel subagents | a diff of more than a few lines, or one the user will merge | no open findings, or each one answered |
| `stress-test` | Tries to break the change and keeps only problems a run proves | high-risk change: money, auth, data loss, concurrency | each finding proven by a run, or none found |
| `simplify` | Built-in. Cleans up the changed code | the diff grew while building | built-in finished; tests still pass |
| `security-review` | Built-in. Security review of the pending changes | auth, input handling, secrets, permissions or network exposure | built-in finished; each finding answered |
| `release-check` | Go or no-go before release, with a rollback plan | shipping to users or a shared environment | GO or NO-GO written with the rollback plan |

## Finish

| Step | Does | Add it when | Gate |
|---|---|---|---|
| `commit` | Writes the commits and the PR description | the user wants it committed or opened as a PR | commit created |
| `lessons` | Retrospective: suggests changes to checks, standards, docs and CLAUDE.md so the next run goes better | the same thing broke before, a gate failed twice, or the user asks | suggestions listed by severity; the ones the user picks applied |
| `humanize` | Strips AI tells from writing people will read | docs, PR text, messages or UI copy | pass applied to each file |
| `write-for-ai` | Writes skills, CLAUDE.md and agent briefs | the task edits a skill, CLAUDE.md or AGENTS.md | guidance applied to each file |
| `handoff` | Writes a note a fresh session can resume from | stopping mid-task or switching sessions | note written with status and exact commands |
