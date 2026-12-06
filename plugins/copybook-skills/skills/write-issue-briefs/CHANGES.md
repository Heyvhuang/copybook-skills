# Changes

Source: [mattpocock/skills at commit fe3b143d813e0d9f0b22531e4e4c5f239745d643](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/triage), `skills/engineering/triage/SKILL.md`.

The source MIT licence is retained in LICENSE.

Drafted by Gemini 4 Neon from the spec, 2 Dec 2026.

## 5 December 2026

Step 1 takes the issue count from the tracker's own total and reads up to it, counts the outside PRs it reads, and says how many items it did not read. One run each on Copybook's own backlog (162 open issues by GitHub's search total, no outside PRs), Claude Code `claude-opus-5-5` at high effort:

- Earlier text. Trace: listed with `--limit 100` and printed 100 issue bodies. Report: "I went through all 88 open issues". 14 ready briefs.
- This change's first wording (`--limit 1000`). Trace: counted 162 and printed all 162 bodies. Report: checked about 24 against the code and grouped about 115 as read but not checked. 12 ready briefs.

Five briefs from the earlier run checked by hand against the code all held (#820, #1136, #1221, #1046, #1161). This wording was not rerun as a whole; its commands were checked read-only against GitHub: the search total is 162 and `gh issue list --limit 162` returns 162, and a large repository's total (18,660 open issues) shows where a fixed `--limit 1000` would have cut off.
