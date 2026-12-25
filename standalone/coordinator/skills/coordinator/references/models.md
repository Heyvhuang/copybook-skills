# Models and effort

Use this table for a coordinator run. Model names are examples to check against the current host. The dated example run records what was available then. It grants no permissions.

## Overrides

- The user's explicit choice wins: a model for one lane, or a policy for the run ("Opus for every review"). Write it in the run record with where it came from.
- Write the model and effort each lane actually starts on in the Lanes table (`Kind / model / effort`), and update the cell if the lane restarts on another.
- A fallback (end of "Reaching each model") goes in the record with its reason; never swap models silently.

## Choosing a model when several are available

Start with the user's choice, the current owner and required controls. Check risk, access, privacy, budget and reviewer independence before effort. Keep one author through focused verification when practical. For interchangeable roles, compare outcomes on similar tasks under the same constraints. Prefer successful acceptance with fewer corrections, then shorter time to acceptance. Use spare capacity to break a tie. Never split a job just to fill a quota.

These are starting points when the host offers the named models. Use a permitted equivalent when necessary, preserve the checks and record the reason.

| Work | Model / effort | Why |
| --- | --- | --- |
| Complete feature or interface from an approved design | GPT-6.3 Astra (`gpt-6.3-astra`), high | Keep the author responsible for the whole feature and focused tests. Risk takes precedence. |
| Architecture, hard diagnosis, interacting flags and release impact | Astra, xhigh, read-only | Trace the actual caller, affected users, environment and recovery. Use an independent reader for material decisions. |
| Small fix, script or test execution | GPT-6.2 Sol (`gpt-6.2-sol`), medium | Run the specified checks and verify they exercised the intended behavior. |
| Routine code review | Sol, xhigh, read-only | Review the exact candidate independently. Reuse the reviewer for a focused recheck. |
| Sensitive implementation and review | Sol xhigh author, separate Astra xhigh reviewer | Treat payments, credits, tax, sign-in, permissions, privacy, migrations and deletion as sensitive in any layer. Use the additional review below. |
| Original design, editorial judgment or a consequential recommendation | Claude Opus (`claude-opus-5-5`), high or xhigh | For a blind check, obtain a fresh judgment from source material before sharing the draft with that reader. |
| Visual or copy feedback, extraction | Approved Gemini reader for feedback, Sonnet medium for extraction | Keep the reader separate from the author and from code review. The Gemini reader only reports findings. |

Set effort explicitly. Keep routine work bounded. Raise effort for a specific unresolved dependency or conflicting evidence. Do not enable maximum effort, persistent sessions or extra billing automatically.

For money, credits, tax and authentication, use two independent code reviewers on different models, for example Astra xhigh and Opus high. Keep both separate from the author. A passing test, a visual opinion and a release decision each answer different questions.

For Codex readers enforce `-s read-only` or the host's verified read-only mode. Check effective settings. A prompt alone cannot prevent writes. If isolation is unavailable, hold the review until an eligible reader is available. The coordinator saves the returned report with its completion line.

## Review

**Who counts as a reviewer.** Define three review jobs for the run and map each to a model and effort your runtime can start: a routine code review lane (the routine row above), a higher-effort lane for risky changes (the risk row), and an independent second code reviewer on another model when the change calls for one (money and auth, above). Start the selected reviewer as a lane, with a brief and a review file. Write its role in the Lanes table's Kind cell beside the model and effort it actually ran on; its review file names the revision it reviewed and its findings. A harness helper (a subagent, a quick second opinion) can assist your own checks, but it never stands in for a review lane, and the record never lists it as a reviewer. The reader below adds evidence beside code review; it is not a code review.

**Review scores.** Every review brief, on any model, asks the reviewer to rate each finding from 1 to 10 for how often it would happen and how bad it would be, and to multiply the two. Set a threshold for the project: 15 is a starting point to try, then tune it. A finding below the threshold goes into the record or an issue for later, not into the repair message, and does not block the merge. A confirmed finding involving money, privacy or sign-in with a severity of 8 or more is always fixed, whatever its product. The score only ranks extra findings: a failed required check, a broken stated requirement or a crossed release boundary blocks whatever its score (`references/pipeline.md`, What blocks a review). Before dispatching a repair, verify the triggering path and the scores: a frequency above 2 needs evidence of a path users take, not a setting the project doesn't use or a fault injected by hand. The rule comes from a [Copybook tip](https://copybook.page/t/bug-score-rule-for-astras-code-reviews) that stops a loop in which a reviewer flags a case that almost never happens, the builder fixes it, and the next round flags another. The tip starts at 5. At 5, rare cases of middling severity kept changes in review for several rounds, which is why 15 is the one to try; its effect has not been measured yet.

**Reader for what users see and read.** When a change affects what users see or read, use a report-only reader from another vendor beside code review. Use a provider approved for the run and send only the evidence approved for that provider. Give the reader before and after screenshots at the changed widths and themes, or the old and new text in each changed language, and both when both change. Do the same for visual drafts the user will choose between. Ask the reader again when the evidence changes. Skip the reader for back-end, test-only and tooling changes with no screen or words. Save the reader's report to `<run-dir>/review-<lane>-reader.md`, ending `REVIEW-READY <lane>-reader <verdict>`. Check each finding against the screenshot or text it names; a confirmed finding gets a score and goes into the repair message like any reviewer's, and a wrong one is dropped. You own the merge recommendation: the reader never approves or blocks a merge alone. When no approved reader is available, write "Reader skipped: <reason>" in the record and go on.

## Quota

Weekly quotas are shared by every project on the machine. Claude Code usage shows on a worker's status line or `/usage`; Codex shows `weekly NN% left`. For unattended runs ask the user for a stop threshold.

Some plans keep running on paid credits once the quota is used up. Before an unattended run, agree with the user whether lanes may use credits and where they stop (an amount, or none at all), and write it with the run's grant. Once a run is on credits, say so in the record and in progress reports.

## Reaching each model

For Raycast Agents, check available models with `agents__list-models` and pass `model` and `effort` to `threads__start`. For Amp, use the runner's supported values in `create_thread`. `get_thread_status` shows the effective model and effort once the lane has run. Record requested settings separately from verified ones. If a required restriction or model cannot be confirmed, hold that assignment.

| Model | Herdr | T3 Code | Orca | Paseo |
| --- | --- | --- | --- | --- |
| Claude | `--kind claude`, `--model <id>` | `claudeAgent` child task, option `effort` | `--agent claude --model <id> --effort <e>` | `create_agent` `provider: "claude/<id>"` (or a custom Claude provider for another account), `settings.thinkingOptionId` |
| Codex | `--kind codex`, `-m <id>` | `codex` child task, option `reasoningEffort` | `--agent codex --model <id> --effort <e>` (no speed-tier flag: `references/orca.md`) | `create_agent` `provider: "codex/<id>"`, `settings.thinkingOptionId`, speed tier in `settings.features.service_tier` |

If the assigned model is unavailable, check whether the cause is the account, quota or model. Keep a compatible owner for follow-ups. Use only an eligible fallback that retains permissions, independent review and the required evidence. Record the substitution. If a mandatory reviewer is unavailable, keep that decision open and continue unrelated work.

## Gemini routes

Use an approved provider and a route allowed by the user's plan. The paid API options below are optional and require explicit approval for cost and data sharing. This public setup does not use `agy` for any lane, including readers. Check your provider's [current terms](https://antigravity.google/terms) before choosing a route. Never reuse a personal sign-in as an API credential.

For copy, supply the exact text and languages. For visuals, send the screenshots, user goal and applicable criteria. Ask for visible evidence only. Allow a clean result and avoid giving the reader the author's preferred conclusion.

- **Vercel AI Gateway.** The optional `scripts/gemini.mjs` uses `AI_GATEWAY_API_KEY`. Verify an available model and the approved spending limit before running it. Set `GEMINI_MODEL` explicitly to the approved model. Run `GEMINI_ROOT=<run-dir> node <skill>/scripts/gemini.mjs <prompt.md> <run-dir>/review-<lane>-reader.md [images…]` with all inputs and output inside the run directory.
  Use a trusted run directory for `GEMINI_ROOT`. Keep the root and its input and output paths stable until the call exits.
- **Gemini API key.** If you already have a paid Gemini API key, send the prompt and any images directly using the [Gemini API quickstart](https://aistudio.google.com/docs/get-started). Read the key from the environment. Never print it, log it, write it to a file or put it in a command line.
- **Google Cloud pay-as-you-go.** If you already have a billed Google Cloud project, send the prompt and any images directly using Application Default Credentials and the [Google Cloud quickstart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start). Let the client library find credentials. Keep credential material out of output, logs, files and command lines.

Keep every call report-only with no tools. Use a route only when the user agreed to the cost. Ask the reader to end its report with `REVIEW-READY <lane>-reader <verdict>` and save the response to `<run-dir>/review-<lane>-reader.md` whichever route you use.

## Images

Follow the image-review rule the run sets. The example run had Claude and Gemini both pass each generated image before it went on the site; if one of them couldn't review, the image waited. Generation costs credits: stay inside the budget the user gave. Generate through the project's own image account, never another product's; if a lane used the wrong one, save the outputs, delete what it created there, and switch.
