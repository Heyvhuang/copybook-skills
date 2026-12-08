# run-affected-tests

For when tests take too long and you want to run only the tests that matter, see which tests cover a change, check test impact, or skip the full suite.

Selects and runs the smallest set of affected tests, states why each test belongs, and widens for blind spots the import graph misses.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill run-affected-tests
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [CC-BY-4.0](LICENSE).
