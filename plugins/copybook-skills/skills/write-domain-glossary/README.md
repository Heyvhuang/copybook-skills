# write-domain-glossary

For when you are writing a glossary, sorting out inconsistent naming or terminology, building a domain model or ubiquitous language, asking what to call a concept, or deciding on a naming ADR.

Writes GLOSSARY.md with one term per concept, the aliases to stop using, and every file where two concepts share one word.

## Install

With the whole free pack in Claude Code (Codex and other agents: [the pack's README](../../README.md#install)):

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Only this skill, in any agent:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill write-domain-glossary
```

## Files

[SKILL.md](SKILL.md) holds the steps your agent follows. [CHANGES.md](CHANGES.md) names the source at a fixed commit and what Copybook changed. Licence: [MIT](LICENSE).
