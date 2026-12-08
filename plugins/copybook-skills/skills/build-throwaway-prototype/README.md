# build-throwaway-prototype

For when you want to prototype, spike, try an idea out quickly, sanity-check a state model or logic, or mock up what a UI should look like.

Builds a throwaway prototype that answers one named design question from one command or one HTML file while leaving production code untouched.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill build-throwaway-prototype
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
