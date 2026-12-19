# Paseo adapter

Paseo lanes: recommended when the coordinator runs inside [Paseo](https://paseo.sh), as a Paseo agent chat with the Paseo tools (SKILL.md, Runtime). They need that host: finish reports go to the agent that created the lane, so a coordinator elsewhere has nothing to wake it. Lanes that need what only Herdr has still go to Herdr. Briefs, READY lines, the run record, gates and shipping stay as in SKILL.md; this page only maps the lane mechanics.

Sources, named after each fact: **[docs]** the pages at paseo.sh/docs (cli, mcp, orchestration-workflows, agent-profiles, custom-providers), read 2026-11-25; they state no version. **[CLI]** `paseo --help` and `paseo <command> --help`, CLI 0.17.4. **[MCP]** the Paseo MCP tool schemas as a Paseo 0.17.4 agent sees them. **[source]** Paseo 0.17.4's source, read but not run. **[trial]** this skill's first Paseo run, 2026-11-25 (Trial, below). A fact with none of these is marked unverified. No Paseo lane has yet run brief → READY → repair → ship on a real repo.

Terms: a **provider** is an agent backend with its own account (`claude`, `codex`, or a custom one); a **profile** is a named provider, model, mode, thinking level and features bundle the user saved for one kind of work, with a "When to use" note [docs]. A **workspace** is a local checkout or a Paseo-managed worktree [MCP]. A lane is one Paseo agent.

## Once per run, before the first lane

`P` is the Paseo CLI (`$PASEO_CLI`, else `paseo`). The MCP tools below reach a Paseo agent when the user has Paseo tools turned on in Paseo's settings [trial].

- **Host.** Check both `PASEO_AGENT_ID` and a callable `create_agent`, including deferred MCP tools. Repeat on resume. An inherited variable or installed CLI alone cannot establish the host.
- **Profiles.** Compare `list_profiles` with the role in models.md. Set the approved provider, model, mode, effort and features explicitly. Verify the result and never switch accounts silently.
- **Permissions.** Use the saved profile or a more restrictive compatible mode. With no matching profile, inspect the provider modes and choose an authorized one explicitly. A missing preset never grants full access. Codex readers require verified read-only isolation. Never raise a mode to bypass a prompt.
- **Account, per provider.** A provider is an account. A second Claude account is a custom provider in `agents.providers` of `~/.paseo/config.json` with `"extends": "claude"`, a `label` and `env.CLAUDE_CONFIG_DIR` pointing at a directory where that account signed in to Claude Code [docs: custom-providers shows `extends` and `env`; `CLAUDE_CONFIG_DIR` from Paseo issue 9305; measured in the trial]. The account is fixed when the agent is created (Paseo issue 2780, closed not planned): to change account, start a new lane on the other provider and hand over through files. Never edit Paseo's config, sign anyone in, or restart or reload the daemon yourself (`P restart` and `P reload` touch every agent on the machine); if the account is wrong, ask the user. Record only the sign-in method and whether it is the intended account. A Codex account per provider (`CODEX_HOME` in `env`) is unverified.
- **Codex speed tier and plan mode.** Use `inspect_provider` with the selected model. Keep the normal tier unless explicitly authorized. Plan mode controls collaboration. It is not proof of filesystem isolation. In one test on Paseo 0.21.6 (19 Dec 2026), `read-only` was missing from the picker and rejected at launch, but switching a running Codex agent to `read-only` with `set_agent_mode` worked and directory creation failed with “Operation not permitted” without an approval prompt. For a read-only assignment verify the active sandbox or an equivalent host restriction on writes before relying on it. When uncertain, use an authorized restricted reviewer or a tools-disabled review of the supplied material where sufficient. If the required role or evidence cannot be provided, hold that check. Never probe by writing to the project. For restricted readers collect the full reply and READY line, then save the report from the coordinator.
- **Record** in the run record header: host Paseo, the coordinator's agent id and workspace id, and the profiles read; for each lane its full agent id, workspace id, branch and base SHA. The MCP tools take the full id: an 8-character prefix answered "Agent … not found" [trial 11-26].

## Mapping

| Coordinator step | Paseo |
| --- | --- |
| Start a lane | Keep the coordinator's `workspaceId`. Prepare the writer's isolated Git worktree before dispatch. Use `create_agent` with `background: false`, `notifyOnFinish: true` for owned lanes, provider/model, settings, labels, brief, working path, base and completion marker. Confirm the effective mode, effort and ID. Check existing workers and results before retrying. For writers, use the assigned absolute worktree path. Compare `git -C <worktree> rev-parse --show-toplevel` with its canonical path and check branch, base and local state before any setup or edit. A matching commit alone is insufficient. Stop on a mismatch. Run commands from that verified directory or use `git -C <worktree>` and resolve file edits under it. |
| Watch | Reconcile finish notices with files and live status on resume. Check pending permissions. Keep one owner of the existing progress panel and confirm task rows and active workers. A finish notice alone cannot prove acceptance. |
| Collect | The report carries the lane's last response [MCP, trial]. A lane can send `finished` with no new READY line (one lane sent two) [trial]; errors and cancels arrive as other events [source]: a report with no new READY line is a stop, not a completion, so read the lane's status and match reports to READY lines by head. The proof is the READY line, the hand-over file and your checks (SKILL.md, Collect). |
| Lane question or permission prompt | A permission request is reported to the coordinator [MCP; untested]. `list_pending_permissions` spans every agent on the machine: act only on requests from your own lanes' agent ids. `respond_to_permission` takes `agentId`, `requestId` and `response: {behavior: "allow"}` or `{behavior: "deny", message: "<reason>"}` [MCP]; CLI `P permit allow\|deny <agent> [req_id]`, `--message` on deny only [CLI]. Never `--all` or `updatedPermissions`. Allow only an action the brief already covers; SKILL.md's Permission list goes to the user; when unsure, deny with the reason. A question ends the lane's turn and wakes you; answer with a follow-up. |
| Follow-up to the same lane | Explicitly set `activeTurnBehavior: "queue"` on `send_agent_prompt` for later work. For an authorized notice to another owner use `notifyOnFinish: false` and verify receipt. The `sessionMode` option controls permissions, not delivery. Never ask coordinators to wake each other repeatedly. |
| Change of course now | Use `steer` for an in-flight correction. Current defaults steer or queue if steering is unavailable. Verify delivery if the turn ends. `interrupt` stops a running turn. Never use it for a routine handoff. |
| Stuck lane | `get_agent_status` (status, `activeTurn`, `pendingPermissions`, `requiresAttention`, `attentionReason`) and `get_agent_activity` with a low `limit` [MCP, trial]. |
| Stop | `cancel_agent` aborts the current run and keeps the agent; `kill_agent` ends it for good [MCP]. Prefer `cancel_agent`, then check the effect you were stopping did not happen (no push, migration or deploy). |
| PRs | Lanes open their PRs per the brief. A branch-off worktree has no upstream [trial]: the first push is `git push -u origin <branch>`. |
| Close | Collect results and check pending work and children. Verify the exact task-owned agent is idle with no active turn using `get_agent_status` before `archive_agent`. Read back the result. Preserve the project workspace, standing owners and undelivered work. Never delete a project to clean up the list. |
| Show the user | Visible lanes show in the Subagents panel beside the coordinator's chat [MCP, trial]; `P agent open <id>` opens one in Paseo Desktop [CLI]. Tell the user the lane titles. `scripts/status.sh <run-dir> <any-name>` shows READY lines, gates and the log; its Workers section reads Herdr only. |
| The user's decisions | Ask in the coordinator's chat, one decision per question (SKILL.md, Reporting). |
| Cloud gate | On a Herdr pane for now (`references/pipeline.md`). A Paseo terminal starts the session: `create_terminal` in the worktree, the command by `send_terminal_keys` (`literal: true`), then `Enter`; `capture_terminal` shows the URL; `kill_terminal` after [MCP, trial]. Its result is untested (Trial). |

## Brief additions

- Completion stays in files. The READY line and the file path also go in the lane's final message, so the report carries them. A lane waits only for PIDs it started and saved. Use `wait "$pid"` or `kill -0 "$pid"` with a deadline for the wait and for calls it makes. Never identify the job by matching a pattern in `ps` or `pgrep` output.
- Base. Verify the assigned worktree and recorded base before editing. Readers inspect the pinned candidate without checkout. Include local changes when identifying a candidate.
- Setup. Worktrees created by path may lack dependencies. Check existing setup and use only reviewed hooks and permitted installs. Keep deployment credentials out of isolated work.

## What does not carry over

- **Coordinator hand-over.** Record active workers, results, open decisions, grants, holds and reminder targets in files. The outgoing owner detaches surviving child lanes and verifies their parent labels. The successor reconciles actual workers, missing results and notification targets, records receipt, and only if authorized retires the outgoing agent once idle. Preserve the shared workspace.
- **Idle release.** Paseo Desktop can release an idle agent's process after a set time (a desktop setting). Whether a follow-up to a released lane keeps its context is unverified: send repairs while the lane is fresh, or carry the full context in the repair.
- **Unattended stretches.** There is no `STOPPED` signal; an error report for a quota stop or crash is documented [MCP], untested. Before one, arm one deadline wake with `create_heartbeat` (`cron`, `maxRuns: 1`, `expiresIn`) [MCP]; it wakes an idle coordinator [trial]. Delete it after use: each fire is a turn.
- **Remote machines.** `create_workspace` and `create_agent` take a `serverId` [MCP]; remote lanes stay on Herdr until tested.

## Still unverified

A Paseo-terminal cloud gate's result; steer on a working Codex lane (on working Claude lanes, 13 steers and 3 interrupts were delivered on 2026-11-26, and a steered review fix landed in the head the lane pushed next [trial 11-26]); error and permission reports; whether `service_tier` and the thinking level reach a Codex session; a Codex account per provider; a follow-up to an idle-released lane; lanes and reports surviving a daemon restart; reports reaching a new coordinator after a hand-over; a SHA as `baseBranch`; long lanes that compact; a real repo task (brief → READY → repair → ship).

## Trial

### 2026-11-25, first run (the run that wrote this page)

Coordinator: a Paseo 0.17.4 agent on a custom Claude provider (Opus 5.5) in a local-checkout workspace. The coordinator started two writer lanes and ran Claude and Codex reviews in parallel. Times are UTC.

| Step | What happened |
| --- | --- |
| `create_workspace` (worktree, branch-off, `baseBranch: origin/main`) | Returned at once; HEAD = the fetched base SHA; branch checked out; no upstream; no `node_modules`. |
| Writer lane (custom Claude provider, `bypassPermissions`, thinking high) | Returned at once, running. Mode `bypassPermissions`; wrote outside its worktree with no prompt; `CLAUDE_CONFIG_DIR` = the custom provider's directory: a lane on another account through a custom provider works. Hand-over about 7 min after start. |
| Reports while the coordinator's turn ran | The writer's two `finished` reports (its READY turn and a later short turn) were held during the coordinator's turn and delivered in order when it ended, with the lane's last response. |
| Heartbeat | Fired on time and woke an idle coordinator. |
| Steer to an idle lane | Started a new turn at once. |
| Claude and Codex reviewers in parallel, one message | Codex review profile with `plan_mode`, `full-access`: could not write its probe or review file, returned the review in its final message, which the report truncated. A Claude reviewer on Fable 5.2 through a custom provider: wrote its files. |
| Feature ids | Claude: `fast_mode`, `ultracode`. Codex: `service_tier`, `plan_mode`. |

### 2026-11-25, cloud gate from a Paseo terminal

A lane tried gating its docs PR with a cloud session (Sonnet, bypass) started from a Paseo terminal.

| Step | What happened |
| --- | --- |
| Start | `create_terminal`, the command by `send_terminal_keys` with `literal: true`, then `Enter`: the session URL printed and the command returned in 22 s; no other key. |
| Result | No PR comment within 45 minutes, cause unknown. The PR got a local gate. |

## Where Paseo pays

1. **Reports with no watcher** [trial]: finish reports wake an idle coordinator, with no watcher to re-arm (`references/lessons.md`: "The watcher lapsed after a long review and lines piled up").
2. **A per-lane account and Codex speed tier** through a custom provider and `settings.features` (Claude account measured; tier from the schema).
3. **Follow-ups that queue, steer or interrupt** [MCP; steer on a working lane untested]. On Orca 1.4.314, `agent send --now` steered a Claude chat agent mid-turn, but steering workers is untested (`references/orca.md`).
4. **Visible agents** share a project workspace with separate working paths.

Use Runtime in SKILL.md for exceptions. Check the capabilities you need.

## Next tests, in order

1. A lane in a prompting mode that hits a permission prompt, one that hits its quota, with the coordinator's turn ended: which reports arrive, and does `respond_to_permission` let the lane go on?
2. Steer and interrupt on a working Claude lane and a working Codex lane.
3. `service_tier` and thinking level on a Codex lane: does the session use them?
4. A daemon restart and an idle release with a lane mid-task: does it resume, keep its context, and still report?
5. A coordinator hand-over: do the new coordinator's follow-ups bring the lanes' reports to it?
6. One full lane on a real repo: brief → READY → repair → ship.

Until these pass, tell the user which are still open when you recommend Paseo for a long or unattended run.
