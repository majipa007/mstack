# Flow format

A **flow** is a markdown file describing the default pipeline for one kind of task. `start` reads it, tailors it to the task, and shows it to the user for approval. See [flows/bugfix-regression.md](flows/bugfix-regression.md) for a complete flow.

## Frontmatter

All six keys are required, in this order:

| Key | Rule |
|---|---|
| `id` | Matches the filename, kebab-case |
| `kind` | One of `bug`, `feature`, `refactor`, `upgrade`, `spike`, `infra`, `docs`, `review`, `quick` |
| `title` | One line: name — when it applies |
| `when` | List of signals that select this flow, one per `  - ` line |
| `not_when` | List of signals that point to a neighbour flow. Each item ends in ` → <flow-id>` or ` → <flow-id> or <flow-id>`, and every id named must exist as a flow |
| `reply` | The shape of `start`'s closing reply |

## Phases

Exactly four, in this order: **Define**, **Build**, **Prove**, **Ship**. Learning steps (retro) go under Ship. `start` offers each phase's optional steps as `Add:` options in one edit-round question of at most 4 options, so keep at most 4 optional steps per phase.

## Step lines

```
- [x|  ] <step-id> · <instruction> [· on when: <signal>] → [skill: <skill-name> · ]gate: <completion criterion>
```

| Part | Rule |
|---|---|
| `[x]` | On by default |
| `[ ]` | Optional; `· on when: <signal>` before the `→` is required so `start` knows when to switch it on |
| `<step-id>` | Short kebab-case, unique in the file; used in edit logs (`+bisect -review`); use the same id for the same step across flows |
| `skill:` | Optional. The skill `start` runs for this step. Omit for steps the agent does directly |
| `gate:` | Required. A checkable condition proved by evidence (command output, a diff, a file), never "understood" or "done" |

Leave locked safety steps to `start`: it adds them from its Locked steps table whenever a trigger is present. A `human-review` step written in a flow is kept as if locked.

Check every flow with `python3 -I scripts/check_flows.py`.

## Overrides

To change a flow for one repo, copy it to `.mstack/flows/<id>.md` and edit it. For all your repos, copy it to `~/.claude/mstack/flows/<id>.md`. To add a new task type, write a new file with a new `id` and one of the nine `kind` values in either folder. Lookup order is in `start` step 3.
