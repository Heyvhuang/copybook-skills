# Amp threads

Use this route from an Amp session with `create_thread` and `send_thread_message`. Check that the approved runner can see both the repository and the run directory. Verify the executor before launch. A cloud executor can cost money and may lack local files. Never switch to it automatically.

## Give a writer its own checkout

- Use `create_thread` with `executor: "runner"`, the selected `runner_id`, the repository as `working_directory` and a unique `worktree` name. Include a title, model, effort and a prompt with the brief, report path and completion line.
- In one local trial the new branch started at the checkout's current HEAD. Verify the actual directory, branch and pinned commit before edits. Stop on a mismatch. The reply identified the model but did not confirm applied effort.
- Record the runner and thread ID. Show the user the thread link. For reviews, check reviewer eligibility and enforced restrictions separately. A quick helper answer cannot replace an independent review.

## Follow the work

Use `send_thread_message` for a correction or question. In the trial a correction reached the worker after a running command finished. Ask the worker to confirm the change. Keep unrelated work until it is idle.

Have the worker save the full result and completion line when allowed, then report the line and path back to the coordinator. A read-only worker returns the full report for the coordinator to save. Do not assume a finished thread wakes its owner. In a second trial on 18 Dec 2026, a worker asked to reply only in its own thread left its idle owner asleep. A worker told to report back with `send_thread_message` woke it.

Use `wait_for_threads` with the assigned thread IDs and a finite timeout when the coordinator can pause. It blocks the current turn. At the deadline or on return, use `read_thread` with `context: "full"` and check the saved report. Verify the revision, changes and evidence before recording the result. If a reply is incomplete, recover the missing part without widening access.

On resume, inspect the original thread and worktree before assigning a replacement. Preserve outstanding work and collect results before any authorized cleanup. The trial covered a single worker. On 18 Dec 2026 a one-time `set_schedule` woke an idle owner about 25 s late in one trial. Concurrent threads and long sessions were not verified.
