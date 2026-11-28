# Coordinator

One session runs a team of Claude Code and Codex workers through the night. It splits the work into lanes, one worker and one branch each, and brings you only the decisions that are yours. It adds two skills: `coordinator`, the role, and `parallel-goal-fleet`, the Herdr mechanics underneath.

Copybook's own run of 25 to 26 Nov 2026 merged 10 changes, at a median 28 minutes from the last commit to the merge ([the run, change by change](https://github.com/Heyvhuang/copybook-skills/blob/main/standalone/coordinator/runs/2026-11-26.md)).

Its workers run with full access, so a run can go on overnight. Read [workers run with full access](https://github.com/Heyvhuang/copybook-skills/blob/main/standalone/coordinator/README.md#read-this-first-workers-run-with-full-access) before the first run.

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
You are the coordinator for this run. Goal: <what done means, and the check that proves it>. Run directory: ../<project>-fleet
```

## Scripts

The plugin ships these 6 scripts, and no hooks or MCP server:

- `skills/coordinator/scripts/heavy.sh`: queues heavy checks into a few machine-wide slots. No network call.
- `skills/coordinator/scripts/watch-ready.sh`: watches the run directory for READY lines and, given a Herdr session, for lanes that stop without one. No network call.
- `skills/coordinator/scripts/status.sh`: redraws a read-only progress board every 20 seconds from the run directory and Herdr. Given a repo path, it reads that repo's remote main with `git ls-remote`, its only network call.
- `skills/coordinator/scripts/batch.sh`: merges PR heads onto a base in your local repository without a worktree and touches no branch. Only with `BATCH_PUSH=1` does it push the batch commit as `batch/<name>`.
- `skills/coordinator/scripts/wait-cloud-check.sh`: reads one PR's comments with `gh` once a minute until a cloud check names the head, and changes nothing.
- `skills/coordinator/scripts/gemini.mjs`: optional, and runs only when you turn it on for a run: it sends the prompt file and images you pass it to the Vercel AI Gateway, which forwards them to Google, using your `AI_GATEWAY_API_KEY`. Each call is billed.

Requirements, defaults you will probably change and known gaps are in the [coordinator README](https://github.com/Heyvhuang/copybook-skills/blob/main/standalone/coordinator/README.md).

## License

MIT, see [LICENSE](LICENSE).
