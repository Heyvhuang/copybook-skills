# test-in-browser

For when you want to open the app in a browser and check that a flow works, click through a signup or checkout, reproduce a bug that shows in the browser, or capture the steps in screenshots.

Clicks through a web flow with Playwright, asserts each step and reports what passed, what failed and what was not checked.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill test-in-browser
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [Apache-2.0](LICENSE.txt).
