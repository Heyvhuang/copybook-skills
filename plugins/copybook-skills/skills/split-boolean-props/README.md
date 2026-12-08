# split-boolean-props

For when a React component has too many boolean props, its API is a mess, or a request asks to refactor props, use compound components, or add another mode.

Reshapes boolean flags into explicit variants or composed parts, adds the new case without another boolean, and verifies every existing call site renders the same.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill split-boolean-props
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [CC-BY-4.0](LICENSE).
