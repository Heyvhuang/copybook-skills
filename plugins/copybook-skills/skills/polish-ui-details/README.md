# polish-ui-details

For when you want to polish the UI, make it feel better, make buttons feel nicer, fix small details or micro-interactions, or run a final pass on a component that feels cheap.

Finds and applies targeted last-10% fixes for hit areas, tabular digits, named interruptible transitions, first-load motion, reduced motion, balanced headings, and image outlines without changing project tokens or desktop layout.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill polish-ui-details
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
