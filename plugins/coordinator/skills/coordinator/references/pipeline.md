# Gate and ship

Use the project's gate, batch or per PR. Adapt the habits below from the example run.

## Gate

`heavy.sh` uses Python 3 and a local `HEAVY_DIR`. The first explicit `HEAVY_SLOTS` sets the directory's slot count. Callers that omit it use the stored count, or two slots while there is no stored count. A different explicit count exits 2. `HEAVY_SLOTS=auto` sets the count using the host sizing rule where supported. To change the count, pause new calls and wait until there are no queued or running jobs, then rewrite `$HEAVY_DIR/slots` with the new count or remove it to use the default until the next explicit setting.

`HEAVY_EXCLUSIVE=1` queues for all slots ahead of later ordinary jobs. `HEAVY_WAIT_MAX` defaults to 7,200 seconds and exits 75 when the slot wait expires. Jobs run without a time limit by default. Set `HEAVY_RUN_MAX` to a positive number of seconds to cap a job's runtime. After giving it up to two seconds to stop, the wrapper exits 124.

When switching from the old shell wrapper, stop new calls and let its queued callers find slots or end before starting the new wrapper. Running holders can finish with the old wrapper. Their PID-only records still count toward capacity, including holders above the configured slot count.

- **Fresh base first.** Confirm the PR head contains the required base before dispatching the gate. Send stale heads back to the owning lane to merge the base.
- **Separate build and gate.** Authors run focused checks. A separate owner runs or verifies the formal gate on the combined candidate, including the agreed journey. Publish only authorized results.
- **What blocks a review.** Show the triggering case and consequence. Block a candidate that handles money incorrectly, loses data, breaks privacy, widens access, sends a wrong message outside the team, breaks a build, deploy or migration, or shows users wrong, missing or contradictory output. A user-visible violation of a project requirement counts. Keep failed or unverified required checks blocking under the project's gate. Put optional coverage, wording preferences and doc tidy-ups in Later. The score (`references/models.md`, Review) only ranks extra findings: a failed or unverified required check, a broken stated requirement or a crossed release boundary blocks whatever its score. The other blockers above apply at or above the project's threshold. State this rule in every review brief.
- **Rechecks.** Verify prior blockers, the new diff and regressions. After two failed fixes of the same behavior, stop editing that part and obtain independent read-only diagnosis. Record the reproduction, cause, counterexample and next evidence-backed change. Count failed fixes separately from review rounds. Continue independent work within scope.
- **Batch gate.** One train per PR was too slow. Merge the ready PRs in order onto current main, test once, verdict per PR. `scripts/batch.sh <repo> origin/main <name> <head>...` builds the batch commit without a worktree, stops at the first conflict, and says when the batch's tree equals the last head; `BATCH_PUSH=1` pushes it as `batch/<name>` for a cloud session. A conflict drops only that PR from the train; the owning lane merges main and comes back.
- **Narrow scope.** Changed tests plus tests beside changed source, typecheck, and the project's design/migration checks when those areas change. Running every test file for a change to a few files is time spent for nothing.
- **Callers of shared gates.** If a PR changes a function many routes depend on (admission, credits, auth), test its callers too (`rg` the function). One train missed those suites and 27 failures surfaced only at ship time.
- **Check the checks ran.** A "check changed files" script that reads uncommitted files checks nothing on a committed merge and passes; name filters once skipped every control assertion and still exited 0. Look at what executed, not the exit code.
- **Investigate failures.** Preserve the failure. Compare the named check on the fixed base and candidate under matching conditions before an expensive retry. A passing rerun cannot prove the original cause. Follow the project's intermittent-test policy. Isolate affected changes and recheck any revised batch. Never weaken a required check.
- **Moved heads.** Re-gate changed heads under the project's rules. Use a check of just the change where those rules allow it.
- **Verify, don't rerun.** When a lane already ran the full gate on the exact head, that head contains the current base, and the base hasn't moved since, the gate lane reads the posted result table, checks both SHAs against the forge and records PASS. It reruns only when the table is missing, names another head, or the base moved. Without this rule every PR gets checked twice, once by its lane and once by the gate, and both runs queue behind the same build slots.
- **Cloud gates.** Only use a permitted environment within the agreed sharing and cost limits. Check the actual result on the required version. For a permitted Claude cloud task, launch `claude --model <id> --cloud "<task>"` in an interactive shell. Specify the base, ordered heads, checks, failure handling and report destination. The returned link only indicates submission. Watch for pending permission prompts before waiting on the result. If a task cannot run unattended within its grant, use an allowed local check instead of raising permissions.
- **Evidence.** A comment, a hosted check and a deployed result are different evidence. For approved comment reporting with `wait-cloud-check.sh`, the first line must match `Cloud check (<what> on base <base sha>, head <head sha>): PASS` or end in `FAIL` instead. Use full lowercase commit IDs. Verify the expected session, both revisions and the check results. A required check remains open until verified.

## Ship

- **Freeze the scope.** Include only approved changes on the tested candidate. Review any automatic deployment, flags and running experiments. Hold uncovered effects and ask about that gap once.
- **Exact heads only.** Retain the tested order. If a revision moves, re-evaluate the evidence and grant. Resolve conflicts through the owner, retest and read the remote revision back.
- **Held work.** High-risk PRs sit on a never-batch list and ship only as their own batch after the user's yes. Before freezing, check no candidate contains a held head (`git merge-base --is-ancestor <held> <candidate>`): a UI branch often contains its back-end PR.
- **Urgent fixes** take a faster path only if the run has granted one (the example run did: the lane's own checks, gate afterwards). Otherwise they go first in the normal queue.

## After a ship

After an authorized deployment, verify the live version and changed behavior separately. Report any incident promptly. Follow the approved recovery procedure and verify compatibility before rollback.

## High-risk releases

Each one gets its own reviewed runbook and a packet (`templates/release-packet.md`): exact heads and SQL hash, proof the old app works with the prepared database, every writer and recovery path, the order of stages with a readback for each, and the point after which rollback is unsafe. Don't reuse another release's order: on the example run, the payments release could go "additive migration, then merge with sales closed" because that migration changed nothing the live app used, while the privacy release's preparation migration did.
