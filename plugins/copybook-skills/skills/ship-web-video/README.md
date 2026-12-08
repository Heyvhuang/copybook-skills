# ship-web-video

For when a finished film or UI loop has to go on a website, landing page, docs page or README: encoding it for the web, a poster, autoplay or play-on-click, a reserved box, reduced motion, a file-size budget, or checking it does not slow the page or shift the layout.

Gets a finished video onto a web page: small files with no audio track, a poster, the markup and the checks.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill ship-web-video
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [Apache-2.0](LICENSE).
