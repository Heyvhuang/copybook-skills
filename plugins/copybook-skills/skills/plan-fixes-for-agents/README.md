# plan-fixes-for-agents

For when you want to audit a codebase and write plans, decide what to fix next, improve a repo without touching it, or make a backlog for Codex or a smaller model to run.

Audits the repo read-only and writes ranked, self-contained fix plans with exact verification commands so another agent can land each change cold.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill plan-fixes-for-agents
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
