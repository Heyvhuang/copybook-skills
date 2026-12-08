# find-stale-docs

For when docs may be out of date, a README looks stale, docs drifted after a refactor, or you want to verify setup instructions still work.

Audits doc claims against the codebase and lists each stale line with concrete proof and a one-line fix.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill find-stale-docs
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
