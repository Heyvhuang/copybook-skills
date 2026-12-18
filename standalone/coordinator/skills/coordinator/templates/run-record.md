# Run record: <project> <run name>

Append-only below the header, one line per event with a real time. On resume, read the header and every open item, then reconcile Collected results (SKILL.md, Starting or resuming).

## Header (keep current)

- Goal and finish line: <what a user can finish> proved by <check>.
- For linked features, before dispatch: <one starting item> → <actions across features> → <expected final state>. Name the integration owner, candidate, environment and exclusions.
- On collection and resume: <last verified step and evidence> → <first gap or verified end> → <next action and owner, or reason to hold>.
- Host: <Raycast starter | Amp thread | T3 Code (thread id) | Claude desktop | Claude CLI | Codex | Orca (bot or workspace) | Paseo (agent id, workspace id)> · lane runtime: <Raycast threads | Amp runner | Orca Run id | T3 thread | Paseo agents (profiles read) | Herdr TUI session name owned by this run | Herdr Core session and parent ID>, and why (SKILL.md, Runtime) · lanes on another runtime: <which, and why, or none> · run dir: <path> · tools root: <skill>/scripts
- Raycast or Amp: <project, machine or runner, report recipient, deadline, next check and owner>. For Raycast include watcher state and transfer receipt.
- Core only: <machine, verified parent process and address, App space and tab if known, last child turn checked per lane>
- Base: <branch> @ <sha> (fetched <time>, or "freshness unverified").
- Rule sources in force: <global rules>, <project CLAUDE.md/AGENTS.md>, <design rule file>, <run briefs>.
- Record the requested and actual model, effort and permission mode for each lane. Compare missed steps, repeated work, reminders to recover approved tasks and time to acceptance separately from new requests.

## Approvals (what each yes covers, in the user's words)

| When | User's exact words | Action it covers | Target / environment | Limits (budget, heads, SQL hash) | Source (chat time or file) |
| --- | --- | --- | --- | --- | --- |

## Holds (never-batch, waiting for the user's yes, unresolved inputs)

| Item | Held heads / SHAs | Why held | Releases when |
| --- | --- | --- | --- |

## Lanes

| Lane | Kind / model / effort | Herdr TUI agent / pane / session id or Core child address, name and PID (Raycast or Amp thread ID, T3 taskId + link, or Orca Task id + dispatch id + workspace, or Paseo agent id + workspace id) | Worktree / branch | Brief | Hand-over | State |
| --- | --- | --- | --- | --- | --- | --- |

## Collected results (append a row per decision; key: file, revision and completion line)

| Result file | Lane | Revision or fingerprint | Completion line | Read at | Decision (pending: <action> first when one is due; then accepted, sent back or held) | Follow-up |
| --- | --- | --- | --- | --- | --- | --- |

## Log
