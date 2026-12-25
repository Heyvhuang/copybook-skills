# Situations

First moves, from the example run.

**Screenshot or design feedback.** Give the surface owner the user's words, reference and expected behavior. Use models.md to separate design judgment, implementation and independent review. Verify the actual result against the reference.

**Two failed fixes of the same behavior.** Stop editing that part. Get a fresh read-only diagnosis before another change. See pipeline.md.

**Review fails twice.** Use the focused recheck in `references/pipeline.md` under Gate. Keep the affected work held and move ready work along.

**Error-tracker issue.** Verify whether the issue is in the product or its reporting. Select the smallest applicable role from models.md, checking risk first.

**High-risk release.** Independently review the runbook, verify the exact candidate in test mode, apply the model table's independent checks and confirm the release grant before shipping separately.

**A decision that is hard to undo.** For an open choice about a new paid offer, a storage or privacy boundary, or an interface several lanes share, give a fresh planner the user's words, verified facts and fixed constraints. Ask for a short read-only proposal and keep your draft and preference out of the brief. Compare both proposals against code or data. Record what you agreed on, what you adopted, what you rejected and why, and what remains open.

**Gate failure.** Work out whose failure it is (pipeline.md) and send the owning lane the file, the assertion and your reading. Ship the PRs that passed.

**Merge conflict.** Gates and the ship lane don't resolve conflicts; the owning lane merges main and is re-gated. Lanes sharing a rule file (DESIGN.md, tokens) conflict often: merge one, then have the other merge main.

**Silent thread.** In Raycast, check the report file and inspect the worker with `threads__list` and `threads__read`. In Amp, check `get_thread_status`, then read the conversation (`amp threads markdown <thread id>` prints it in full). Leave a lane that the user stopped as it is until they say otherwise. Check for pending approvals and unfinished commands before resending anything.

**Stalled lane.** Read the pane: usually it is text left in the input (send Enter), a dialog (Codex's hook review swallows the first prompt if `~/.codex/hooks.json` changed since it was trusted), or a monitor that stopped on a failure and sat idle. If it is idle with no READY, nudge it with the brief path. An Orca lane: `worker-show` and `worker-read` (`references/orca.md`, Stuck lane). A T3 lane: read its activity (`t3_thread_read`, `view: "activity"`) and steer it with `t3_thread_send`. A Paseo lane: `get_agent_status` (pending permissions, `requiresAttention`) and `get_agent_activity`, then answer a prompt with `respond_to_permission` or steer with `send_agent_prompt` (`references/paseo.md`, Stuck lane).

**Machine overload** (load 300–900 on 10 cores). Heavy checks through `scripts/heavy.sh`, one full suite per machine, close finished lanes. Waiting for the load to drop doesn't work; a lane once waited 2 h 45 m that way.

**Overnight.** The user hands over with a grant before sleeping. Write a checklist file with their words, the finish line and their usage threshold. If their plan keeps running on paid credits once the quota is used up, the checklist also says whether lanes may use credits and where they stop (`references/models.md`, Quota). Decide routine design and product choices yourself, judging from the pattern of their earlier messages, with a second reader when it helps, and log each with its reason. Spending, production data and live charging still wait. Morning list: their yeses first, then inputs only they can give, then decisions to confirm.

**The user adds items mid-run.** Route each item to its lane in the same tick; new items go in the next batch, never the frozen one. When asked how it's going, answer with what shipped, what's in the gate and when the next ship lands.

**A lane asks a question.** Answer from the user's decisions and the project's docs; otherwise decide and log it. Only the permission list in SKILL.md goes to the user.

**A release blocked on the user's input.** One numbered item per input: what, where, what to send back. Never ask for a secret in chat; the user writes credential files themselves.
