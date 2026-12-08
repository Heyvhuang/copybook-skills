# find-root-cause

For when something is broken: a bug, a failing test, a build error, "it doesn't work", or a fix that didn't hold.

Reproduces a bug, traces it to the line where it starts, proves one cause and fixes every copy; stops after two failed fixes.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill find-root-cause
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
