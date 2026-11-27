# Upstream

mstack was converged from these commits. All were reviewed on 26/11/2026; the ports below were taken from the same commits on 27/11/2026.

| Pack | Repo | Path | Pinned commit |
|---|---|---|---|
| Matt Pocock | https://github.com/mattpocock/skills | repo root | `6f7f783` |
| pstack (Lauren Tan) | https://github.com/cursor/plugins | pstack plugin folder | `b1fbf4b` |
| Addy Osmani | https://github.com/addyosmani/agent-skills | repo root | `e997ac5` |

## Ported skills

These skills are close ports of an upstream skill. Every change from the upstream text is listed, so an upstream update can be re-applied by hand.

| mstack skill | Upstream file | Changes from upstream |
|---|---|---|
| `root-cause-analysis` | Matt Pocock `skills/engineering/diagnosing-bugs/` (SKILL.md, scripts/hitl-loop.template.sh) | Name, title and description (dropped the "reports something broken" trigger so `start` plans first; added origin). Link to the HITL script names this skill's folder. Added one rule after Phase 5 from pstack's `principle-attack-the-premise`: two failed fixes on one premise means test the premise |
| `test-first` | Matt Pocock `skills/engineering/tdd/` (SKILL.md, tests.md, mocking.md) | Name, title and description. The pointer to Matt's `codebase-design` skill (not in mstack) now says to settle the interface with the user first. `code-review` reference renamed to `review` |
| `review` | Matt Pocock `skills/engineering/code-review/SKILL.md` | Name and description. The tracker line (Matt's `/setup-matt-pocock-skills`) now says to use the repo's tracker CLI. Default fixed point inside a `start` pipeline is the plan's `base:` commit. Uncommitted work is diffed against the working tree. The plan file is a spec source |
| `commit` | Addy Osmani `skills/git-workflow-and-versioning/SKILL.md` (commit sections) + Matt Pocock `skills/engineering/pr/` (SKILL.md, CREDITS.md) | Osmani's atomic commits, message format, separate concerns, sizing, pre-commit hygiene (JS-specific commands made generic; stage only touched files) and change summary, copied. Branching, worktrees, releases and versioning left out (they belong to `release-check`). Matt's PR body copied whole with headings shifted one level; title uses Osmani's `<type>: <description>`. Added: repo conventions override the defaults, and push or PR only after the user's yes |
| `help` | Not ported. New, after pstack `poteto-help` and Matt `ask-matt` | |
| `start` | Not ported. New, after pstack `poteto-mode` and `figure-it-out`, Matt `ask-matt`, Osmani `using-agent-skills` | |

## Diffing upstream later

1. Clone each repo outside this tree (`research/` holds analysis notes, not clones):

   ```sh
   mkdir -p ../mstack-upstream && cd ../mstack-upstream
   git clone https://github.com/mattpocock/skills mattpocock
   git clone https://github.com/cursor/plugins cursor-plugins
   git clone https://github.com/addyosmani/agent-skills osmani
   ```

2. List what changed since each pin:

   ```sh
   git -C mattpocock fetch && git -C mattpocock log --oneline 6f7f783..origin/HEAD
   git -C mattpocock diff --stat 6f7f783 origin/HEAD
   ```

   Repeat with `b1fbf4b` for `cursor-plugins` (add `-- <pstack folder>` to limit the diff) and `e997ac5` for `osmani`.

3. For each changed skill, find its source note under `vault/Sources/` and its cluster under `vault/Convergence/Clusters/`, then decide: adopt, adapt or ignore.
4. Update the pinned commit and review date (DD/MM/YYYY) in the table above.
