# add-pre-commit-checks

For when you want to add pre-commit hooks, set up Husky or lint-staged, stop bad commits, or run Prettier and type checks on commit.

Sets up a pre-commit hook that formats staged files, type-checks with the project config, and runs related tests, proven by blocked and fast commits.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill add-pre-commit-checks
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
