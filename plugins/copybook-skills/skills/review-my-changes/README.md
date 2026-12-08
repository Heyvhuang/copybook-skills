# review-my-changes

For when you want to review a branch, a pull request, a diff, a patch or your work in progress before merging, want a read-only pre-merge pass, or ask what a change or a dependency bump might break (affected callers, blast radius).

Reviews a branch before merge: follows each changed function to its callers outside the diff, proves each bug by running it and ranks them.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill review-my-changes
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
