# Raycast Agents on Mac

Use a sidebar thread for each independent task. Keep the thread that started them (the starter) responsible for collecting the work. In one local trial a worker ended a turn while its command was still running, and some finish notices arrived only on a later turn. Direct messages worked in that setup, but delivery is not guaranteed.

## Before dispatch

1. Confirm the starter can call `threads__start` and `threads__send`, including tools loaded on demand. Verify the project, available models, requested effort and actual permissions. Record unknowns. A model selection alone cannot confirm applied effort.
2. Check the run's reviewer requirements separately. A fresh thread, plan mode and a separate worktree can all leave writes possible. Verify enforced restrictions before assigning a restricted reader, including read-only access for Codex. If you cannot verify them, use an eligible reviewer where permitted or leave that check open.
3. Agree on a deadline and record who checks outstanding work. For unattended work, arrange an authorized one-time check in the starter during a user turn before dispatch. If there is no way to check back, hold unattended work. A reminder may arrive late.
4. Start the bundled file watcher in the background from the skill folder. It must be allowed to save its state under the run directory. Set `RUN_DIR` to that directory and `TIMEOUT_SECONDS` to the wait limit. Omit the Herdr session for a Raycast-only run.

```bash
bash scripts/watch-ready.sh "${RUN_DIR:?}" "${TIMEOUT_SECONDS:?}"
```

The first invocation records a baseline and exits. Read any existing results, then start it again. Keep one watcher per run. It watches handovers, reviews and the gate queue. Repeated completion lines can look identical to the watcher, so check the revision in the file even after a timeout. Restart it after each exit while work remains.

## Start and steer

- Give `threads__start` a short task title, project, model, effort, workspace and complete brief. Omit `from` for fresh context. Choose a separate `worktree` for a writer. The `local` option shares the checkout.
- Use a branch name for `base`. A raw commit ID failed silently in the trial. Check that the branch points at the agreed commit or use an already prepared, authorized worktree path as `workspace`. Before editing, verify the actual Git root, branch, full HEAD and clean state.
- Show the user the worker in the sidebar. Check the returned ID in `threads__list` shortly after launch. A thread can exist even if startup failed. For `failed` or `needs-you`, inspect `threads__read`, pending requests and any partial work before retrying. Keep approval requests intact.
- Send a correction to the same thread and ask it to confirm when applied. A running command may finish first. Report a blocker directly to the starter without a completion line.

## Return and verify

Give each worker that can save a report the following instruction.

> Save the complete result, revision and checks in the assigned file. End with the exact completion line from the brief and read the file back. As your last tool call, use `threads__send(thread:"starter", message:"<completion line> <absolute report path>")`. If delivery fails, keep the file and flag the failed send in your final reply.

For a reader without write access, have it return the entire report and completion line directly to the starter. The starter saves and verifies the report. Long replies were cut short in the trial. Recover missing text through a permitted channel or hold the check. Never grant write access to solve a reporting problem.

On a message, watcher exit, deadline or resume, compare every page of `threads__list(scope:"started")` with the run record. Check each worker's owner, status and expected report. If the message is missing, look for the file. If the file is missing, inspect the worker and running jobs before requesting the result again.

Verify the complete file, current marker, revision, diff, scope and check evidence. Record each result once in Collected results, even if several signals arrived. Ask the original worker for repairs and verify the new revision. Preserve prior review rounds.

## Finish

A worker event carries no approval. In the trial the host refused a merge and changes to reminders outside a user turn. Respect that boundary and recheck authorization, review and the tested revision before acting. Never retry a refusal through another tool.

Keep the starter responsible until a successor has verified ownership and acknowledged receipt. Mark only collected, idle threads done. Check the worktree separately because it can remain on disk. Remote execution, restart recovery and other permission modes were not tested.
