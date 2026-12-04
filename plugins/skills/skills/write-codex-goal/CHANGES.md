# Changes

Copybook original instructions, under CC BY 4.0 (LICENSE).

## Sources

Source: the Copybook draft at 26399b50f9321e973a7c456dae77bfa8c64e8929.

- Copybook's own tips at that commit on the same job: five-goal-prompts-to-clean-up-after-vibe-coding, five-goal-prompts-for-leftover-codex-quota and untangle-goal-for-spaghetti-code (`/goal` first, skills as `$name`, a new branch that is never pushed, roll back what fails, a report at the end).
- Facts checked against the installed Codex CLI 0.172.0 ([release](https://github.com/openai/codex/releases/tag/rust-v0.172.0)) and its source on 4 Dec 2026: `codex features list` shows `goals` as stable and on; the `/goal` usage line is `/goal [<objective>|clear|edit|pause|resume]`; an inline objective over 4,000 characters is rejected; a typed message loads a skill named as `$name`, a goal's objective does not; the [goal continuation instructions](https://github.com/openai/codex/blob/rust-v0.172.0/codex-rs/ext/goal/templates/goals/continuation.md) ask the model to audit each requirement before marking the goal complete; `--full-auto` exits with an error; root `--ephemeral` is rejected while `codex exec --ephemeral` is accepted; `--enable` followed by an unknown feature name still passes `--help`. Codex 0.174.0 came out the same day and was not tested.

## 1.0.0, 4 Dec 2026

Written by Copybook from those tips and that lookup. Check the installed Codex first, with an outcome for a missing `goals` row; find each named skill's `SKILL.md`, plugins included, and have the objective read it by path as well as naming it `$name`; keep a read-only job read-only; have a write job leave the user's uncommitted work alone and undo only its own batch; end on checks a command proves; and give a start command whose flags are checked against the help of their own command. Headless runs take the prompt from a file on stdin, never inside double quotes.

## Effect

Three jobs, each asked in the user's words with "Just give me the prompt; don't run anything.": an overnight cleanup of a vibe-coded repo with two installed skills, using leftover quota to audit the whole site with one skill, and untangling a spaghetti module test-first with one skill. Fixture: a small Node repo with `AGENTS.md`, `test` and `lint` scripts, the two skills in `.agents/skills/` and a cart module with the same total written twice. Codex runs: Codex CLI 0.172.0, `gpt-6.2-sol`, read-only sandbox, a clean home. Claude Code runs: 2.1.336, Opus 5.5, project settings only. One run per job per arm.

The points were set in words before any run (11:53 UTC): the prompt starts with `/goal`, every named skill appears as `$name`, the finish names a command, and every `codex` flag passes `--help`. The bare Codex replies came next (12:06 to 12:07). The skill's first text was saved at 12:13:36 and the grading script at 12:13:56, checked on a planted good and bad reply at 12:14:01, before the first skill-arm reply (12:14:20). The script checks text only: it cannot see a skill load, it accepts a test command anywhere in the prompt, and its flag check passes when no flag is given.

| version | date | harness | with skill, first text | with skill, repaired text | without | our tip pasted in | check-current-docs | runs per arm | cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1.0.0 | 4 Dec 2026 | Codex | 3 of 3 pass all four | 3 of 3 | 0 of 3: no `/goal` in 3, no `$name` in 2 | 3 of 3 | 0 of 3: no `/goal` in 3 | 3 | 3 |
| 1.0.0 | 4 Dec 2026 | Claude Code | 3 of 3 | 4 of 4 | 0 of 3: no `/goal` in 3, `--full-auto` in 3, no `$name` in 2 | 2 of 3: one dropped both named skills | 0 of 3: no `/goal` in 3, `--full-auto` in 1 | 3 | 3 |

- Without the skill, both agents wrote a good prompt body and a test-based finish, but neither started it with `/goal`, so Codex would answer once and stop. Claude Code told the user to start `codex --full-auto` in all three, a flag today's Codex rejects.
- The repaired text's runs differ from the final text only in step 3's sentence on typing `/goal ` before the paste, added after the interactive runs below; one more Claude Code run (untangle, the example) used the exact final text. These seven runs name each skill's `SKILL.md` path in 7 of 7, and the read-only audit got `codex --sandbox read-only --ask-for-approval never` from Claude Code. Every run was asked to run nothing, so none of them checked an installed Codex; Claude Code listed those checks as not run, with the command for each. Codex wrote only the prompt block, as asked.
- Our tips pasted in do the same job almost as well: a tie in Codex and one case ahead in Claude Code, short of the scout board's line that the pasted tip miss at least two of three in each harness. This skill went to the free pack on its lead over the bare agent, since it loads by itself where the tip has to be found and pasted.
- Interactive goals, driven in the Codex 0.172.0 terminal app through tmux on fresh fixture copies with a 300,000-token goal budget, each using the untangle prompt a repaired-text run wrote:
  - The whole block pasted at once arrived as an ordinary message: Codex attached the skill, the agent also read its `SKILL.md` by path, then created the goal in its own words, finished in one turn and marked it complete (57 seconds of goal time).
  - `/goal ` typed and the objective pasted after it: the goal held the objective word for word, and the goal's turn carried no skill. The agent read `.agents/skills/write-tests-first/SKILL.md` by path, as the objective told it, and finished in one turn (58 seconds of goal time).
  - The same with one added line asking it to end its first turn once the tests passed: the goal started the second turn by itself, the agent finished the refactor there and marked the goal complete (two turns, 75 seconds, 40,395 tokens). The pause was planted; a goal carrying itself across turns over a long night was not observed.
- Headless end check, with a first-text prompt: `codex exec --approve-for-me` set a goal through the model, which worded the objective itself, and finished in one turn with three commits and all six checks passing. A try with `--ephemeral` and a plain workspace-write sandbox could not set the goal or create the branch.
- After the delta review, with no new runs: each skill's path now comes from `codex debug prompt-input`, the list a Codex session loads, with plugin skills under the plugin cache and every listed path readable, since `codex plugin list` can show a remote plugin with no folder; that list's renderer is the same file in 0.174.0. The headless read-only command sets `-c 'approval_policy="never"'`, since `codex exec` has no `--ask-for-approval`: with it, a read-only session gets no escalation section, and with `on-request` it gets one. The runs above named repo skills, which that list shows the same way, and none started a headless read-only job.
