# Upstream

mstack was converged from these commits. All were reviewed on 26/11/2026.

| Pack | Repo | Path | Pinned commit |
|---|---|---|---|
| Matt Pocock | https://github.com/mattpocock/skills | repo root | `6f7f783` |
| pstack (Lauren Tan) | https://github.com/cursor/plugins | pstack plugin folder | `b1fbf4b` |
| Addy Osmani | https://github.com/addyosmani/agent-skills | repo root | `e997ac5` |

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
