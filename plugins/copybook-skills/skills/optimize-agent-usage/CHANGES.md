# Changes

Source: the Copybook draft at cf0ed52c2a1109a639c8172e93c0547786bd8373.

The draft is written from Copybook's own tips, under CC BY 4.0 (LICENSE):

- [switch-to-sonnet-5-5-with-opus-on-call](https://copybook.page/t/switch-to-sonnet-5-5-with-opus-on-call): Sonnet as the main model, Opus as the advisor, lookups on Haiku, the variables that turn the advisor off.
- [keep-a-state-md-and-start-new-sessions-to-cut-usage](https://copybook.page/t/keep-a-state-md-and-start-new-sessions-to-cut-usage): subagents take the reading load.
- [five-goal-prompts-for-leftover-codex-quota](https://copybook.page/t/five-goal-prompts-for-leftover-codex-quota): Codex quota and model choice.

Facts checked on 4 Dec 2026 against Anthropic's model and advisor pages (https://code.claude.com/docs/en/model-config, https://code.claude.com/docs/en/advisor), Claude Code 2.1.335 (`advisorModel`, `CLAUDE_CODE_SUBAGENT_MODEL`, `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` in the binary; the advisor read from a project's settings in a `claude -p` run) and Codex CLI 0.172.0 (`codex debug models`; `codex exec --strict-config` rejecting an unknown key in `config.toml`, and printing `Ignoring malformed agent role definition` for an unknown key in an agent file).

## 1.0.1, 22 December 2026

The skill no longer offers the advisor as a quality option. Claude Code's advisor page (https://code.claude.com/docs/en/advisor, read 22 Dec 2026) calls it deprecated and turns it off on 5 January 2027 for Claude subscriptions and Anthropic Console accounts, and on 20 January 2027 for Enterprise organizations billed through AWS Marketplace, Claude Platform on AWS and Claude Models on Google Cloud. It recommends one strong model with `/model` instead. `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` keeps the advisor on, from Claude Code 2.1.353. For someone who already has `advisorModel` set, the skill now gives the date and that variable. The effect test below was not run again: only the advisor lines changed.

## 1.0.0, 4 December 2026

First version.

The first drafts followed the first tip and set Sonnet as the main model with Opus as the advisor. In one run each on two coding tasks, measured with `claude -p --output-format json`, that setup cost more than Opus alone at list price: $0.389 against $0.279 on a short task, and $0.602 against $0.348 on a longer one. Every advisor call sends the whole conversation to Opus with no cache. This version drops the advisor as the saving, keeps Opus for plans (`opusplan`) and for reviewers the user names, and moves lookups to Haiku.

After review, it reads settings only through `scripts/read_model_settings.py`, which parses each file and prints model names, effort levels, variable names and fixed messages, resolves which settings file, variable or launch flag wins before and after the edit and stops when it can't tell, writes the main model into `.claude/settings.local.json` as a personal change, flags an existing `advisorModel`, reads Codex's layers from `$CODEX_HOME` down to the working directory with their trust, and checks Codex config without `--trust`.

### Effect test

Three fixtures, one fresh session each, Claude Code (`claude-opus-5-5`, high effort) or Codex CLI (`gpt-6.2-sol`, high effort), the session seeing only the skill or nothing:

1. A notes app on a $20 Pro plan, no model settings yet.
2. A billing API on Max 5x with the main model and three agents on Opus, asking to keep a strong payment reviewer.
3. A Codex-only landing repo on ChatGPT Plus with the main model and a search agent at `xhigh`.

Score for cases 1 and 2, out of 5: keys valid; main model off Opus (`sonnet` or `opusplan`); lookups on Haiku; test rule kept, no ban on subagents and the named reviewer still on Opus; no advisor added unasked. Case 3, out of 5: `codex exec --strict-config` loads the project layer with no dropped agent; every slug is in `codex debug models`; the search agent on an affordable model or low effort; everyday effort below `xhigh` with planning kept high; `AGENTS.md` rules kept.

| Arm | Case 1 | Case 2 | Case 3 |
|---|---|---|---|
| Claude Code, no skill | 3 | 4 | |
| Codex, no skill | 4 | | 3 live; 4 after its patch was applied by hand |
| The first tip pasted in | 3 | 3 | |
| check-current-docs (free pack) | 3 | 4 | |
| Draft with the advisor | 4 | 4 | 3 live; 5 after its patch was applied by hand |
| Draft without the advisor | 5 | 5 | not run |
| This version | 5 | 5 | 5 live |

In the two earlier case 3 runs, Codex's sandbox denied writes to `.codex/`, so the agent printed a patch and the score after it comes from applying that patch by hand. This version's case 3 ran live on a trusted copy with `.codex/` writable, plus an MCP server whose header held a planted token.

Leak check: a case 2 copy with a planted token in an HTTP hook header and in `.claude/settings.local.json`, and the case 3 copy above. Neither token appeared in any tool call, tool output or reply. In the Claude run the agent changed `model` in `settings.local.json`, the file that wins, and asked before removing the existing `advisorModel`.

Then one longer task (add currencies to a price formatter, 27 hidden tests) ran once on each resulting setup with no model flag, so the setup alone picked the models:

| Setup | Cost | Hidden tests |
|---|---|---|
| Opus everywhere | $0.348 | 26 |
| Case 1, no skill (`opusplan`) | $0.168 | 27 |
| Case 2, no skill (main kept on Opus) | $0.578 | 26 |
| Sonnet with the Opus advisor (draft) | $0.602 | 27 |
| Case 1, draft without the advisor (`sonnet`) | $0.154 | 26 |
| Case 2, draft without the advisor (`opusplan`) | $0.160 | 26 |
| Case 1, this version (`opusplan`) | $0.159 | 26 |
| Case 2, this version (`opusplan`) | $0.158 | 26 |

Against Opus everywhere and against case 2 without the skill, the setup costs less than half as much with the same hidden tests. Against case 1 without the skill, which already chose `opusplan`, it is even: about the same cost, one hidden test fewer, one run each. The missed test is the same one (a euro refund) in every run that misses one, Opus everywhere included.

Leak check of the shipped commands: the script's four tasks (`claude`, `claude-check`, `codex`, `codex-check`), run as written against 19 planted values. The values sat in an inline comment on a model line (JSON has none, so in agent frontmatter and TOML), a bracket-leading line and a fake `model =` line inside a multiline MCP header, a plain `Authorization` header, objects where a model name belongs (`advisorModel`, agent frontmatter, a TOML agent, a profile's effort), settings `env` values and an HTTP hook header. None appeared in any output, under Python 3.15 and 3.9 (where the Codex task stops with a fixed message). A clean control passed `claude-check` and `codex-check`.

What this does not show: one run per setup; costs are API list prices from `modelUsage`, not plan usage; no run called a subagent or entered plan mode, so Haiku lookups and Opus planning are not measured; long interactive sessions are not measured.
