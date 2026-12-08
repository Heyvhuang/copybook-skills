# check-current-docs

For when you want to use the latest docs, check if an API is still current, check which version the project is on, follow modern HTML or CSS best practices, or avoid outdated patterns; also when adding or changing code that calls a library pinned in the project, such as validation with a schema library.

Reads the project lockfile and manifest, checks the official docs or browser guidance for the exact pinned versions, implements the current pattern without deprecated calls, and cites each choice with its URL, version, and date read.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill check-current-docs
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [Apache-2.0](LICENSE).
