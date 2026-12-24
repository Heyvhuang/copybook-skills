# what-i-mean

For when you say "say it for me", "I'm rambling", "you know what I mean" in any language, or talk a task through loosely by voice, even if the task itself looks simple.

Works out what you meant from a loose message, does the work, and tells you the word you were looking for. The reply opens with your thought in one or two clear sentences. It waits for your yes before it deletes, pays, publishes or sends. In Codex, call it with $what-i-mean.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill what-i-mean
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
