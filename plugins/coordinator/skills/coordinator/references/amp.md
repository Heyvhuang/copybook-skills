# Amp threads

Use this route from an Amp session with `create_thread` and `send_thread_message`. Tried on small throwaway projects with a local runner on 18, 24 and 25 Dec 2026. The lanes on 24 and 25 Dec ran Claude. Lines marked [docs] come from Amp's pages, read 25 Dec 2026. Amp updates itself often, so check the tool descriptions when a call is refused.

## Before the first lane

- **Where the text goes.** A local runner keeps the tools on your machine. By default the threads are stored on Amp's servers, and tool output, including the files a lane reads, goes through Amp to the model provider ([security page](https://ampcode.com/security)) [docs]. Get the user's yes before a private or client repository goes through it.
- **Runner.** It must serve both the repository and the run directory, and it refuses any other folder. `amp runner dirs add <absolute path>` adds one. Ask first when other work uses the same runner. Verify the executor before launch. A cloud executor can cost money and may lack local files. Never switch to it automatically. "Runner not available" means it is down or restarting. Wait a minute and try again.
- **Account.** `create_thread` has no field for the account. A new thread starts on the first subscription in the user's order that is not paused. At its limit it moves on only if the next subscription in that order is of the same plan. Otherwise the thread stops with a usage limit error. If the user pauses or deactivates the subscription, a later request can use a paid key or Amp credits ([Model Routing](https://ampcode.com/docs/customize/model-routing)) [docs]. When work must stay on one account, check the order and the remaining quota before launch, and tell the user what you cannot rule out.

## Give a writer its own checkout

- Use `create_thread` with `executor: "runner"`, the selected `runner_id`, the repository as `working_directory` and a unique `worktree` name. Include a title, model, effort and a prompt with the brief, report path, your own thread ID and the completion line.
- The worktree lands beside the repository as `<repo>-<name>` on a new branch `<name>`. The runner fetches the current branch's upstream and starts there if your checkout is behind [docs]. Have the lane check its directory, branch and pinned commit before edits and stop on a mismatch.
- Worktrees created at the same moment can trip over each other in Git. One of three failed that way and left an empty branch. Confirm that the branch holds no commits before you remove it, then open that lane again.
- The reply to `create_thread` names the model and leaves out the effort. `get_thread_status` shows both once the lane has run. A blank in the first seconds is normal, so look again after the lane's first output before you call it a mismatch.
- Record the runner and thread ID. Show the user the thread link.

## Readers

`create_thread` has no read-only switch, so "read only" in a brief is a request. Compare `git status`, the branch list and the heads before and after every review. Hold a review that needs enforced isolation until you have a lock that you tested with a write of your own. A `Task` helper cannot be messaged and returns only a summary. It never replaces an independent review.

## Follow the work

- **Wake-up.** A lane that ends in silence wakes nobody. Every brief ends with this step: call `send_thread_message` to the coordinator's thread ID with the completion line and the report path, or with the blocker. That message wakes an idle coordinator. A lane that may not write files sends the full report for you to save.
- **End your turn** after dispatch so the messages can reach you. `wait_for_threads` holds your turn open. Keep it for a short pause with a timeout.
- **Deadline.** A lane that crashes, hangs or is stopped by hand sends nothing. Set a check on your own thread with `set_schedule` before you end the turn. In two trials it woke the coordinator on the minute and about 25 seconds late. If the user stopped the lane, read what they wrote there and leave it stopped.
- **Corrections.** `send_thread_message` reaches a working lane after its current command. In an idle lane it starts a new turn with the context intact. Ask the lane to confirm the change.
- **Full text.** `read_thread` can paraphrase. `amp threads markdown <thread id>` prints the thread as written. Use it for a review you have to keep, then check the revision, changes and evidence.
- **Unclear answers.** A call can report an error and still have worked. Twice a lane had started although the call said it had not. List the threads before you repeat a launch. A message that arrives during your turn can cancel calls you had queued, so check which ones took effect.
- **Runner restart.** In one trial a lane stopped in the middle of a command, checked its files, ran the step again and finished. Still check the worktree yourself.

## Questions for the user

Only the coordinator asks. A lane sends its question to the coordinator and ends its turn. `ask_user_choice` runs separate lines together and shows no pictures, so put samples and images in the message before it and keep the question to one sentence. The sidebar's "Need You" count includes unread lanes. Tell the user which thread to open.

## Close and resume

After the merge and any recheck, `update_thread` archives a lane and can remove its worktree and branch. It keeps a worktree with uncommitted or untracked files and a branch with unmerged commits [docs]. Before you ask for the removal, look for ignored files that exist nowhere else, such as `.env` or a local database.

On resume, inspect the original thread and worktree before assigning a replacement. When a new thread takes over the run, follow the take-over order in `references/lessons.md`, From the Amp trials.

## What a plugin can add

None of this ships with the skill. A private plugin closed two of the gaps above through Amp's [plugin API](https://ampcode.com/docs/customize/plugins), so you could build the same:

- **Wake on every stop.** Listen to `agent.end` and append a message to the coordinator's thread. It then woke when a lane finished, failed or was stopped by hand. An early version missed one wake, so keep the deadline check. Mark handled turns, or the two threads can wake each other forever.
- **A write lock for readers.** Return `reject-and-continue` from `tool.call` for edit tools and run shell commands in an operating system sandbox. The first version let a write and a commit through. Try a file write, a commit and a network call before you trust it. Tools that run on Amp's servers never reach the plugin [docs], so keep the before and after comparison.

## Not tested

Long lanes that compact, a real repository from brief to release, a subscription running out in the middle of a lane, and answering from a phone.
