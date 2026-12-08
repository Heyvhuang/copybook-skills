# optimize-hot-path

For when you say this is slow, want to speed up a function, optimize a hot path, profile and optimize, rewrite the slow part, make a script faster, or port it to Rust.

Profiles the real workload, records real calls, and delivers one faster function backed by exact replay checks and median timings across repeated runs.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill optimize-hot-path
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
