# polish-video-motion

For when a rendered film or animation feels off, stiff, floaty, rushed, cheap or generated, or when you want to polish its motion, easing, timing, cursor, holds or transitions.

Polishes a rendered film in three measured rounds (easing, cursor, holds) and lists each change with its second.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill polish-video-motion
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [Apache-2.0](LICENSE).
