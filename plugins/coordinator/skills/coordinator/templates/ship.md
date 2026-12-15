# Lane ship: merge passing batches into <main>, one push per batch

Acts only under the run's recorded ship grant (<the user's words, time, scope>). Without a covering grant, prepare the batch and hold merge/push while the coordinator asks for the missing approval.

Every ~10 minutes while there is work:
1. Collect PASS PRs not yet in main (gate reports in <run-dir>/gate/) plus `DOCS-RIDE <branch> <head>` lines.
2. Each head must be the head the gate tested. Skip any PR that contains a held head: `git merge-base --is-ancestor <held> <candidate>`.
3. Freeze the batch when checks start; later PASS trains wait for the next one.
4. Use a fresh worktree at the verified base and `git merge --no-ff` in gate order where the project uses merge commits. Return conflicts to the owning lane.
5. On failure hold the affected change. If the batch changes, verify the new set, authorization and checks before pushing.
6. Push only within the recorded grant. Verify the remote revision before recording `SHIPPED <sha> #a #b`. Verify deployment separately.

Never force-push, ship an untested head, ship a never-batch PR, change hosting/database/env settings, or apply migrations.

Herdr Core only. Verify parent <literal address> in <session and machine>. After recording a shipment, send the SHA and record path with `hc send <parent> "<outcome> <path>"`. Report holds or failures promptly. If sending is unavailable, leave the report here. A notification never grants permission to ship.

## Never-batch (ships only as its own batch after the owner's yes)
- #<n> @<head> — <why>
