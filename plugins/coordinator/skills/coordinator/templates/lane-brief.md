# Lane <name> (<model>, <effort>)

Read <run-dir>/common.md (the rules every lane shares) first.

Herdr Core only. Verified parent <literal address>, session <session>, machine <machine>. Check the parent before reporting. After saving evidence, use `hc send <parent> "<completion line> <absolute report path>"`. Report blockers immediately without a READY line. If you cannot send, leave the full reply here. A read-only reviewer replies here for the coordinator to save.

Raycast or Amp only. Verify the assigned worktree and branch against the pinned revision before editing. Report any mismatch or blocker directly to the coordinator. Never send READY for unfinished work.

If allowed to write the report, save it and verify the final line. On Raycast, send `threads__send(thread:"starter", message:"<exact completion line> <absolute report path>")` as the final tool call. If sending fails, preserve the file and say so in your reply. A restricted reader returns the full report for the coordinator to save.

Amp only. The coordinator's thread is <thread id>. As the final tool call, use `send_thread_message` to send that thread the exact completion line and the absolute report path. A restricted reader sends the full report there. If you are blocked or have a question, send that there without the READY line and end your turn. A reply left only in your own thread wakes nobody.

## Goal
<one paragraph; the user's words quoted where they set the target>

## References the user gave (use each; say where in the hand-over)
- <link or saved file> — <what the user said about it>

## Boundaries
- May edit: <paths>. Must not touch: <other lanes' paths>, production settings, migrations on any hosted database, paid generation, account settings.
- Role, risk, model, effort and actual permission mode: <details>. Reviewers do not edit the candidate.
- Pin <sha>, <branch> and <worktree>.
- For a fresh T3 or Orca writer, obtain the generated path and branch from the host and report them first. Verify the Git root matches that host assignment and is distinct from the shared checkout. Require a clean tree and wait for any approved setup. In that verified worktree only, fetch the pinned base if needed. If the target branch is absent, use `git -C <worktree> switch -c <branch> <sha>`. If it already exists, use it only at the pinned revision and only if assigned to this writer. Never reset a branch. Confirm path, branch and HEAD again before editing. On resume preserve existing work and reconcile its recorded revision instead of repeating setup.
- For a prepared writer worktree, use the assigned absolute path. Compare `git -C <worktree> rev-parse --show-toplevel` with its canonical path and check branch, base and local state before any setup or edit. A matching commit alone is insufficient. Stop on a mismatch. Run commands from that verified directory or use `git -C <worktree>` and resolve file edits under it. Reviewers only inspect the pinned candidate. Do not switch branches, install or edit for a review.

## Waiting for a local job
- Save the PID when you start your job (`cmd & pid=$!`). Wait only for that PID, using `wait "$pid"` or `kill -0 "$pid"`. Give every wait a deadline, including any command the wait calls. Never select the job by matching a command in `ps` or `pgrep` output. A pattern can match another lane or the wait itself.

## Done means
- For linked features, identify your step, the item you receive and what the next step needs. The integration owner follows that item through the combined version. Return evidence or the first unverified step.
- <exact checks, scoped>; evidence paths for each; for UI: shots at <widths> in every theme from the PR preview or a local dev server.

## Delivery
- Deliver locally unless this branch and its remote effects are authorized. For a PR run use <branch> and a draft PR. Never merge.
- Hand-over <run-dir>/handover-<name>.md: what changed, checks with commands and real results, evidence paths, open questions. For each missing input, unavailable tool or skipped check, say what remains unverified.
- Its last line, at the start of a line: `<NAME>-READY <PR> <head>` (use LOCAL for a local result, add URGENT only if the run has an urgent-release grant and users are hit now).
- Orca lanes: then send `worker_done` with the command Orca injected, `--outcome succeeded` if the brief's work is done or `failed` if not, and `--report-path <run-dir>/handover-<name>.md`.
- Paseo lanes: then repeat the READY line and the hand-over path as your final message; Paseo hands that message to the coordinator. If a deadline expires, report what is still running with its saved PID and what to do next.

## Delivery (review lanes, instead of the above)
- State what blocks this review (`references/pipeline.md`, Gate) and which checks the project requires. Rate each finding from 1 to 10 for how often it would happen and how bad it would be, and give both scores and their product; below <threshold>, put it under Later, unless it involves money, privacy or sign-in with a severity of 8 or more (`references/models.md`, Review). The score only ranks extra findings: a failed required check, a broken stated requirement or a crossed release boundary blocks whatever its score. Put other findings under Later.
- No branch or PR. Review file <run-dir>/review-<name>.md, in this order: can merge or cannot merge, with every blocking finding (or "no blocking finding"); the scope actually reviewed (heads, paths, checks run); what was left unchecked; other findings under Later, most serious first.
- Its last line, at the start of a line: `REVIEW-READY <name> <verdict>`.
- Orca lanes: then send `worker_done` with the command Orca injected, `--outcome succeeded` once the review is written (whatever its verdict), and `--report-path <run-dir>/review-<name>.md`.
- On any host where a reviewer cannot write files, return the complete report in chat ending with the READY line. The coordinator saves it at the expected path and verifies the revision before marking it collected. On Paseo repeat the marker and path in the final reply when a file was written. On Amp send the report or the marker and path to the coordinator's thread.
