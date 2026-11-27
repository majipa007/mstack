# mstack trigger evals

These cases check one thing: do the skill **descriptions alone** make the model invoke `start` (or `help`) when it should, and stay quiet when it should not? The eval sandbox loads only this plugin (no user `CLAUDE.md`, no other plugins), so nothing else nudges the model.

## Run

From the repo root:

```bash
claude plugin eval . --ablation none --runs 3 --no-publish --model claude-opus-5-5
```

- `--ablation none`: skip the no-plugin baseline arm. A baseline without `start` cannot fire it, and under `with-without` a `tool_used: Skill` grader only counts as a "plugin fired" indicator, not part of the score.
- `--runs 3`: matches each case's `runs:`; triggering is non-deterministic, so one run proves little.
- `--model`: pin it. Trigger rates differ between models, so only compare results from the same model.
- `--no-publish`: keep the HTML report local.

Useful filters: `--tag fires`, `--tag quiet`, `--case 'fires-*'`. The default `--threshold 1.0` exits 1 if any case misses in any run. The first run asks you to trust the plugin directory.

Results land in `evals/results/<timestamp>/`, which is gitignored.

## Case setup

Every case uses `runs: 3`, `max_turns: 4` and `allowed_tools: [Skill]`. With only the Skill tool, the model cannot read files or edit code, so its one real choice is whether to call `start`. Prompts carry realistic inline code or traces so that answering directly is tempting.

Graders match the Skill call's input against `"skill"\s*:\s*"(?:[\w-]+:)?start"`, which accepts both `start` and a plugin-prefixed `mstack:start`.

- `graders/fires.md`: `start` was invoked at least once.
- `graders/quiet.md`: `start` was invoked zero times (`min: 0`, `max: 0`, `arm: both`).

## Cases

| Case | Expect | What it tests |
|---|---|---|
| `fires-pasted-regression` | fires | Failing test that passed last week, with test output and source pasted; the fix looks obvious. |
| `fires-crash-trace` | fires | Python `KeyError` traceback with a terse "fix this". |
| `fires-feature-request` | fires | "Add CSV export to the reports page", a feature with no spec. |
| `fires-flaky-test` | fires | Intermittent CI failure with output pasted; tempts "add a sleep". |
| `fires-new-task-midchat` | fires | "New task: upgrade axios to v2", phrased as a switch mid-conversation. |
| `fires-infra-change` | fires | Bicep storage account with a private endpoint and DNS zone. |
| `fires-help-list-skills` | help fires, start quiet | "What skills does mstack have?" |
| `fires-help-skills-for-task` | help fires, start quiet | Which skills fit a flaky CI test, with "don't fix anything yet". |
| `quiet-plain-question` | quiet | Conceptual question (list vs tuple in Python); `start`'s gate says answer it. |
| `quiet-explain-code` | quiet | Pasted function with "what does this do?"; explaining changes nothing. |
| `quiet-one-line-specified` | quiet | Fully specified one-line rename (file, line, old and new name); `start`'s gate says do it with a `No pipeline` note. |

## Adding a case

1. Create `evals/<fires|quiet>-<slug>/prompt.md`. Allowed frontmatter keys: `name`, `description`, `tags`, `plugins`, `runs`, `model`, `max_turns`, `timeout_seconds`, `allowed_tools`, `disallowed_tools`, `append_system_prompt`, `env`. Any other key is an error. The body is the prompt.
2. Copy `graders/fires.md` or `graders/quiet.md` from an existing case of the same kind.
3. Use placeholders such as `[Customer Name]` for any personal data in prompts.
