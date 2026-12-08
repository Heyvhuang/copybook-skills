# test-ui-worst-case

For when you want to stress-test a component or screen, try the worst case, find edge cases in a list, card or table, or check it survives real data before launch.

Renders a component with the worst real data at phone and desktop width, measures what breaks and fixes the component, not the data.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill test-ui-worst-case
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
