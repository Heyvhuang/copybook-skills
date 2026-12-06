# skills

Renamed to copybook-skills, with the same 27 skills under the same names. Install copybook-skills@copybook and remove skills@copybook.

In Claude Code, add `--scope project` to the last two lines if you installed it in a project:

```bash
claude plugin marketplace update copybook
claude plugin install copybook-skills@copybook --scope user
claude plugin uninstall skills@copybook --scope user
```

In Codex:

```bash
codex plugin marketplace upgrade copybook
codex plugin add copybook-skills@copybook
codex plugin remove skills@copybook
```

Every skill and the other ways to install are in the [README](https://github.com/Heyvhuang/copybook-skills#skills).
