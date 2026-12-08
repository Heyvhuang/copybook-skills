# write-codex-goal

For when you want a prompt to paste into Codex so it keeps working on its own: an overnight or unattended run, a /goal prompt, using leftover Codex quota before it resets, or a long cleanup, audit or refactor Codex should finish without you.

Writes one /goal prompt for an unattended Codex run that reads each named skill by its path, ends on a finish a command checks, and starts read-only jobs read-only.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill write-codex-goal
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [CC-BY-4.0](LICENSE).
