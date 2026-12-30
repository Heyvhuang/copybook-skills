# Coordinator

One session runs a team of Claude Code and Codex workers through the night. It splits the work into lanes, one worker and one branch each, and brings you only the decisions that are yours. It adds two skills: `coordinator`, the role, and `parallel-goal-fleet`, which runs the workers on the selected host.

Choose a runner for your project. [Raycast Agents](skills/coordinator/references/raycast.md) and [Amp](skills/coordinator/references/amp.md) use threads. You can also use Orca, T3 Code, Paseo or Herdr. In Raycast, check saved results even if no finish notice arrives.

Copybook's own run of 25 to 26 Nov 2026 merged 10 changes, at a median 28 minutes from the last commit to the merge ([the run, change by change](https://github.com/Heyvhuang/copybook-skills/blob/main/standalone/coordinator/runs/2026-11-26.md)).

The coordinator's Herdr writer examples request full access by default; those in `parallel-goal-fleet` start in safer modes. Read [the permission guide](https://github.com/Heyvhuang/copybook-skills/blob/main/standalone/coordinator/README.md#read-this-first-workers-run-with-full-access) before the first run.

## Install

In Claude Code:

```text
/plugin marketplace add Heyvhuang/copybook-skills
```

```text
/plugin install coordinator@copybook
```

In Codex:

```bash
codex plugin marketplace add Heyvhuang/copybook-skills
codex plugin add coordinator@copybook
```

If you added the copybook marketplace before coordinator was in it, refresh it before you install, or the install says the plugin is not found. In Claude Code:

```text
/plugin marketplace update copybook
```

In Codex:

```bash
codex plugin marketplace upgrade copybook
```

For other agents:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill coordinator --skill parallel-goal-fleet
```

Install it one way per agent: the plugin and the skills.sh copy together list every skill twice.

## Use

In your project, tell a Claude Code or Codex session:

```text
You are the coordinator. Goal: <the result a user should reach>. For a change across features, follow the same example from start to finish on the combined version. Tell me where it works, where it stops and who acts next. Run directory: ../<project>-fleet
```

## Scripts

The plugin ships these 8 scripts, and no hooks or MCP server:

- `skills/coordinator/scripts/batch.sh`: merges PR heads onto a base in your local repository without a worktree and touches no branch. Only with `BATCH_PUSH=1` does it push the batch commit as `batch/<name>`.
- `skills/coordinator/scripts/gemini.mjs`: optional, and runs only when you turn it on for a run: it sends the prompt file and images you pass it to the Vercel AI Gateway, which forwards them to Google, using your `AI_GATEWAY_API_KEY`. Each call is billed.
- `skills/coordinator/scripts/heavy.py`: runs the local slot queue and supervises the job for `heavy.sh`. Requires Python 3.
- `skills/coordinator/scripts/heavy.sh`: queues heavy checks in shared slots with a wait deadline. Job runtime is unlimited unless you set HEAVY_RUN_MAX. No network call.
- `skills/coordinator/scripts/status.sh`: redraws a read-only progress board every 20 seconds from the run directory and Herdr. Given a repo path, it reads that repo's remote main with `git ls-remote`, its only network call.
- `skills/coordinator/scripts/wait-cloud-check.sh`: reads one PR's comments with `gh` until a cloud check names the head. Exits nonzero on FAIL or timeout.
- `skills/coordinator/scripts/wait-tools.py`: handles deadlines, poll results and saved READY lines for both watchers. Requires Python 3.
- `skills/coordinator/scripts/watch-ready.sh`: watches for READY lines, replays the previous batch on restart while continuing to watch, and reports lanes that stop without a READY line. No network call.

Requirements, defaults you will probably change and known gaps are in the [coordinator README](https://github.com/Heyvhuang/copybook-skills/blob/main/standalone/coordinator/README.md).

## License

MIT, see [LICENSE](LICENSE).
