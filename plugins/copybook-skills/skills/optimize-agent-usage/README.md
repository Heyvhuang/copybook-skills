# optimize-agent-usage

For when Claude Code or Codex runs out of usage before the day or week is over, when you want to make a plan's limit or quota last longer, cut token use, or move work to cheaper models without the work getting worse.

Moves routine work to a cheaper model, keeps the strongest one for plans and named reviews, sends lookups to the fastest model, and checks the config loads.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill optimize-agent-usage
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [CC-BY-4.0](LICENSE).
