# say-tasks-clearly

For when you want to practise saying tasks to an agent, or ask how you should have said a task or what you left out when you said it.

Tells you what it would build from your words, asks about the one thing you left out, says what that is called, then has you say the whole task again. While you practise, it changes no files. In Codex, call it with $say-tasks-clearly.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill say-tasks-clearly
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
