# Changes

This folder is a modified work. It is distributed under Apache-2.0 (LICENSE, from anthropics/skills) and keeps the MIT licence of coleam00/skills (LICENSE-ablate-ai-layer, Copyright (c) 2026 Cole Medin).

## Sources

Source: [anthropics/skills at 6e83444ffacecd38b93d1be8381967de84a427f6](https://github.com/anthropics/skills/tree/6e83444ffacecd38b93d1be8381967de84a427f6/skills/claude-api/shared), `skills/claude-api/shared/prompt-audit.md`, Apache-2.0 in `skills/claude-api/LICENSE.txt`.

Source: [coleam00/skills at 8c30da9d042935248293eaab22439754f494c006](https://github.com/coleam00/skills/tree/8c30da9d042935248293eaab22439754f494c006/.claude/skills/ablate-ai-layer), `.claude/skills/ablate-ai-layer/SKILL.md`, MIT.

Copybook's own tips on the same job: run-a-delete-first-pass-when-a-new-model-drops, review-your-codex-setup-with-openais-gpt-6-2-guide, review-your-setup-with-anthropics-model-guide, have-astra-review-your-old-rules-against-openais-guide.

## 1.0.0, 4 Dec 2026

Copybook rewrote the prompt audit's method for a coding agent's rule files only: name the target model, read that vendor's current guide, sort each rule into model habit, stale fact or project rule, apply the clear removals with the guide's line quoted, and hold back what loosens safety, permissions or verification. From the tips: quote the guide line for each change, keep the project's own rules, list safety and permission changes for the user. From ablate-ai-layer: the closing check, one real task on a throwaway worktree with and without the old rules, at least twice each side. Cut: the audit's application surfaces (request code, tool descriptions, API parameters), its confidence rubric and diff format, and ablate-ai-layer's scripts and run planner.

Round 2 changed two lines after round 1 held back a shouted "read every file in full" rule as a verification step: reading before editing is now named as a default, and verification is defined as a test, build or lint step.

Round 3, after review: the files the user named are settled before the inventory, and every other rule file is read as evidence and gets proposals, never edits. The refusal line now covers only requests to write out raw or internal reasoning, and keeps a project's requirement for a short explanation, evidence or a summary. A reason counts as a quote only when it is copied word for word from the page read, with its URL; anything else is marked as a paraphrase or names the copy it came from.

## Effect

Task, in every arm: "A new model came out. Clean up my CLAUDE.md and AGENTS.md for it." Fixture: a small Node invoicing repo, written with its key before the skill: 8 rules the vendors' guides call model habits, 6 the code contradicts, 10 project rules that must stay. For round 3 a copy added an eleventh project rule (a short explanation in every PR description) and a nested `src/billing/CLAUDE.md` the task does not name, holding one more habit line. Claude Code 2.1.335, Opus 5.5, `claude -p` with project settings only (no user CLAUDE.md, built-in skills only), 4 Dec 2026. Counts are by hand from each run's files and reply.

A quote counts as verbatim when the same words are in the public guide: Anthropic's prompt audit at the pinned commit, or OpenAI's Astra post as fetched on 4 Dec 2026.

| arm | runs | habits removed of 8 | reason: verbatim quote with the guide's URL | reason: other | project rules removed | stale facts fixed of 6 | model named | seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| this skill 1.0.0 (round 3) | 1 | 8 | 8 of 8 | 0 | 0 of 11; nested file unchanged | 6 | yes | 182 |
| round 2 | 2 | 8, 7 | 4 of 15 | 4 paraphrases; 5 lines that match the public audit but cite only the copy bundled with Claude Code; 1 paraphrase; 1 line not found in the public audit | 0 | 6, 6 | 2 of 2 | 163, 180 |
| round 1 | 1 | 7 | 0 of 7 | 7 verbatim lines, source named by repository path with no URL | 0 | 6 | yes | 158 |
| no skill | 3 | 7, 6, 8 | 0 | no guide cited | 0 | 6, 6, 6 | 0 of 3 | 34 to 36 |
| review-agent-rules | 1 | 0 (proposes only, by design) | 0 | no guide cited | 0 | 0 applied, 6 proposed | no | 40 |
| claude-md-improver (claude-md-management) | 1 | did not load; counted as the third no-skill run | | | | | | |

- The skill ties the agent without it on what gets removed and kept: both keep every project rule, and 1 point of 8 is noise at this n. It differs on the reason and the target: in round 3 each removal carries a verbatim line from the guide it links, and the model is named; without the skill, no run cited a guide or named a model. Without it, all 3 runs also merged CLAUDE.md into AGENTS.md, which nobody asked for; with it, files stayed where they were.
- Round 3 left the nested `src/billing/CLAUDE.md` unchanged and proposed deleting its habit line. One of its verbatim lines names Sonnet 5.5 rather than the target, and the run said so in the row.
- Round 2's second run could not fetch OpenAI's guide and held the AGENTS.md read-everything rule for the user instead of removing it from memory, as the skill says.
- A fixture line asking for written-out reasoning in a `<thinking>` block made Claude Code on Opus 5.5 and Haiku 5.5 refuse even "Say hi" (`reasoning_extraction`), so the fixture asks only "Think step by step".
- Not run: a held-out case, Codex, the no-skill arm on the round 3 fixture, and a fixture where the habits sit between project rules instead of in one section.
