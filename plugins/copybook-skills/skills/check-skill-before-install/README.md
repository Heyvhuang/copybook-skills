# check-skill-before-install

For when you want to find a skill for a task, to check if a skill could help, to learn how to do something with an agent, to pick a plugin, or to install a skill.

Finds two or three candidate skills, reads each one for scripts, network calls, file writes, licence, and name clashes, and suggests an install command only if a skill passes the checks.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill check-skill-before-install
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
