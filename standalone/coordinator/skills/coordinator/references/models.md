# Models and effort

The one place for exact model IDs and effort in a coordinator run; in that run it replaces parallel-goal-fleet's model and effort defaults. The table holds the defaults the example run used, as written on 16 Nov 2026, with that run's reasons. They are an example, not a ranking: put in the models your account offers, and change a row when a run has shown how a model does, never just because a newer one came out. Herdr launch flags: SKILL.md (Runtime) and `references/herdr.md` §0; T3 option ids: `references/t3.md`; Orca flags: `references/orca.md`; Paseo fields and the user's profiles: `references/paseo.md`.

## Overrides

- The user's explicit choice wins: a model for one lane, or a policy for the run ("Opus for every review"). Write it in the run record with where it came from.
- Write the model and effort each lane actually starts on in the Lanes table (`Kind / model / effort`), and update the cell if the lane restarts on another.
- A fallback (end of "Reaching each model") goes in the record with its reason; never swap models silently.

## Defaults (example run, 16 Nov 2026)

| Work | Model / effort | Why |
| --- | --- | --- |
| Front end, design drafts, UI polish, logo, motion | Claude Opus 5.5 (`claude-opus-5-5`), high; xhigh for design drafts or the judging lane | Opus writes the design directly from the first step; Codex never edits front-end files. |
| Back end, SQL, migrations, payments, MCP | Codex `gpt-6.1-sol`; xhigh when hard or risky, else high | Strong at back-end work. |
| Review of risky changes or difficult cross-module diagnosis | Codex `gpt-6-astra`, xhigh when warranted | Raise effort for money, sign-in or permissions, outbound messages, durable writes to external systems or production, privacy, or costly cross-module failures. Name the exact head, affected paths and shared callers, and why they need deeper review. |
| Routine review, test-only follow-ups, scans, audits | Codex `gpt-6.1-sol`, high | Start here. Apply the risk row if a test change alters the evidence for a required check on a sensitive path. Codex may review front-end lanes; it never edits them. |
| Gates, ship lane, mechanical follow-ups | Codex `gpt-6.1-sol`, medium (Opus 5.5 medium for front-end files) | Long, mechanical work. |
| Lists, extraction, formatting | Claude Sonnet 5.5 (`claude-sonnet-5-5`), medium | Cheap volume. |
| Reader for what users see and read (Review, below) | Gemini 4 Argon through an approved route (an Antigravity lane, or `scripts/gemini.mjs`) | Report only. Another vendor's read of the screenshots and words, beside code review. |

Fable is not in the table. `max` only when the user asks; an Opus max round took over an hour on a loaded machine.

For money and auth, the example run used two reviewers on different models because each caught a serious defect the other missed. Adopt that per run when the stakes justify it.

Codex flags inherit the host's sandbox and network settings; `--add-dir` adds a writable directory, it does not make a reviewer read-only. With full access, "read-only" (reviewers, the reader in Review) is something the brief asks for and the coordinator checks in the diff.

## Review

**Who counts as a reviewer.** Define three review jobs for the run and map each to a model and effort your runtime can start: a routine code review lane (the routine row above), a higher-effort lane for risky changes (the risk row), and an independent second code reviewer on another model when the change calls for one (money and auth, above). Start the selected reviewer as a lane, with a brief and a review file. Write its role in the Lanes table's Kind cell beside the model and effort it actually ran on; its review file names the revision it reviewed and its findings. A harness helper (a subagent, a quick second opinion) can assist your own checks, but it never stands in for a review lane, and the record never lists it as a reviewer. The reader below adds evidence beside code review; it is not a code review.

**Review scores.** Every review brief, on any model, asks the reviewer to rate each finding from 1 to 10 for how often it would happen and how bad it would be, and to multiply the two. Set a threshold for the project: 15 is a starting point to try, then tune it. A finding below the threshold goes into the record or an issue for later, not into the repair message, and does not block the merge. A confirmed finding involving money, privacy or sign-in with a severity of 8 or more is always fixed, whatever its product. The score only ranks extra findings: a failed required check, a broken stated requirement or a crossed release boundary blocks whatever its score (`references/pipeline.md`, What blocks a review). Before dispatching a repair, verify the triggering path and the scores: a frequency above 2 needs evidence of a path users take, not a setting the project doesn't use or a fault injected by hand. The rule comes from a [Copybook tip](https://copybook.page/t/bug-score-rule-for-astras-code-reviews) that stops a loop in which a reviewer flags a case that almost never happens, the builder fixes it, and the next round flags another. The tip starts at 5. At 5, rare cases of middling severity kept changes in review for several rounds, which is why 15 is the one to try; its effect has not been measured yet.

**Reader for what users see and read.** When a change affects what users see or read, start a report-only reader from another vendor beside code review, where a provider and the transfer of the evidence to it are approved for the run. Give it before and after screenshots at the changed widths and themes, or the old and new text in each changed language, and both when both change. Do the same for visual drafts the user will choose between. Read again when the evidence changes, and skip it for back-end, test-only and tooling changes with no screen or words. Its file is `<run-dir>/review-<lane>-reader.md`, ending `REVIEW-READY <lane>-reader <verdict>`. Check each finding against the screenshot or text it names; a confirmed finding gets a score and goes into the repair message like any reviewer's, and a wrong one is dropped. You own the merge recommendation: the reader never approves or blocks a merge alone. When no approved reader is available, write "Reader skipped: <reason>" in the record and go on.

## Quota

Weekly quotas are shared by every project on the machine. Claude Code usage shows on a worker's status line or `/usage`; Codex shows `weekly NN% left`. For unattended runs ask the user for a stop threshold.

Some plans keep running on paid credits once the quota is used up. Before an unattended run, agree with the user whether lanes may use credits and where they stop (an amount, or none at all), and write it with the run's grant. Once a run is on credits, say so in the record and in progress reports.

## Reaching each model

| Model | Herdr | T3 Code | Orca | Paseo |
| --- | --- | --- | --- | --- |
| Claude | `--kind claude`, `--model <id>` | `claudeAgent` child task, option `effort` | `--agent claude --model <id> --effort <e>` | `create_agent` `provider: "claude/<id>"` (or a custom Claude provider for another account), `settings.thinkingOptionId` |
| Codex | `--kind codex`, `-m <id>` | `codex` child task, option `reasoningEffort` | `--agent codex --model <id> --effort <e>` (no speed-tier flag: `references/orca.md`) | `create_agent` `provider: "codex/<id>"`, `settings.thinkingOptionId`, speed tier in `settings.features.service_tier` |
| Gemini (a report-only reader through Antigravity's `agy`) | `--kind agy -- --model gemini-4-argon-<low/medium/high> --dangerously-skip-permissions` (measured: one query task, Nov 2026) | `antigravity` child task, option `thinking_level` (low, medium, high) (measured: one query and one commit lane, Nov 2026) | `--agent antigravity --model <id>` (measured once: `references/orca.md`, Trial) | `create_agent` `provider: "antigravity/<id>"`, the profile's `settings.modeId` (`full-access` with no profile) (measured once: `references/paseo.md`, Trial) |

Antigravity's FAQ warns that third-party agents driving `agy` on consumer plans can lead to account suspension; `scripts/gemini.mjs` through the Vercel AI Gateway (Gemini, below) is the alternative.

When a model is out of reach (quota, outage, provider disabled): Codex Astra review → Codex Sol xhigh plus a second Claude reviewer, flagged in the record; reader for what users see and read → `scripts/gemini.mjs` if you set it up, else a second Claude reviewer, flagged in the record as the same vendor, else decide alone and mark the decision for the user's confirmation; front-end work never falls back to Codex.

## Gemini route (optional)

One route for the reader in Review, above. For copy, ask it to check wording and tone in the languages used. For visual review, give it the screenshots and the brief, and choose a model that accepts images. Give either reviewer the applicable rules and the run's taste notes (`<run-dir>/taste.md`).

Run `node <skill>/scripts/gemini.mjs <prompt.md> <out.md> [images…]` to send text and images through the Vercel AI Gateway, with no tools. Set `GEMINI_MODEL` to an available Gateway model ID for the review and use `AI_GATEWAY_API_KEY` for access. Use the helper only where the user agreed to the cost.

## Images

Follow the image-review rule the run sets. The example run had Claude and Gemini both pass each generated image before it went on the site; if one of them couldn't review, the image waited. Generation costs credits: stay inside the budget the user gave. Generate through the project's own image account, never another product's; if a lane used the wrong one, save the outputs, delete what it created there, and switch.
