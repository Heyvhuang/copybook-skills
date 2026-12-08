# trim-rules-for-model

For when a new model came out and you want to clean up CLAUDE.md, AGENTS.md, rules or skills for it, or when the agent over-reads, over-checks, stops early or ignores your formatting after a model switch.

Names the new model, reads its vendor's prompting guide and removes each rule the model no longer needs from CLAUDE.md and AGENTS.md, with the guide's line quoted, while every project rule stays.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill trim-rules-for-model
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [Apache-2.0](LICENSE).
