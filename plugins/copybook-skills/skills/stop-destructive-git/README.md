# stop-destructive-git

For when you want to block git push, stop force-pushing, add a git safety hook or guardrails, protect a branch, or stop an agent resetting work.

Installs a Claude Code PreToolUse hook that parses Bash commands into real tokens and blocks destructive git actions, verified with piped JSON tests.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill stop-destructive-git
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
