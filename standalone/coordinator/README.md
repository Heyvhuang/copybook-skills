# Coordinator skill for Claude Code and Codex

One session runs your job as a team. It splits the work among Claude Code and Codex workers, gives each writer a brief and a branch of its own, checks every result, tests the changes together and follows your project's release rules.

![One goal, three workers, each ready with its own fix.](../../.github/assets/coordinator.webp)

## Install

In Claude Code:

```text
/plugin install coordinator --marketplace Heyvhuang/copybook-skills
```

In Codex:

```bash
codex plugin marketplace add Heyvhuang/copybook-skills
codex plugin add coordinator@copybook
```

In other agents:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill coordinator --skill parallel-goal-fleet
```

Each way installs both skills, and `coordinator` needs `parallel-goal-fleet`. Or copy the two folders under `skills/` into `~/.claude/skills/` (Claude Code) or `~/.codex/skills/` (Codex). Workers can run with full access, so read [what that means](#read-this-first-workers-run-with-full-access) before the first run.

## Start

You need a Git repo, the GitHub CLI and signed-in worker CLIs. In your project, tell a Claude Code or Codex session:

```text
You are the coordinator for this run. Goal: close issues #12 to #18, one PR each, CI green. Run directory: ../myapp-fleet
```

The coordinator picks the lane runtime from where it runs. Name one ("Use Herdr for the lanes") only to override it. There are six: [Raycast Agents](skills/coordinator/references/raycast.md) on Mac and [Amp](skills/coordinator/references/amp.md) use threads; Orca, T3 Code and Paseo use their own workers; in a plain shell, use [Herdr](https://herdr.dev), with the coordinator in a Core terminal or a named Herdr TUI session. For other runners, check that the current session can start and contact workers.

Then check the workers once:

1. Inspect any project hooks before use. Never trust an unknown hook or change permissions to get past a prompt.
2. Confirm the selected runtime can start the workers you need with the intended access. The coordinator's Herdr writer examples request full access by default; those in `parallel-goal-fleet` start in safer modes. A reader must be able to report without writing to your project: verify that review restrictions are actually enforced.

## What it holds

| Skill | What it does |
| --- | --- |
| `skills/coordinator/` | The coordinator role: runtime, model table, lane briefs, READY lines, project gates, shipping, permissions, overnight runs, release packets |
| `skills/parallel-goal-fleet/` | Runs workers on the selected host and checks their combined result |

Copybook ships with this coordinator. Its run of 25 to 26 Nov 2026 merged 10 changes after 16 review rounds, 3 of which sent the change back, at a median 28 minutes from the last commit to the merge. [`runs/`](runs/) holds that run's record, change by change. The skill was distilled from an earlier production run, and every rule in `skills/coordinator/references/lessons.md` comes from something that went wrong on that run or in the Amp trials. Made by [@Voxyz_ai](https://x.com/Voxyz_ai); the sanitized run is in `skills/coordinator/references/example-run.md`. Not affiliated with Anthropic, OpenAI or Herdr.

## Read this first: workers run with full access

The full-access writer commands can edit any file and run any command your account can. Use them only where you explicitly accept that risk. Your host may also set permissions through a saved profile.

Keep permission prompts when needed. Verify actual permissions before dispatch. For Codex reviews, verify a read-only sandbox or equivalent enforced restriction. Treat a plan label as insufficient and have the coordinator save the reply.

The skill still asks you before production-branch pushes without a covering grant, production database changes, migrations, money, privacy and deletion releases, spending, production settings, anything published to other people, and deleting remote data. A passing gate is evidence, not permission.

What the bundled scripts do: `heavy.sh` queues heavy checks in shared slots with a wait deadline. Jobs run without a time limit unless you set `HEAVY_RUN_MAX`. `watch-ready.sh` watches the run directory for READY lines. On restart it prints the previous batch and keeps watching. Given a Herdr TUI session, it also reports lanes that stop without a READY line. Both run locally. `status.sh` redraws a read-only progress board every 20 seconds from the run directory and Herdr TUI; given a repo path, it also reads that repo's remote main with `git ls-remote`, its only network call. `batch.sh` merges PR heads onto a base in the local repository without a worktree and touches no branch; only with `BATCH_PUSH=1` does it push the batch commit as `batch/<name>`. `wait-cloud-check.sh` reads one PR's comments with `gh` until a cloud check names the head. It exits nonzero on FAIL or timeout. These three commands require Python 3. `gemini.mjs` is optional and only runs when you turn it on for a run: it sends the prompt file and images you pass it to the Vercel AI Gateway (`ai-gateway.vercel.sh`), which forwards them to Google, using your `AI_GATEWAY_API_KEY`; a few cents per call; change the model with `GEMINI_MODEL`. Keep the prompt, images and output inside `GEMINI_ROOT`, which defaults to the current directory.

## Requirements

- For Herdr, either [Core](https://herdr.dev/core/) (`hc`, tested on 0.1.23) with an interactive coordinator inside it, or Herdr TUI (`herdr`, 0.9.5 or later) for a separate desktop chat or plain shell. Skip both if all lanes use other runners.
- Claude Code CLI and Codex CLI, both signed in; git and the GitHub CLI (`gh`)
- Workers run on your own Claude and Codex accounts and count against your plans' limits. Check your plan's terms before long unattended runs, and don't run it on a shared login. If your plan keeps going on paid credits after its quota, tell the coordinator before an unattended run whether it may use them and where to stop.
- Models: choose from your available accounts. The examples in [Models and effort](skills/coordinator/references/models.md) cover implementation, test execution and independent review. Check the actual worker settings.
- Optional: [T3 Code](https://github.com/pingdotgg/t3code), an open-source desktop app for Claude Code and Codex, the recommended runtime when the coordinator runs inside it (`skills/coordinator/references/t3.md`); [Orca](https://github.com/stablyai/orca) 1.4.273 or later, likewise (`skills/coordinator/references/orca.md`); [Paseo](https://paseo.sh) 0.17.4 or later with Paseo tools turned on, likewise (`skills/coordinator/references/paseo.md`); a Vercel AI Gateway key and Node 18+ for the Gemini reader helper

## Use

In your project, tell a Claude Code or Codex session:

```text
You are the coordinator. Goal: <the result a user should reach>. For a change across features, follow the same example from start to finish on the combined version. Tell me where it works, where it stops and who acts next. Run directory: ../<project>-fleet
```

Keep the run directory outside the repo because it holds your words and approvals. The coordinator records each assignment there and checks the result against the requested revision. Follow workers in the Raycast sidebar, an Amp thread, Orca's sidebar, Paseo's Subagents panel, T3's thread or a named Herdr TUI session (`herdr --session <name>`).

**Using Raycast Agents**. Start with a small local task such as fixing a failing test on a separate branch. Ask the worker to save the result and message the starter with the file path. Check the file even if the sidebar stays quiet. The [Raycast guide](skills/coordinator/references/raycast.md) explains how to catch a missed notification.

**Using the Herdr App**. Start your coordinator in a terminal in a space and tab. For Codex use `codex --no-daemon` in Core, including for its Codex workers. Expand the worker under it to see what it is doing. You can send a correction while it works. The coordinator asks workers to report back to its terminal and checks the saved handover as well. A worker can finish a turn without sending its answer. If you close the App while Core keeps running, check for the existing workers before starting replacements. See [Core and the App](skills/coordinator/references/herdr.md#herdr-core-and-the-app).

If the coordinator restarts or a wake-up is missed, it compares the results in the run directory with the run record's Collected results table, so a result that arrived while it was away is still read and decided once.

For a single task that only needs a few workers and no gates, `parallel-goal-fleet` alone is enough.

## How to judge a complete result

If users crop a photo, save it, reopen it and export it, test those steps with the same photo on the same build. Separate crop and export tests can miss a lost edit on reopen. Record the first missing step and its owner. Reuse evidence that still applies.

## Defaults you will probably change

- Use [Models and effort](skills/coordinator/references/models.md) as a starting point. Keep a connected feature with one author. Compare completed work, corrections and time before using capacity as a tie-breaker.
- A separate reviewer checks each candidate. For money, credits, tax and sign-in use two independent code reviewers on different models. The author cannot approve the work.
- A change users see or read also gets a report-only reader from another vendor beside code review, when you have approved a provider for it. `gemini.mjs` (above) is one route and stays off until you turn it on.
- Heavy checks share 2 machine-wide slots (`HEAVY_SLOTS`).
- Overnight runs stop new work at a quota threshold you give (for example, 40% left).

## Known gaps

- The TUI examples were measured on one Mac with Herdr 0.9.5, Codex CLI 0.169 and Claude Code 2.1.28x. Herdr and both CLIs change fast; check `--help` when a flag fails.
- Steering and queueing a busy worker follow each CLI's documented keys (`skills/coordinator/references/herdr.md` §3, read 18 Nov 2026). Sending Claude Code's Ctrl+X chords through Herdr (`ctrl+x` in Herdr's key names), and whether `agent prompt` to a busy Claude worker queues every time, were not tested; read the pane after each send.
- T3 Code behaviour past about 10 concurrent lanes, and long lanes that compact, were not tested.
- Orca lanes were tried on throwaway workers only (full access, sign-in, follow-ups; 24 Nov 2026). They take their permission mode from Orca's and each agent's own settings, not from launch flags, so the flag advice above does not apply to them. An Orca restart mid-lane, more than 4 lanes and a full brief-to-ship lane were not tested (`skills/coordinator/references/orca.md`, Next tests).
- Paseo lanes were tried in one run (25 Nov 2026): worktrees, finish reports waking the idle coordinator, a heartbeat wake, and reviewers on three providers (a Codex reviewer in plan mode could not write files). On Paseo 0.21.6 (18 Dec 2026), a Claude lane in plan mode wrote a file after one approval and then committed it without another prompt. Plan mode is not a write lock. In one test on 0.21.6 (19 Dec 2026), switching Codex to `read-only` after launch blocked a write without prompting. Error and permission reports, steer on a working lane, the Codex speed tier, idle release, a daemon restart and a full brief-to-ship lane were not tested (`skills/coordinator/references/paseo.md`, Next tests).
- Amp lanes were tried on small throwaway projects only (18, 24 and 25 Dec 2026, with a local runner; Claude lanes on 24 and 25 Dec). Amp has no enforced read-only switch for a thread. Long lanes that compact, a real repository from brief to release, a subscription running out mid-lane and answering from a phone were not tested (`skills/coordinator/references/amp.md`, Not tested).
- The release-packet template assumes a Postgres-style database with migrations; adapt it to your stack.

## License

MIT, see [LICENSE](LICENSE).
