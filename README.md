<a href="https://copybook.page/3d-games/playable-synth">
  <picture>
    <source media="(max-width: 600px)" srcset=".github/assets/opening-phone.webp">
    <img alt="Copy a prompt. Paste it into your agent. Made. A prompt on a slip of paper, an agent working through it, and what it made: a small off-white synthesizer with coloured knobs and an orange screen. Opens its page, where you can play it and copy the prompt." src=".github/assets/opening.webp">
  </picture>
</a>

# Copybook

Prompts, rules and skills for coding agents, ready to copy from [copybook.page](https://copybook.page). Install the plugin and ask for work as usual: your agent finds the tip that fits and follows it.

## Install

### Claude Code

```text
/plugin install copybook --marketplace Heyvhuang/copybook-skills
```

### Codex

```bash
codex plugin marketplace add Heyvhuang/copybook-skills
codex plugin add copybook@copybook
```

### Cursor, Copilot, Gemini CLI and others

```bash
npx skills@latest add Heyvhuang/copybook-skills
```

When it asks which skills to take, choose `copybook` and the 7 that end in `-tips`.

The plugin holds only Markdown, YAML, JSON and PNG files and installs no scripts, hooks or MCP server.

The [coordinator](#coordinator) and the [31 skills](#skills) are separate installs.

<details>
<summary>Updates, older versions and ChatGPT workspaces</summary>

To keep it up to date, open `/plugin` → **Marketplaces** → **copybook** → **Enable auto-update**. Do this once. Claude Code then checks for updates at startup.

From a terminal, or for an agent to run:

```bash
claude plugin install copybook --marketplace Heyvhuang/copybook-skills
```

Claude Code before 2.1.275:

```text
/plugin marketplace add Heyvhuang/copybook-skills
```

```text
/plugin install copybook@copybook
```

**ChatGPT workspace.** A workspace admin opens **Admin → Plugins → Add → Import marketplace**. Enter `https://github.com/Heyvhuang/copybook-skills` as the source, leave Path empty and use `main` for Branch.

Members install `copybook` once. ChatGPT syncs the marketplace daily. A ZIP uploaded through **Skills** stays at the uploaded version.

Install it one way per agent: the plugin and the skills.sh copy together list every skill twice.

`copybook` loads by itself and reads 7 topic lists beside it. Claude Code's / menu and Codex's $ picker show only Copybook. Some rules tips carry a check, a hook or script Copybook ran, which you add yourself if you want it.

</details>

## Unslop prompt: stop your AI-built website from looking AI-generated

Paste this into Claude Code, in your project:

```text
Take the AI look out of this page. Keep its features, facts and section order. Change the craft, and any words that could sit on another company's site.

1. Audit: save a copy of the page first. Then list every sign of AI slop and where it is, worst first. Look for purple gradients, glows, gradient text, emoji labels, "New ✨" badges, all-caps labels with wide letter spacing, animations that never stop, and uneven spacing.

2. Direction: think of three real things this product's customers know, such as a paper form, a tool, a place or a habit. Choose the one that would make the least sense on another company's page, and build the whole page out of it. Before you start, tell me in three lines: the thing, the one spot that gets rich color and detail while everything else stays quiet, and the one small detail only this product would have.

3. Passes: go through the whole page in this order: spacing, color, icons, copy, type, layout, details, visuals, motion.
- Spacing: everything on a 4px grid, things of the same kind the same size
- Color: one slightly tinted neutral scale, three text levels, one accent color. No hue gradients, glows or colored shadows
- Icons: swap emoji for one set of line icons, same size and stroke width
- Copy: no exclamation marks, no "Welcome back!" headings, no words like seamless or supercharge
- Motion: remove looping animations, transition-all and hover scale-ups

4. Check: swap in another company's product name. If the page still makes sense, it isn't distinctive enough yet, so push the real thing and the small detail further. Then open the page 1280 and 390 pixels wide, fix what is cut off or hard to read, and show me before and after, the signs you found, and any you left in and why.
```

| Before | After |
| --- | --- |
| ![An invoice app’s page in purple, with glows, gradient text and emoji on every label](.github/assets/design-before.webp) | ![The same page in pale green, with one headline and an invoice under three stickers that say ahem, louder each time](.github/assets/design-after.webp) |

We made up this page as a test. One run on Opus 5.6 took it from the left picture to the right one (1 January 2027). [15 more prompts for the same job](https://copybook.page/design), 6 of them with a picture of the result.

## Play it, then make your own

37 finished pieces are free. Each page has the piece to play and the whole prompt to copy.

<a href="https://copybook.page/3d-games/coast-road-at-sunset"><img alt="Race the sunset to a lighthouse. A small teal car with a surfboard on its roof on a coast road at sunset." src=".github/assets/piece-coast-road-at-sunset.webp" width="415"></a> <a href="https://copybook.page/3d-games/your-name-in-balloons"><img alt="Write your name in foil balloons. HELLO in shiny foil balloon letters, rose gold, blue, silver and red, on ribbons." src=".github/assets/piece-your-name-in-balloons.webp" width="415"></a> <a href="https://copybook.page/3d-games/tear-off-ticket"><img alt="Print a ticket to anywhere. A cream enamel press with brass teeth releases a torn ferry ticket for the Isle of Skye." src=".github/assets/piece-tear-off-ticket.webp" width="415"></a> <a href="https://copybook.page/3d-games/pencil-race"><img alt="Race through a pencil drawing. An old racing car on a country track, all drawn in coloured pencil hatching." src=".github/assets/piece-pencil-race.webp" width="415"></a>

[Whole gallery](https://copybook.page/3d-games)

## Most copied

The tips readers copied most on copybook.page in the 30 days to 30 Dec 2026.

- **[Two AGENTS.md lines: less text, UX/DX/AX](https://copybook.page/t/two-agents-md-lines-for-vibecoders)**<br>Agents fill screens with taglines and helper text: one line keeps new screens clear, one weighs users, developers and agents.
- **[Claude Code prompt for HTML diagrams](https://copybook.page/t/make-html-pages-you-get-at-a-glance)**<br>When a page reads like a wall of text, show the main ideas in diagrams and keep the details in tooltips and toggles.
- **[5 design prompts, from references to polish](https://copybook.page/t/five-design-prompts-from-references-to-polish)**<br>Your site looks like every other AI site: get a DESIGN.md from 10 real sites, 3 mockups to pick from and a harsh score out of 10.
- **[Orwell's 6 writing rules for CLAUDE.md and AGENTS.md](https://copybook.page/t/orwell-writing-rules-for-claude-md-and-agents-md)**<br>Banning AI words one by one never ends: 6 rules from 1946 for your global rules file, plus prompts for docs, PRs and reports.
- **[Setup review by Anthropic's model guide](https://copybook.page/t/review-your-setup-with-anthropics-model-guide)**<br>The Explore subagent burns big-model quota on reading files: find wrong models and effort levels, each with a config fix to paste.
- **[Coordinator skill for Claude Code and Codex](https://copybook.page/t/coordinator-skill-for-claude-code-and-codex)**<br>A job too big for one chat: one agent splits it up, gives the parts to other agents, and tests the combined result.

## Coordinator

One session runs a team of Claude Code and Codex workers through the night. It splits the work into lanes, one worker and one branch each, and brings you only the decisions that are yours.

```text
/plugin install coordinator --marketplace Heyvhuang/copybook-skills
```

It is a plugin of its own, with scripts and full-access writer examples. Read [its README](plugins/coordinator/README.md) before the first run. It also covers Codex and other agents.

## How it works

```text
copybook ───────────────────

› Ready to launch this site?
  Launch · 1 of 13
  ·······•·····

› This page looks AI-made
  Design · 1 of 58
  ····················
  ········•··········
  ···················

› Trim our AGENTS.md
  Codebase · 1 of 39
  ····················
  ········•··········
────────────────────────────
  says which one, and why,
  then follows its steps
```

Ask for something Copybook has a tip for: review a PR, get a site ready to launch, trim an AGENTS.md. Your agent reads that topic's whole list, picks one tip and tells you in one sentence which and why. If a second tip would change the result, it names that one too and says how the two differ.

Then it follows the tip's steps. The prompt or rule is the current Copybook text, which starts from the original post and is updated when it stops working. An ordinary edit stays an ordinary edit, and when no tip fits, your agent carries on without Copybook. It asks before deleting, publishing, sending, paying or making changes outside your project.

<details>
<summary>Watch it work, 15 seconds</summary>

https://github.com/user-attachments/assets/93a45b93-01bd-4643-9464-d21cd91eccca

</details>

## What's inside

The plugin carries 184 tips, of the 190 on copybook.page. They are the posts readers saved most from [@Voxyz_ai](https://x.com/Voxyz_ai) on X: 194K+ saves, as of 2 Jan 2027.

Describe your task in a new session and Copybook picks the tip. For a manual pick, type `/copybook` (if that name is taken, `/copybook:copybook`), or select Copybook with `$` in Codex. Add the task, topic or tip name. Copybook reads these topic lists itself.

<details>
<summary><strong>Codebase</strong> · 39 tips: repo index and map, coding principles, AGENTS.md, scope rules.</summary>

| Tip | Saves |
| :-- | :-: |
| **[codebase-memory MCP: an index of your repo](./plugins/copybook/skills/codebase-tips/references/codebase-memory-repo-index.md)** `codebase-memory-repo-index`<br>One question takes dozens of greps and file reads: get one graph of functions, files and dependencies, and find dead functions. | 8.4K |
| **[Vibe-coding cleanup: 5 Codex /goal prompts](./plugins/copybook/skills/codebase-tips/references/vibe-coding-cleanup-prompts.md)** `vibe-coding-cleanup-prompts`<br>Half your quota is left and it resets soon: cut dead code, duplicates and extra dependencies, list scheduled tasks and worktrees. | 3.8K |
| **[Clickable repo map](./plugins/copybook/skills/codebase-tips/references/clickable-repo-map.md)** `clickable-repo-map`<br>Before you change a repo: click any module for its callers, dependencies, tests and source evidence; a rule keeps it current. | 2.7K |
| **[Scope Guard: AGENTS.md rules for small tasks](./plugins/copybook/skills/codebase-tips/references/scope-guard-rules.md)** `scope-guard-rules`<br>You ask for a config change and get a framework: rules to change the minimum, reuse what is there and ask before doing more. | 2.1K |
| **[Disk map of dev leftovers](./plugins/copybook/skills/codebase-tips/references/disk-map-of-dev-leftovers.md)** `disk-map-of-dev-leftovers`<br>Disk almost full: a read-only scan, a treemap of what development left behind, and a cleanup script only for what you tick. | 2K |
| **[One AGENTS.md for Claude Code and Codex](./plugins/copybook/skills/codebase-tips/references/one-agents-md-for-both-agents.md)** `one-agents-md-for-both-agents`<br>You use both agents: one rules file has them plan first, use subagents, verify before done and add a lesson per correction. | 1.9K |
| **[Untangle /goal for spaghetti code](./plugins/copybook/skills/codebase-tips/references/untangle-goal.md)** `untangle-goal`<br>Months of vibe coding left your code in knots: see them on a diagram, the worst numbered in red, then fix and test one at a time. | 1.7K |
| **[Codex plan prompt: stop before implementing](./plugins/copybook/skills/codebase-tips/references/investigate-and-plan-prompt.md)** `investigate-and-plan-prompt`<br>Codex starts building on a guess: now it reads the repo, restates the goal, lists assumptions and a plan, and waits for your OK. | 1.7K |
| **[3 skills: principles, goals and research](./plugins/copybook/skills/codebase-tips/references/principles-goals-research.md)** `principles-goals-research`<br>Your agent asks you about every choice: three skills from your own commits and numbers, tested on 5 decisions you already made. | 1.7K |
| **[Repeated PR comments as AGENTS.md rules](./plugins/copybook/skills/codebase-tips/references/pr-comments-as-agents-md-rules.md)** `pr-comments-as-agents-md-rules`<br>A reviewer keeps flagging the same things: 50 recent PRs scanned, issues ranked by count, your picks written into AGENTS.md. | 1.6K |
| **[Archify: system diagrams from code](./plugins/copybook/skills/codebase-tips/references/archify-system-diagrams.md)** `archify-system-diagrams`<br>A system you have to explain: an HTML diagram you can search, trace up and downstream, compare across versions, export as PNG. | 1.6K |
| **[REA: take apart another app's feature](./plugins/copybook/skills/codebase-tips/references/rea-take-apart-a-feature.md)** `rea-take-apart-a-feature`<br>A feature you like and can't see how it's built: taken down layer by layer, each finding with evidence, then a plan for your own. | 1.5K |
| **[Less defensive code: 4 AGENTS.md rules](./plugins/copybook/skills/codebase-tips/references/less-defensive-code.md)** `less-defensive-code`<br>Even a tiny change gets null checks at every layer: Codex checks data once where it comes in, then just uses it. | 1.4K |
| **[CI time audit: 150 runs, 9 checks](./plugins/copybook/skills/codebase-tips/references/ci-time-audit.md)** `ci-time-audit`<br>Code takes minutes, then each PR waits on CI: the 5 slowest jobs split into queue, setup and run, and the line to change per fix. | 1.2K |
| **[MIT axiomatic design check for coupled code](./plugins/copybook/skills/codebase-tips/references/axiomatic-design-coupling-check.md)** `axiomatic-design-coupling-check`<br>Fixing one bug breaks ten other things: an MIT axiomatic design analysis that says whether your code is coupled. | 1.2K |
| **[Agent workspace audit](./plugins/copybook/skills/codebase-tips/references/agent-workspace-audit.md)** `agent-workspace-audit`<br>Your agent feels dumber over time: every instruction, skill, MCP and memory marked KEEP or REMOVE, cleared on your OK. | 887 |
| **[Agent memory tools: 8 repos in 4 kinds](./plugins/copybook/skills/codebase-tips/references/agent-memory-tools-8-repos.md)** `agent-memory-tools-8-repos`<br>No memory of code, notes, sessions or long tasks: 8 repos in those 4 kinds, one of each installed on your OK. | 869 |
| **[3 slimmer AGENTS.md plans side by side](./plugins/copybook/skills/codebase-tips/references/3-slimmer-agents-md-plans.md)** `3-slimmer-agents-md-plans`<br>AGENTS.md past 200 lines gets followed less: 3 slimmer versions side by side, with the cuts listed, before anything changes. | 781 |
| **[No compatibility code yet: AGENTS.md rules](./plugins/copybook/skills/codebase-tips/references/no-compatibility-code-yet.md)** `no-compatibility-code-yet`<br>No users yet, but the agent adds compatibility code and migrations: skip both, then docs, tests, smallest change and cleanup. | 756 |
| **[Claude Code permissions: deny, ask and allow commands](./plugins/copybook/skills/codebase-tips/references/deny-ask-and-allow-permissions.md)** `deny-ask-and-allow-permissions`<br>Claude deleted a config that 'looked unused': risky commands blocked, pushes ask first, routine ones run, deny always wins. | 662 |
| **[Ask before edge-case code: one AGENTS.md line](./plugins/copybook/skills/codebase-tips/references/ask-before-edge-case-code.md)** `ask-before-edge-case-code`<br>The agent codes for races that never happen: one line makes it state the risk and the odds, then wait for your OK. | 598 |
| **[Repo bloat audit and cut plan](./plugins/copybook/skills/codebase-tips/references/repo-bloat-audit-and-cut-plan.md)** `repo-bloat-audit-and-cut-plan`<br>A vibe-coded repo where every fix breaks two things: 5 bloat sources found, stale configs flagged, a cut plan for your OK. | 516 |
| **[Claude Code project instructions from your sessions](./plugins/copybook/skills/codebase-tips/references/instructions-from-your-sessions.md)** `instructions-from-your-sessions`<br>Background you re-explain every new session: pulled from your last 20 sessions and written up as project instructions. | 490 |
| **[Claude Code auto memory review against code](./plugins/copybook/skills/codebase-tips/references/claude-code-memory-review.md)** `claude-code-memory-review`<br>Claude Code feels dumber the longer you use it: stale or unverified memory notes quoted, smallest change suggested for each. | 475 |
| **[Codex prompt for a faster app](./plugins/copybook/skills/codebase-tips/references/codex-prompt-for-a-faster-app.md)** `codex-prompt-for-a-faster-app`<br>Your app is slow: Codex is dared to find and fix a 50x speedup Claude won't share; one API endpoint came back 323x faster. | 465 |
| **[Skill for repeat work, from 30 days of chats](./plugins/copybook/skills/codebase-tips/references/skill-for-repeat-work.md)** `skill-for-repeat-work`<br>You explain the same tasks to your AI again and again: the one that costs you the most time becomes a skill you call by name. | 441 |
| **[Prompts picked for your project](./plugins/copybook/skills/codebase-tips/references/prompts-picked-for-your-project.md)** `prompts-picked-for-your-project`<br>You don't know what to ask your AI next: up to three prompts that fit your project, each with the file and line that needs it. | 424 |
| **[\~/.codex and \~/.claude sorted before cleanup](./plugins/copybook/skills/codebase-tips/references/codex-and-claude-sorted.md)** `codex-and-claude-sorted`<br>A cleanup that could delete your chats: items sorted Keep, History, Work, Clearable or Unknown, each command approved by you. | 367 |
| **[Mod ideas from your last 20 sessions](./plugins/copybook/skills/codebase-tips/references/mod-ideas-from-20-sessions.md)** `mod-ideas-from-20-sessions`<br>Requests you repeat, commands you stop or undo, how you check changes: ranked by how much each would help, your words quoted. | 354 |
| **[/teach: strategic programming on your project](./plugins/copybook/skills/codebase-tips/references/teach-strategic-programming.md)** `teach-strategic-programming`<br>AI writes the code now, so you plan it: a lesson page built on your own project, with a quiz and a task your AI marks. | 326 |
| **[Claude Code stuck in a bug-fix loop: 4 rules](./plugins/copybook/skills/codebase-tips/references/bug-fix-loop-rules.md)** `bug-fix-loop-rules`<br>Agents that fix and review go back and forth: stop after two failed fixes, review only this round's changes; 3 of 3 runs vs 0. | 317 |
| **[Clean Code agent rules: unclebob/ub-mode](./plugins/copybook/skills/codebase-tips/references/ub-mode-clean-code-agent-rules.md)** `ub-mode-clean-code-agent-rules`<br>Your agent's code hides bugs and its tests fool you: a skill it follows on every change, with crapper, dryer and mutator checks. | 312 |
| **[Forward deployed engineer practice prompt](./plugins/copybook/skills/codebase-tips/references/forward-deployed-engineer-prompt.md)** `forward-deployed-engineer-prompt`<br>You want to be a forward deployed engineer but have no customer: your AI plays one, and you get a page to show in interviews. | 258 |
| **[Rule for an outdated CLAUDE.md](./plugins/copybook/skills/codebase-tips/references/outdated-claude-md-rule.md)** `outdated-claude-md-rule`<br>Agents follow an outdated CLAUDE.md over your code: one rule that puts your code first, and names each line that is out of date. | 215 |
| **[Claude Code repeat mistakes: helpers and lint rules](./plugins/copybook/skills/codebase-tips/references/repeat-mistakes-as-lint-rules.md)** `repeat-mistakes-as-lint-rules`<br>Agent repeats one mistake: right way wrapped in a helper, old pattern banned with an error naming it; 3 of 3 runs vs 1. | 184 |
| **[Claude Code settings that block .env and key reads](./plugins/copybook/skills/codebase-tips/references/settings-that-block-env-reads.md)** `settings-that-block-env-reads`<br>Claude Code opened in your home folder can read every key: .env, ~/.ssh and ~/.aws reads denied, bypass mode off, sandbox on. | 139 |
| **[Situation routing rules for skills](./plugins/copybook/skills/codebase-tips/references/situation-routing-for-skills.md)** `situation-routing-for-skills`<br>Your agent often forgets to use what you install, so you call each by name: the best fit per task, with one line on which and why. | 116 |
| **[Claude Code Co-Authored-By off: commits and PRs](./plugins/copybook/skills/codebase-tips/references/claude-code-attribution-off.md)** `claude-code-attribution-off`<br>Claude Code adds Co-Authored-By to commits and a Generated line to PRs: one setting hides both, tested on Claude Code 2.1.333. |  |
| **[IMPOSSIBLE.md: log failed agent tasks to rerun on new models](./plugins/copybook/skills/codebase-tips/references/impossible-md-for-failed-tasks.md)** `impossible-md-for-failed-tasks`<br>Our Codex task failed 6/6 runs, then passed 6/6 after one skill edit. Log the starting revision, prompt and failed check. |  |

</details>

<details>
<summary><strong>Review</strong> · 28 tips: PR, code, and plan reviews, bug scoring, skill audits and backtests.</summary>

| Tip | Saves |
| :-- | :-: |
| **[Tailscale preview links on your phone: a rule](./plugins/copybook/skills/review-tips/references/tailscale-preview-links.md)** `tailscale-preview-links`<br>Your agent's links say localhost and won't open on your phone: with this rule it sends Tailscale links that do. | 4.1K |
| **[Post-quantum encryption map for your codebase](./plugins/copybook/skills/review-tips/references/post-quantum-encryption-map.md)** `post-quantum-encryption-map`<br>Your code still relies on RSA, ECC or Diffie-Hellman: get one row for each use with its replacement, long-lived secrets first. | 4K |
| **[Bug-score rule for Astra's code reviews](./plugins/copybook/skills/review-tips/references/bug-score-rule-for-astra.md)** `bug-score-rule-for-astra`<br>Astra flags bugs that almost never happen and Opus fixes each one: score each bug, file low ones as issues, leave the code alone. | 3.2K |
| **[Blast radius, red team and 3 more prompts](./plugins/copybook/skills/review-tips/references/blast-radius-and-4-more-prompts.md)** `blast-radius-and-4-more-prompts`<br>'Fix this bug' gets you default answers: 5 prompts to map what a change touches, attack your plan or do a real user walk. | 1.4K |
| **[Two agent builds, blind review](./plugins/copybook/skills/review-tips/references/two-agent-builds-blind-review.md)** `two-agent-builds-blind-review`<br>Reviewers say 'this looks wrong' and prove nothing: two agents build the feature, you get the version that passes everything. | 1.3K |
| **[iOS simulator UI bug check with iPhone Duo](./plugins/copybook/skills/review-tips/references/ios-simulator-ui-bug-check.md)** `ios-simulator-ui-bug-check`<br>UI bugs in your iOS app: main screens tapped through, Duo poses checked if its simulator exists, smallest changes suggested. | 972 |
| **[Perf review: the 5 slowest spots](./plugins/copybook/skills/review-tips/references/perf-review-the-5-slowest-spots.md)** `perf-review-the-5-slowest-spots`<br>Ask for faster code and you probably get a cache: timings from a profile, one matching fix each, its lines and expected speedup. | 840 |
| **[AI handover notes about you](./plugins/copybook/skills/review-tips/references/ai-handover-notes-about-you.md)** `ai-handover-notes-about-you`<br>What your AI says about you behind your back: traits, recurring problems and workarounds on one screen, with real examples. | 696 |
| **[One question before it answers](./plugins/copybook/skills/review-tips/references/one-question-before-it-answers.md)** `one-question-before-it-answers`<br>Ten questions at once get ignored: assumptions, missing info, the usual mistake, then the one question that changes its approach. | 631 |
| **[Skill backtest against past Codex sessions](./plugins/copybook/skills/review-tips/references/skill-backtest-on-codex-sessions.md)** `skill-backtest-on-codex-sessions`<br>A skill written from memory drifts from how you work: compared with your past sessions, a dry-run diff, a recurring review. | 554 |
| **[Code and direction review prompts](./plugins/copybook/skills/review-tips/references/code-and-direction-review.md)** `code-and-direction-review`<br>Code too complicated, or busy a long time with no clear direction: one finds what needn't exist, one rechecks the direction. | 531 |
| **[MCP tasks and elicitation check](./plugins/copybook/skills/review-tips/references/mcp-tasks-and-elicitation-check.md)** `mcp-tasks-and-elicitation-check`<br>MCP tools that run for minutes or act without asking: each problem named, with what happens now and the smallest change. | 408 |
| **[Check today's Git commit history for busywork](./plugins/copybook/skills/review-tips/references/fake-busy-check.md)** `fake-busy-check`<br>3/3 runs passed with the prompt, 0/3 without. Asks up to 5 blunt questions on your Git history, then picks tomorrow's first task. | 395 |
| **[Nightly routine reviewing the day's pushes](./plugins/copybook/skills/review-tips/references/nightly-push-review-routine.md)** `nightly-push-review-routine`<br>Today's pushes to main, reviewed while you sleep: a draft PR per bug with a test that fails first, in the cloud, laptop closed. | 387 |
| **[Logging plan and daily fix list](./plugins/copybook/skills/review-tips/references/logging-plan-and-daily-fix-list.md)** `logging-plan-and-daily-fix-list`<br>Broken features, stuck users, slow steps: ranked by users affected, with log lines; the worst one already has a test. | 363 |
| **[Tutor for AWS's free Agentic AI exam](./plugins/copybook/skills/review-tips/references/aws-agentic-ai-exam-tutor.md)** `aws-agentic-ai-exam-tutor`<br>Fail it and you wait 25 days to retake it: your agent looks up what's on it, then has you fix broken agents until you're ready. | 326 |
| **[Skill score with yes/no questions](./plugins/copybook/skills/review-tips/references/skill-score-by-yes-no-questions.md)** `skill-score-by-yes-no-questions`<br>Did the skill edit help: 10 real tasks, 8 yes/no questions, a blind judge subagent; keep only a fix that raises the score. | 315 |
| **[3 checks before installing a skill](./plugins/copybook/skills/review-tips/references/3-checks-before-a-skill-install.md)** `3-checks-before-a-skill-install`<br>Someone put 314 malicious skills on ClawHub: check the source, scan the code, question the permissions, in under five minutes. | 308 |
| **[1:1 on your week from git log and sessions](./plugins/copybook/skills/review-tips/references/1-1-on-your-week-from-git-log.md)** `1-1-on-your-week-from-git-log`<br>Moving this week or just busy: 7 days of git log and sessions, every judgment backed by a commit or conversation, 3 commitments. | 192 |
| **[State machine check: wrong transitions in red](./plugins/copybook/skills/review-tips/references/state-machine-check.md)** `state-machine-check`<br>Bugs between a feature's states: every state from UI to server on one HTML page, then a numbered list with file, line and why. | 142 |
| **[Claude Code skills not triggering: audit](./plugins/copybook/skills/review-tips/references/skill-audit-name-only-unused.md)** `skill-audit-name-only-unused`<br>Extra skills cut to bare names: budget raised, descriptions rewritten trigger-first, unused listed; tested on 179 skills. | 79 |
| **[Learn to tell when your AI's code is wrong](./plugins/copybook/skills/review-tips/references/catch-your-ais-wrong-code.md)** `catch-your-ais-wrong-code`<br>Your AI says it works and you can't tell if it does: one small lesson a day on your own app, until you catch what it missed. | 47 |
| **[10 principles for Claude Code and Codex](./plugins/copybook/skills/review-tips/references/10-principles-one-prompt-each.md)** `10-principles-one-prompt-each`<br>Your AI overbuilds, guesses and says done too soon: Occam's razor, first principles, Murphy's law and 7 more, one prompt each. |  |
| **[AI code review checklist: 5 checks](./plugins/copybook/skills/review-tips/references/ai-written-code-review-5-checks.md)** `ai-written-code-review-5-checks`<br>An agent's diff can pass its tests and still break things: 5 fresh-session checks, APPROVE or CHANGES; tested on a planted diff. |  |
| **[Software estimation prompt for roadmaps](./plugins/copybook/skills/review-tips/references/divide-by-30-roadmap-rewrite.md)** `divide-by-30-roadmap-rewrite`<br>On a repair shop roadmap, 3/3 runs passed with the prompt and 0/3 without. Divide estimates by 30 on paper to spot blockers. |  |
| **[Parallel PR checks with claude --cloud](./plugins/copybook/skills/review-tips/references/parallel-cloud-pr-checks.md)** `parallel-cloud-pr-checks`<br>PRs wait their turn for one machine's checks: each head runs your gate in its own cloud session and gets a PASS or FAIL comment. |  |
| **[Passing-check rule for bugs that AI tests miss](./plugins/copybook/skills/review-tips/references/passing-check-rule.md)** `passing-check-rule`<br>3/3 runs passed with the rule, 0/3 without. Your AI reports each check's command, output and one bug that could still ship. |  |
| **[See what your AI remembers about you](./plugins/copybook/skills/review-tips/references/what-your-ai-remembers-about-you.md)** `what-your-ai-remembers-about-you`<br>Old or wrong memories can shape every answer. See which ones to correct, keep for one project or delete. |  |

</details>

<details>
<summary><strong>Design</strong> · 58 tips: image-first pages, motion libraries, reference sites, design skills.</summary>

| Tip | Saves |
| :-- | :-: |
| **[Two AGENTS.md lines: less text, UX/DX/AX](./plugins/copybook/skills/design-tips/references/two-agents-md-lines.md)** `two-agents-md-lines`<br>Clean up decorative page copy such as a redundant tagline or eyebrow. Keep functional labels and instructions. | 15K |
| **[huashu-art-motion: animation in 35 art styles](./plugins/copybook/skills/design-tips/references/huashu-art-motion-35-art-styles.md)** `huashu-art-motion-35-art-styles`<br>You want Van Gogh, Monet or Bauhaus moving: drawn in code, and a delivery check rejects any film where almost nothing moves. | 3.8K |
| **[Nano Banana 3 page redesign in Claude Code](./plugins/copybook/skills/design-tips/references/nano-banana-3-page-redesign.md)** `nano-banana-3-page-redesign`<br>Opus 5.5 draws ugly SVGs by hand: Nano Banana 3 reimagines your page, then it is built from real icons, logos and layered SVGs. | 2.6K |
| **[8 frontend reference sites for CLAUDE.md](./plugins/copybook/skills/design-tips/references/8-frontend-reference-sites.md)** `8-frontend-reference-sites`<br>You get stuck on style, components, motion, a demo video or polish: 8 sites sorted by problem, so Claude Code knows which to open. | 1.7K |
| **[Clickable library of 120 motion samples](./plugins/copybook/skills/design-tips/references/120-sample-motion-library.md)** `120-sample-motion-library`<br>Motion effects you pick by clicking: 120 labelled samples in 5 packs; tick the ones you like and Claude Code builds them in. | 1.7K |
| **[good-css: CSS check for a vibe-coded site](./plugins/copybook/skills/design-tips/references/good-css-css-check.md)** `good-css-css-check`<br>Hover stuck on phones, forms red before anyone types: 47 modern CSS techniques and a list of what your styles get wrong. | 1.5K |
| **[Video sound by measurement: beats and loudness](./plugins/copybook/skills/design-tips/references/video-sound-by-measurement.md)** `video-sound-by-measurement`<br>Opus 5.5 can't hear its own soundtrack: beats from librosa, the grid checked below 120 Hz, loudness measured on the MP4. | 1.5K |
| **[4-person motion video team](./plugins/copybook/skills/design-tips/references/4-person-motion-video-team.md)** `4-person-motion-video-team`<br>A motion video in Claude Code: breakdown, storyboard and review subagents around a main session on HyperFrames; you direct. | 1.4K |
| **[Project animation by the Claude Motion guide](./plugins/copybook/skills/design-tips/references/claude-motion-project-animation.md)** `claude-motion-project-animation`<br>What in your project is worth animating: storyboards by Anthropic's Motion guide, your pick built in HyperFrames. | 1.4K |
| **[DESIGN.md from sites you like](./plugins/copybook/skills/design-tips/references/design-md-from-sites-you-like.md)** `design-md-from-sites-you-like`<br>Pages look AI-made since Opus hasn't seen what you like: 3-5 screenshots become a DESIGN.md; add taste-skill and Impeccable. | 1.4K |
| **[TasteSkill v2 AI-look check](./plugins/copybook/skills/design-tips/references/tasteskill-v2-ai-look-check.md)** `tasteskill-v2-ai-look-check`<br>Pages that look AI-made at a glance: every tell at desktop, tablet and phone widths, FAIL before WARN, code untouched. | 1.3K |
| **[Dashboard redesign: 2 skills, 2 prompts](./plugins/copybook/skills/design-tips/references/dashboard-redesign-2-skills.md)** `dashboard-redesign-2-skills`<br>Dashboards that look AI-made on sight: ui-ux-pro-max and frontend-design in one redesign prompt, then a four-angle review. | 1.3K |
| **[One-line prompt for better Opus 5.6 visuals](./plugins/copybook/skills/design-tips/references/better-visuals-on-opus-5-6.md)** `better-visuals-on-opus-5-6`<br>Opus 5.6 keeps pages and graphics simple unless you ask for more: one line for a more polished result, for more tokens and time. | 1.1K |
| **[Claude Code UI redesign from screenshots](./plugins/copybook/skills/design-tips/references/screenshot-first-ui-rebuild.md)** `screenshot-first-ui-rebuild`<br>For crowded pages, Claude Code flags the five biggest layout problems and rebuilds each page with consistent spacing and type. | 1.1K |
| **[Codex computer use as a local MCP server](./plugins/copybook/skills/design-tips/references/codex-computer-use-as-mcp-server.md)** `codex-computer-use-as-mcp-server`<br>A fast browser for Claude Code: ChatGPT's computer use as a local MCP server, clicking pages and comparing live with local. | 1.1K |
| **[Design prompt for Opus 5.6: up to 100 rounds](./plugins/copybook/skills/design-tips/references/design-prompt-up-to-100-rounds.md)** `design-prompt-up-to-100-rounds`<br>Opus calls a design done after one pass: a commit per round, the best version kept, even if that's your original. | 765 |
| **[Claude Code prompt for HTML diagrams](./plugins/copybook/skills/design-tips/references/html-page-prompt-more-diagrams.md)** `html-page-prompt-more-diagrams`<br>When a page reads like a wall of text, show the main ideas in diagrams and keep the details in tooltips and toggles. | 745 |
| **[UI/UX audit as a senior designer](./plugins/copybook/skills/design-tips/references/ui-ux-audit-as-a-senior-designer.md)** `ui-ux-audit-as-a-senior-designer`<br>Your interface works but parts of it feel cheap: a designer's review fixes what is wrong and only proposes the biggest changes. | 645 |
| **[lemo-opuscar: narrated launch films in code](./plugins/copybook/skills/design-tips/references/lemo-opuscar-launch-films.md)** `lemo-opuscar-launch-films`<br>No video model on hand: narration by TTS, music from free sample libraries, every frame in one of 43 styles, 30 to 60 minutes. | 634 |
| **[Design decision page with clickable picks](./plugins/copybook/skills/design-tips/references/clickable-design-decision-page.md)** `clickable-design-decision-page`<br>You never know what you want until you see it: each choice your prompt left out, shown beside the rejected options to pick from. | 621 |
| **[4 starting points for a code-only animation](./plugins/copybook/skills/design-tips/references/4-starts-for-code-only-animation.md)** `4-starts-for-code-only-animation`<br>An animation you love, a one-line idea, a character image or an art style: a prompt for each, one HTML file rendered, plus sound. | 589 |
| **[awesome-design-md and the shadcn skill](./plugins/copybook/skills/design-tips/references/awesome-design-md-shadcn-skill.md)** `awesome-design-md-shadcn-skill`<br>Pages still look like default shadcn: a Stripe or Linear style DESIGN.md, every component restyled, a design system page too. | 538 |
| **["1000x better" prompt with blind rounds](./plugins/copybook/skills/design-tips/references/1000x-better-prompt.md)** `1000x-better-prompt`<br>You ask for better and get one pass: up to 20 changes on a copy, each kept only if a fresh agent picks it blind. | 527 |
| **[Component stress test in every state](./plugins/copybook/skills/design-tips/references/component-stress-test.md)** `component-stress-test`<br>Sample data proves little: the real component rendered in every state that matters, fixed only where a failure reproduces. | 487 |
| **[11 Google design resources in one prompt](./plugins/copybook/skills/design-tips/references/11-google-design-resources.md)** `11-google-design-resources`<br>Your agent lacks a designer's taste: Google's free design guides and skills checked, rules written into DESIGN.md and CLAUDE.md. | 466 |
| **[Claude 3D Builds prompt for a broken part](./plugins/copybook/skills/design-tips/references/3d-builds-broken-part-prompt.md)** `3d-builds-broken-part-prompt`<br>A part broke and nobody sells it anymore: a 3D model of a new one from a photo, its guessed sizes listed and a small test piece. | 437 |
| **[cinetic-studio motion film skill](./plugins/copybook/skills/design-tips/references/cinetic-studio-motion-film-skill.md)** `cinetic-studio-motion-film-skill`<br>You want a product film and have no motion studio: one skill, and a brief that asks for music, sound effects and editable source. | 425 |
| **[6 ChatGPT photo prompts](./plugins/copybook/skills/design-tips/references/6-chatgpt-photo-prompts.md)** `6-chatgpt-photo-prompts`<br>A finish you'd pay a photographer for: headshot, cinematic still, travel, magazine shoot, old-photo repair, golden hour. | 412 |
| **[Every UI state mocked up with Claude Design](./plugins/copybook/skills/design-tips/references/every-ui-state-with-design.md)** `every-ui-state-with-design`<br>Before any app code changes: default, loading, empty, error and success on separate artboards, from a design reference repo. | 386 |
| **[Image options in one grid: an AGENTS.md rule](./plugins/copybook/skills/design-tips/references/image-options-in-one-grid.md)** `image-options-in-one-grid`<br>Image options drawn one at a time burn your limits: a global rule puts them all in one numbered grid, then builds your pick. | 379 |
| **[/learn-taste: design corrections as rules](./plugins/copybook/skills/design-tips/references/learn-taste-design-corrections.md)** `learn-taste-design-corrections`<br>You keep fixing the same design mistakes: each correction in a session turned into a strict rule with reasoning. | 342 |
| **[5 design prompts, from references to polish](./plugins/copybook/skills/design-tips/references/5-design-prompts.md)** `5-design-prompts`<br>Your site looks like every other AI site: get a DESIGN.md from 10 real sites, 3 mockups to pick from and a harsh score out of 10. | 331 |
| **[Pixel art rendering rules for CLAUDE.md](./plugins/copybook/skills/design-tips/references/pixel-art-rendering-rules.md)** `pixel-art-rendering-rules`<br>Your sprites are crisp in the file and blurry on screen: textures on Nearest, whole-number scaling, a camera that stops jittering. | 304 |
| **[Unslop prompt for pages that look AI-made](./plugins/copybook/skills/design-tips/references/unslop-prompt.md)** `unslop-prompt`<br>Your page looks AI-made at first glance: the glows and emoji go, and it's rebuilt around one real thing your customers know. | 238 |
| **[703 Opus 5.5 video prompts, one remade for you](./plugins/copybook/skills/design-tips/references/703-video-prompts-one-remade.md)** `703-video-prompts-one-remade`<br>A product video like the viral ones: the 5 of 703 prompts that fit your product, your pick remade as one HTML file. | 212 |
| **[/ui-research skill for UI references](./plugins/copybook/skills/design-tips/references/ui-research-skill.md)** `ui-research-skill`<br>Agents answer UI questions from memory: this makes yours check 4 to 6 references, label each finding and recommend one answer. | 203 |
| **[Hallmark: audit and redesign AI-looking pages](./plugins/copybook/skills/design-tips/references/hallmark-audit-and-redesign.md)** `hallmark-audit-and-redesign`<br>A tiny label above every heading gives AI away: one command lists what's wrong with a page, another rebuilds it, content kept. | 185 |
| **[12 named motions for a landing page](./plugins/copybook/skills/design-tips/references/12-named-motions.md)** `12-named-motions`<br>Your landing page sits still: your AI picks the one of 12 named motions that suits your product, and keeps the rest quiet. | 176 |
| **[Internet Archive public-domain clips and music](./plugins/copybook/skills/design-tips/references/internet-archive-clips-and-music.md)** `internet-archive-clips-and-music`<br>A shot needing old film or old records: the Internet Archive's free API searched, public-domain items only, each one logged. | 160 |
| **[Refero style prompt: design plan before code](./plugins/copybook/skills/design-tips/references/refero-style-prompt.md)** `refero-style-prompt`<br>Pages that could fit any startup: a Refero style as reference, a design plan you approve, then DESIGN.md and screenshot checks. | 141 |
| **[Your 2026 Wrapped from Claude Code](./plugins/copybook/skills/design-tips/references/your-2026-wrapped.md)** `your-2026-wrapped`<br>Your busiest day, your latest night and the sentence you typed most: eight cards counted from your own chats, on one web page. | 7 |
| **[20 prompts to make your app feel instant](./plugins/copybook/skills/design-tips/references/20-prompts-for-an-instant-feel.md)** `20-prompts-for-an-instant-feel`<br>People tap and then wait: your AI times every wait, then fixes each one with these 20 prompts, or you copy just the one you want. | 5 |
| **[Turn one picture into a 3D character](./plugins/copybook/skills/design-tips/references/3d-character-from-one-picture.md)** `3d-character-from-one-picture`<br>One front view of your character: your agent builds it in Blender piece by piece, even the back, and gives you a GLB. |  |
| **[Make a 3D object pass for the real one](./plugins/copybook/skills/design-tips/references/3d-object-that-passes-for-real.md)** `3d-object-that-passes-for-real`<br>Your AI's 3D objects look fake: one thing in your photo swapped for a Blender one, compared with the real ones and fixed. |  |
| **[AAA graphics upgrade for an AI-made game](./plugins/copybook/skills/design-tips/references/aaa-graphics-for-your-ai-game.md)** `aaa-graphics-for-your-ai-game`<br>An AI-made game that looks too cheap to show: better shapes, materials, light and reflections, with the gameplay kept. |  |
| **[Family tree from real records](./plugins/copybook/skills/design-tips/references/family-tree-from-real-records.md)** `family-tree-from-real-records`<br>A family tree page to explore together, with the record behind every proven line. Plain AI trees pick up strangers. |  |
| **[A fan of turning cards](./plugins/copybook/skills/design-tips/references/fan-of-turning-cards.md)** `fan-of-turning-cards`<br>A row of cards twists through the air before one turns to face you. |  |
| **[Fix fake-looking fire in your game](./plugins/copybook/skills/design-tips/references/fix-fake-looking-game-fire.md)** `fix-fake-looking-game-fire`<br>Your fire is a few orange cones: your AI studies a real campfire frame by frame, then redraws yours in your game's own style. |  |
| **[Play GTA on the street you grew up on](./plugins/copybook/skills/design-tips/references/gta-on-your-childhood-street.md)** `gta-on-your-childhood-street`<br>A game in your browser with the real houses, hills and corner store of your street, from map data and photos. |  |
| **[Letters that form from ice](./plugins/copybook/skills/design-tips/references/letters-that-form-from-ice.md)** `letters-that-form-from-ice`<br>Your mark breaks into ice chips that gather into two titles as the camera circles. |  |
| **[Prompt add-on for a better-looking 3D game](./plugins/copybook/skills/design-tips/references/make-any-3d-prompt-look-better.md)** `make-any-3d-prompt-look-better`<br>Your AI hands you its first draft of a 3D game: this prompt has it play the game, compare it with references and fix it first. |  |
| **[Shot list prompt to remake a video you like](./plugins/copybook/skills/design-tips/references/shot-list-from-a-video-you-like.md)** `shot-list-from-a-video-you-like`<br>A video stays in your head and you want your own: every shot, line and sound written down, and what the original gets wrong. |  |
| **[A spinning drink can](./plugins/copybook/skills/design-tips/references/spinning-drink-can.md)** `spinning-drink-can`<br>Put your name and flavour on a can that turns once on a studio stand. |  |
| **[Title made of glass shards](./plugins/copybook/skills/design-tips/references/title-made-of-glass-shards.md)** `title-made-of-glass-shards`<br>Pieces of glass fly in, join up to spell your name and tumble past the camera. |  |
| **[Title over a spinning planet](./plugins/copybook/skills/design-tips/references/title-over-a-spinning-planet.md)** `title-over-a-spinning-planet`<br>A glowing planet turns behind your name while the letters stay still. |  |
| **[Two words on flipping tiles](./plugins/copybook/skills/design-tips/references/two-words-on-flipping-tiles.md)** `two-words-on-flipping-tiles`<br>A wave of flipping tiles replaces your first word with the second. |  |
| **[Page of words for what you keep explaining](./plugins/copybook/skills/design-tips/references/words-for-what-you-explain.md)** `words-for-what-you-explain`<br>You explain the same thing to your AI the long way: it finds the nine words you were missing and draws them on one page. |  |
| **[Run around your own desk, one inch tall](./plugins/copybook/skills/design-tips/references/your-desk-as-a-3d-game.md)** `your-desk-as-a-3d-game`<br>A photo of your desk becomes a 3D game in your browser: you're one inch tall, and your keyboard is something to climb. |  |

</details>

<details>
<summary><strong>Long runs</strong> · 24 tips: multi-agent roles, progress dashboards, handoffs, remote workflows.</summary>

| Tip | Saves |
| :-- | :-: |
| **[Week calendar from Claude Code sessions](./plugins/copybook/skills/long-run-tips/references/week-calendar-from-sessions.md)** `week-calendar-from-sessions`<br>A week of sessions you can't recall: local logs as an HTML calendar, no-commit sessions flagged, and a 3-line weekly report. | 2K |
| **[Mac automations: stop, clean, queue, back up](./plugins/copybook/skills/long-run-tips/references/six-mac-automations.md)** `six-mac-automations`<br>Dev servers pile up and your disk fills: six prompts, including one to stop what agents left running and one to clean up at night. | 1.7K |
| **[Grok Bot team of 6 roles](./plugins/copybook/skills/long-run-tips/references/grok-bot-team-of-6-roles.md)** `grok-bot-team-of-6-roles`<br>Which work deserves its own Bot: six roles with ownership, handoffs and limits, and what stays a Skill or a routine. | 1.5K |
| **[Later items from your last 20 Claude Code sessions](./plugins/copybook/skills/long-run-tips/references/later-items-from-20-sessions.md)** `later-items-from-20-sessions`<br>What you said you'd do later and forgot: past sessions searched, items ranked, each one a card that opens its own session. | 1.4K |
| **[Herdr app: Opus 5.5 coordinating workers](./plugins/copybook/skills/long-run-tips/references/herdr-app-opus-5-5-coordinates.md)** `herdr-app-opus-5-5-coordinates`<br>Running more agents without leaving Claude Code: Opus 5.5 coordinates up to 10 workers through Herdr, and a Codex worker reviews. | 1.2K |
| **[7 role prompts from idea to done](./plugins/copybook/skills/long-run-tips/references/7-role-prompts-from-idea-to-done.md)** `7-role-prompts-from-idea-to-done`<br>Still walking a senior AI through every step: tech lead, requirements, debugging, performance, frontend, backend, reviewer. | 1.1K |
| **[Herdr: one task across Claude and Codex panes](./plugins/copybook/skills/long-run-tips/references/herdr-claude-and-codex-panes.md)** `herdr-claude-and-codex-panes`<br>Relaying conclusions between windows by hand: the task split, a worktree and outcome per agent, one executes, one reviews. | 884 |
| **[Progress dashboard subagent for long tasks](./plugins/copybook/skills/long-run-tips/references/progress-dashboard-subagent.md)** `progress-dashboard-subagent`<br>Where a long task stands while you wait: an HTML dashboard of progress, blockers and open questions, built by a side subagent. | 880 |
| **[To-dos first in long reports: an AGENTS.md rule](./plugins/copybook/skills/long-run-tips/references/to-dos-first-in-long-reports.md)** `to-dos-first-in-long-reports`<br>What it needs from you is buried mid-report: one AGENTS.md section puts the to-dos, numbered, at the top of every report. | 782 |
| **[Slow-computer audit when agents run](./plugins/copybook/skills/long-run-tips/references/slow-computer-audit-for-agents.md)** `slow-computer-audit-for-agents`<br>Many agents open and the Mac bogs down: a dry-run map of processes and startup items, cleaned only where you approve. | 673 |
| **[The job worth a dynamic workflow in Claude Code](./plugins/copybook/skills/long-run-tips/references/job-worth-a-dynamic-workflow.md)** `job-worth-a-dynamic-workflow`<br>Which job is worth many agents: repo-wide checks, migrations or fix loops, planned on one directory with at most 10 agents. | 670 |
| **[Bedtime report of tasks safe to run overnight](./plugins/copybook/skills/long-run-tips/references/bedtime-report-of-safe-tasks.md)** `bedtime-report-of-safe-tasks`<br>Unused quota overnight: an hour before bed, 3-5 reversible, verifiable tasks from today, prompts ready, nothing changed. | 570 |
| **[4-role AI development team for Claude Code](./plugins/copybook/skills/long-run-tips/references/4-role-ai-development-team.md)** `4-role-ai-development-team`<br>One session doing every job slows down: a board and a file per role; nothing merges until the tester and reviewer both pass it. | 536 |
| **[HANDOFF.md for the next agent](./plugins/copybook/skills/long-run-tips/references/handoff-md-for-the-next-agent.md)** `handoff-md-for-the-next-agent`<br>When your agent forgets decisions mid-task, one file keeps track of what changed, why, what passed and what comes next. | 429 |
| **[Scheduled-agents review by Anthropic's guide](./plugins/copybook/skills/long-run-tips/references/scheduled-agents-review.md)** `scheduled-agents-review`<br>'The last 24 hours' in a scheduled task skips or repeats work: fixed windows, silent read failures and risky posting flagged. | 380 |
| **[AGENTS.md rule: decisions made without asking](./plugins/copybook/skills/long-run-tips/references/decision-page-for-long-tasks.md)** `decision-page-for-long-tasks`<br>A summary hides choices: missed work fixed, result-changing ones put on one page, those to confirm in red; 3 of 3 runs vs 0. | 377 |
| **[Claude Code or Codex /goal for open issues and TODOs overnight](./plugins/copybook/skills/long-run-tips/references/overnight-goal-for-open-issues.md)** `overnight-goal-for-open-issues`<br>3/3 runs passed with the prompt, 0/3 without. Does safe work, moves on if stuck and shows what's done, stuck or your call in HTML. | 314 |
| **[Goal wrapper and 5 prompts built on it](./plugins/copybook/skills/long-run-tips/references/goal-wrapper-and-5-prompts.md)** `goal-wrapper-and-5-prompts`<br>One preference typed in three places: a goal wrapper, plus prompts for components, parallel runs, review, states and corrections. | 309 |
| **[Finish your half-built app while you're out](./plugins/copybook/skills/long-run-tips/references/finish-your-app-while-youre-out.md)** `finish-your-app-while-youre-out`<br>Your app is half done and you're out tonight: agents try it as strangers, fix what stops them and leave one step to go live. | 261 |
| **[One-way door rules for AGENTS.md: when to ask](./plugins/copybook/skills/long-run-tips/references/one-way-door-rules-when-to-ask.md)** `one-way-door-rules-when-to-ask`<br>Questions you'd only rubber-stamp: work you can undo done and shown after, a stop at anything you can't undo. | 253 |
| **[Agent task template: goal, done, limits](./plugins/copybook/skills/long-run-tips/references/agent-task-template.md)** `agent-task-template`<br>An agent that guesses what done means: four lines to fill in, small steps run and logged, a stop when the same fix fails twice. | 197 |
| **[Coordinator skill for Claude Code and Codex](./plugins/copybook/skills/long-run-tips/references/coordinator-for-claude-and-codex.md)** `coordinator-for-claude-and-codex`<br>A job too big for one chat: one agent splits it up, gives the parts to other agents, and tests the combined result. |  |
| **[Mac checkup: keep it, fix it or buy a new one](./plugins/copybook/skills/long-run-tips/references/mac-checkup-prompt.md)** `mac-checkup-prompt`<br>It feels slow and you wonder if you need a new one: your AI checks it, asks what you use it for and gives a straight answer. |  |
| **[poteto's 8-agent team for your project](./plugins/copybook/skills/long-run-tips/references/potetos-8-agent-team.md)** `potetos-8-agent-team`<br>Your agents ask you about every little thing and repeat old mistakes: a team with one job each, where only one can merge. |  |

</details>

<details>
<summary><strong>Models and cost</strong> · 17 tips: model pairings, effort, cache timing, leftover quota.</summary>

| Tip | Saves |
| :-- | :-: |
| **[Setup review by Anthropic's model guide](./plugins/copybook/skills/model-tips/references/setup-review-by-the-model-guide.md)** `setup-review-by-the-model-guide`<br>The Explore subagent burns big-model quota on reading files: find wrong models and effort levels, each with a config fix to paste. | 3.3K |
| **[5 /goal prompts for leftover Codex quota](./plugins/copybook/skills/model-tips/references/leftover-quota-5-goal-prompts.md)** `leftover-quota-5-goal-prompts`<br>Quota unused before it resets: a UI/UX audit, a clickable code map, measurable speedups, a workspace and a Codex cleanup. | 2.6K |
| **[Cache countdown in the status line](./plugins/copybook/skills/model-tips/references/status-line-cache-countdown.md)** `status-line-cache-countdown`<br>The cache expires without warning: the status line shows minutes left, then what the next message re-caches. | 2.5K |
| **[Think-carefully cleanup for Opus 5.5](./plugins/copybook/skills/model-tips/references/think-carefully-cleanup.md)** `think-carefully-cleanup`<br>Opus 5.5 already thinks before it answers: find rules that push more thinking or needless stops to confirm, with a fix for each. | 2.1K |
| **[Codex setup review by OpenAI's GPT-6.2 guide](./plugins/copybook/skills/model-tips/references/codex-setup-vs-the-gpt-6-2-guide.md)** `codex-setup-vs-the-gpt-6-2-guide`<br>You max out Astra where Sol would do: check model, effort, subagent rules and AGENTS.md, with a config fix to paste for each. | 1.9K |
| **[Setup review by OpenAI's GPT-6.3 Astra guide](./plugins/copybook/skills/model-tips/references/gpt-6-3-astra-setup-review.md)** `gpt-6-3-astra-setup-review`<br>Your rules and API calls are older than GPT-6.3 Astra: what makes it over-read, stop early or break, with a diff for each. | 1.8K |
| **[hillclimb: a cheaper Claude API feature](./plugins/copybook/skills/model-tips/references/hillclimb-a-cheaper-feature.md)** `hillclimb-a-cheaper-feature`<br>Your costliest Claude API feature: a test set first, then cheaper models and lower effort step by step while accuracy holds. | 1.7K |
| **[Fable 5.2 agent tree with Opus 5.5 and Haiku](./plugins/copybook/skills/model-tips/references/fable-5-2-agent-tree.md)** `fable-5-2-agent-tree`<br>Picking a model and effort per role: Haiku 5.5 finds files and runs tests, Opus 5.5 edits code, Fable on high only if stuck. | 1.3K |
| **[/advisor: Sonnet 5.5 works, Opus on call](./plugins/copybook/skills/model-tips/references/advisor-opus-on-call.md)** `advisor-opus-on-call`<br>$20 plan on Opus by default: Haiku reads, Sonnet works, Opus advises. The prompt keeps /advisor on after 5 January 2027. | 959 |
| **[CLAUDE.md old-rules review for Fable 5.2](./plugins/copybook/skills/model-tips/references/old-rules-review-for-fable-5-2.md)** `old-rules-review-for-fable-5-2`<br>Old-model rules work against Fable 5.2: delegation, think-less, style and 'never' lines quoted, fixes listed; 10 of 10 runs vs 0. | 856 |
| **[3 habits burning your Claude Code usage](./plugins/copybook/skills/model-tips/references/3-habits-burning-your-usage.md)** `3-habits-burning-your-usage`<br>Keep hitting the usage limit: 7 days of session logs scanned, the 3 costliest habits and their share, rules to plug them. | 722 |
| **[Fable main, Opus subagents: 3 settings](./plugins/copybook/skills/model-tips/references/fable-main-opus-subagents.md)** `fable-main-opus-subagents`<br>Fable quota going fast: 3 settings send reading and lookups to half-price Opus subagents; Fable keeps the judgment. | 715 |
| **[Setup check: OpenAI's 5 cheap-harness rules](./plugins/copybook/skills/model-tips/references/openais-5-cheap-harness-rules.md)** `openais-5-cheap-harness-rules`<br>Your setup may cost more than OpenAI's own: get a pass or fail on each of 5 rules, with the file and the one thing to change. | 715 |
| **[STATE.md and new-session rules for CLAUDE.md](./plugins/copybook/skills/model-tips/references/state-md-and-new-session-rules.md)** `state-md-and-new-session-rules`<br>Using up your Claude Code limit: a STATE.md per task, a summary to switch chats at each approved milestone or 200 thousand tokens. | 695 |
| **[Codex subagents burning quota: Astra rule](./plugins/copybook/skills/model-tips/references/astra-without-default-subagents.md)** `astra-without-default-subagents`<br>Astra burns Codex quota on subagents: rules that spawn them gone, solo by default; 3 of 3 runs vs 0 on one bug fix. | 686 |
| **[Token waste audit for Claude Code](./plugins/copybook/skills/model-tips/references/claude-code-token-waste-audit.md)** `claude-code-token-waste-audit`<br>Your setup spends tokens on every turn: the waste found, fixed in a copy and proven on one real job, before you say yes. | 348 |
| **[6 fixes if Opus 5.6 does its own thing](./plugins/copybook/skills/model-tips/references/6-fixes-for-opus-5-6.md)** `6-fixes-for-opus-5-6`<br>If Claude swaps your task for an easier one or follows rules it made up: six fixes, set up with you one at a time. | 7 |

</details>

<details>
<summary><strong>Launch</strong> · 13 tips: pre-launch, speed, and legal checks, SEO tool pages, VPS lockdown.</summary>

| Tip | Saves |
| :-- | :-: |
| **[Vibe-coded site pre-launch check: 20 page items](./plugins/copybook/skills/launch-tips/references/pre-launch-site-check-20-items.md)** `pre-launch-site-check-20-items`<br>Your vibe-coded site is about to go live: one launch check fixes design, mobile layout, broken buttons, links and error states. | 6.9K |
| **[Pre-launch check: 20 things that slow a site](./plugins/copybook/skills/launch-tips/references/pre-launch-check-site-speed.md)** `pre-launch-check-site-speed`<br>A vibe-coded site that loads slowly: images, fonts, frontend, database, APIs and servers, fixed in one pass and re-measured. | 3.2K |
| **[Pre-launch check: 4 test subagents](./plugins/copybook/skills/launch-tips/references/pre-launch-4-test-subagents.md)** `pre-launch-4-test-subagents`<br>Try to break it yourself first: 16 questions on security, data, flows and environment, issues ranked by severity, then fixed. | 2.1K |
| **[A free tool page for users from Google search](./plugins/copybook/skills/launch-tips/references/free-tool-page-for-google-search.md)** `free-tool-page-for-google-search`<br>Users from Google search: 3 free tools people already search for, your pick built as an SEO page with one button to your app. | 1.5K |
| **[Pre-launch check: 25 behind-the-page items](./plugins/copybook/skills/launch-tips/references/pre-launch-25-behind-page-items.md)** `pre-launch-25-behind-page-items`<br>The page works but what's behind it may not: keys, billing abuse, payments and monitoring fixed in one pass, your to-dos listed. | 1.4K |
| **[VPS lockdown: Cloudflare only, SSH over Tailscale](./plugins/copybook/skills/launch-tips/references/vps-lockdown.md)** `vps-lockdown`<br>With Docker, ufw doesn't help: visitors reach your site only through Cloudflare, and only you SSH in, over Tailscale. | 1.2K |
| **[Pre-launch check: 6 legal traps](./plugins/copybook/skills/launch-tips/references/pre-launch-check-6-legal-traps.md)** `pre-launch-check-6-legal-traps`<br>Review the product’s data collection, fonts, session replay, marketing email, renewals and user uploads against the rules that apply to it. | 1.2K |
| **[Google search check: 12 items for a live site](./plugins/copybook/skills/launch-tips/references/google-search-check-12-items.md)** `google-search-check-12-items`<br>You can't find your AI-built site by Googling its name: crawling, every page and the whole site, fixed in one pass. | 822 |
| **[Builder on low effort, verifier on high](./plugins/copybook/skills/launch-tips/references/builder-and-verifier-subagents.md)** `builder-and-verifier-subagents`<br>High effort mostly buys verification: a builder on low, a verifier on high, one CLAUDE.md rule runs each feature through both. | 740 |
| **[Market research prompt for startup ideas](./plugins/copybook/skills/launch-tips/references/overnight-startup-idea-research.md)** `overnight-startup-idea-research`<br>To find a problem people would pay to solve, the prompt ranks three startup ideas using customer complaints with links. | 208 |
| **[Market read before you build](./plugins/copybook/skills/launch-tips/references/market-read-before-you-build.md)** `market-read-before-you-build`<br>Advice with no research behind it: 25-40 competitors indexed, recurring complaints ranked, then where your direction will die. | 173 |
| **[Pre-launch check: 14 security holes](./plugins/copybook/skills/launch-tips/references/pre-launch-14-security-holes.md)** `pre-launch-14-security-holes`<br>You won't attack your own app, someone will: 14 holes, from -1 orders to SQL injection, checked in your code with fixes. | 103 |
| **[Scaling check: cache, queue, load balancer](./plugins/copybook/skills/launch-tips/references/scaling-check.md)** `scaling-check`<br>Whether your app needs them yet: six scaling fixes judged from your code, the file behind each answer, the monthly cost of each. | 79 |

</details>

<details>
<summary><strong>Writing</strong> · 5 tips: Orwell's rules, one-line de-AI prompt, README rewrites, task briefs.</summary>

| Tip | Saves |
| :-- | :-: |
| **[Orwell's 6 writing rules for CLAUDE.md and AGENTS.md](./plugins/copybook/skills/writing-tips/references/orwells-6-writing-rules.md)** `orwells-6-writing-rules`<br>Banning AI words one by one never ends: 6 rules from 1946 for your global rules file, plus prompts for docs, PRs and reports. | 12K |
| **[Engineer's task brief from GPT-6 Pro](./plugins/copybook/skills/writing-tips/references/task-brief-from-gpt-6-pro.md)** `task-brief-from-gpt-6-pro`<br>Before a task goes to Codex: GPT-6 Pro finds what you haven't thought through and writes a brief an engineer could take. | 1.5K |
| **[README rewrite prompt and Impeccable polish](./plugins/copybook/skills/writing-tips/references/readme-rewrite-and-polish.md)** `readme-rewrite-and-polish`<br>Rewrite the whole README for first-time readers when a full rewrite is requested. Single-section edits stay local. | 237 |
| **[Content team of 9 skill sets in Claude Code](./plugins/copybook/skills/writing-tips/references/content-team-of-9-skill-sets.md)** `content-team-of-9-skill-sets`<br>Making content solo: skills for topics, writing, visuals, video, sound and scheduling, installed and tried on one topic. | 176 |
| **[Your own offline dictation app](./plugins/copybook/skills/writing-tips/references/your-own-offline-dictation-app.md)** `your-own-offline-dictation-app`<br>You want to talk instead of type, with no monthly bill: an app of your own that turns speech into text offline on your Mac. | 85 |

</details>

Grouped by topic, most saved first; saves counted between 22 Jul 2026 and 2 Jan 2027, each tip's date in its file.

The words the tips use are in the [glossary](docs/glossary.md); the tips that stay on copybook.page are listed in [scope](docs/scope.md).

## Skills

Popular open-source skills for coding agents, rewritten by Copybook. Each loads by itself when the task fits. They install as a plugin of their own, `copybook-skills`.

<details>
<summary><strong>What it holds</strong> · 31 skills</summary>

| Skill | What it does | Licence |
| :-- | :-- | :-- |
| **[verify-work-done](./plugins/copybook-skills/skills/verify-work-done/SKILL.md)** | Runs the check behind each claim before your agent says the work is done, and names what it did not run. | [MIT](./plugins/copybook-skills/skills/verify-work-done/LICENSE) |
| **[ship-web-video](./plugins/copybook-skills/skills/ship-web-video/SKILL.md)** | Gets a finished video onto a web page: small files with no audio track, a poster, the markup and the checks. | [Apache-2.0](./plugins/copybook-skills/skills/ship-web-video/LICENSE) |
| **[find-root-cause](./plugins/copybook-skills/skills/find-root-cause/SKILL.md)** | Reproduces a bug, traces it to the line where it starts, proves one cause and fixes every copy; stops after two failed fixes. | [MIT](./plugins/copybook-skills/skills/find-root-cause/LICENSE) |
| **[optimize-react](./plugins/copybook-skills/skills/optimize-react/SKILL.md)** | Measures one slow React or Next.js route, fixes the main cause and reports the before and after medians. | [MIT](./plugins/copybook-skills/skills/optimize-react/LICENSE) |
| **[test-in-browser](./plugins/copybook-skills/skills/test-in-browser/SKILL.md)** | Clicks through a web flow with Playwright, asserts each step and reports what passed, what failed and what was not checked. | [Apache-2.0](./plugins/copybook-skills/skills/test-in-browser/LICENSE.txt) |
| **[write-video-brief](./plugins/copybook-skills/skills/write-video-brief/SKILL.md)** | Plans a launch film or product video before it is built: one message, the beats with seconds, every on-screen line and a SPEC.md. | [Apache-2.0](./plugins/copybook-skills/skills/write-video-brief/LICENSE) |
| **[polish-video-motion](./plugins/copybook-skills/skills/polish-video-motion/SKILL.md)** | Polishes a rendered film in three measured rounds (easing, cursor, holds) and lists each change with its second. | [Apache-2.0](./plugins/copybook-skills/skills/polish-video-motion/LICENSE) |
| **[test-ui-worst-case](./plugins/copybook-skills/skills/test-ui-worst-case/SKILL.md)** | Renders a component with the worst real data at phone and desktop width, measures what breaks and fixes the component, not the data. | [MIT](./plugins/copybook-skills/skills/test-ui-worst-case/LICENSE) |
| **[review-my-changes](./plugins/copybook-skills/skills/review-my-changes/SKILL.md)** | Reviews a branch before merge: follows each changed function to its callers outside the diff, proves each bug by running it and ranks them. | [MIT](./plugins/copybook-skills/skills/review-my-changes/LICENSE) |
| **[write-session-handoff](./plugins/copybook-skills/skills/write-session-handoff/SKILL.md)** | Writes one handoff file outside the repo that separates proven checks from stale ones, links existing specs instead of copying them, and redacts secrets so a fresh agent can resume safely. | [MIT](./plugins/copybook-skills/skills/write-session-handoff/LICENSE) |
| **[build-throwaway-prototype](./plugins/copybook-skills/skills/build-throwaway-prototype/SKILL.md)** | Builds a throwaway prototype that answers one named design question from one command or one HTML file while leaving production code untouched. | [MIT](./plugins/copybook-skills/skills/build-throwaway-prototype/LICENSE) |
| **[write-issue-briefs](./plugins/copybook-skills/skills/write-issue-briefs/SKILL.md)** | Sorts open issues and outside PRs into duplicate, needs info, or ready, reproduces bugs on the current code, and turns each ready item into a brief an agent can build from. | [MIT](./plugins/copybook-skills/skills/write-issue-briefs/LICENSE) |
| **[write-domain-glossary](./plugins/copybook-skills/skills/write-domain-glossary/SKILL.md)** | Writes GLOSSARY.md with one term per concept, the aliases to stop using, and every file where two concepts share one word. | [MIT](./plugins/copybook-skills/skills/write-domain-glossary/LICENSE) |
| **[check-skill-before-install](./plugins/copybook-skills/skills/check-skill-before-install/SKILL.md)** | Finds two or three candidate skills, reads each one for scripts, network calls, file writes, licence, and name clashes, and suggests an install command only if a skill passes the checks. | [MIT](./plugins/copybook-skills/skills/check-skill-before-install/LICENSE) |
| **[check-current-docs](./plugins/copybook-skills/skills/check-current-docs/SKILL.md)** | Reads the project lockfile and manifest, checks the official docs or browser guidance for the exact pinned versions, implements the current pattern without deprecated calls, and cites each choice with its URL, version, and date read. | [Apache-2.0](./plugins/copybook-skills/skills/check-current-docs/LICENSE) |
| **[plan-fixes-for-agents](./plugins/copybook-skills/skills/plan-fixes-for-agents/SKILL.md)** | Audits the repo read-only and writes ranked, self-contained fix plans with exact verification commands so another agent can land each change cold. | [MIT](./plugins/copybook-skills/skills/plan-fixes-for-agents/LICENSE) |
| **[add-pre-commit-checks](./plugins/copybook-skills/skills/add-pre-commit-checks/SKILL.md)** | Sets up a pre-commit hook that formats staged files, type-checks with the project config, and runs related tests, proven by blocked and fast commits. | [MIT](./plugins/copybook-skills/skills/add-pre-commit-checks/LICENSE) |
| **[polish-ui-details](./plugins/copybook-skills/skills/polish-ui-details/SKILL.md)** | Finds and applies targeted last-10% fixes for hit areas, tabular digits, named interruptible transitions, first-load motion, reduced motion, balanced headings, and image outlines without changing project tokens or desktop layout. | [MIT](./plugins/copybook-skills/skills/polish-ui-details/LICENSE) |
| **[check-live-deploy](./plugins/copybook-skills/skills/check-live-deploy/SKILL.md)** | Verifies that the canonical public URL serves the merged commit past any cache and that the change itself works live, reporting live, not live or unknown with evidence. | [MIT](./plugins/copybook-skills/skills/check-live-deploy/LICENSE) |
| **[split-boolean-props](./plugins/copybook-skills/skills/split-boolean-props/SKILL.md)** | Reshapes boolean flags into explicit variants or composed parts, adds the new case without another boolean, and verifies every existing call site renders the same. | [CC-BY-4.0](./plugins/copybook-skills/skills/split-boolean-props/LICENSE) |
| **[run-affected-tests](./plugins/copybook-skills/skills/run-affected-tests/SKILL.md)** | Selects and runs the smallest set of affected tests, states why each test belongs, and widens for blind spots the import graph misses. | [CC-BY-4.0](./plugins/copybook-skills/skills/run-affected-tests/LICENSE) |
| **[find-stale-docs](./plugins/copybook-skills/skills/find-stale-docs/SKILL.md)** | Audits doc claims against the codebase and lists each stale line with concrete proof and a one-line fix. | [MIT](./plugins/copybook-skills/skills/find-stale-docs/LICENSE) |
| **[optimize-hot-path](./plugins/copybook-skills/skills/optimize-hot-path/SKILL.md)** | Profiles the real workload, records real calls, and delivers one faster function backed by exact replay checks and median timings across repeated runs. | [MIT](./plugins/copybook-skills/skills/optimize-hot-path/LICENSE) |
| **[trim-rules-for-model](./plugins/copybook-skills/skills/trim-rules-for-model/SKILL.md)** | Names the new model, reads its vendor's prompting guide and removes each rule the model no longer needs from CLAUDE.md and AGENTS.md, with the guide's line quoted, while every project rule stays. | [Apache-2.0](./plugins/copybook-skills/skills/trim-rules-for-model/LICENSE) |
| **[optimize-agent-usage](./plugins/copybook-skills/skills/optimize-agent-usage/SKILL.md)** | Moves routine work to a cheaper model, keeps the strongest one for plans and named reviews, sends lookups to the fastest model, and checks the config loads. | [CC-BY-4.0](./plugins/copybook-skills/skills/optimize-agent-usage/LICENSE) |
| **[debug-flaky-tests](./plugins/copybook-skills/skills/debug-flaky-tests/SKILL.md)** | Measures how often a test fails, isolates the cause, and repeats the failing case after fixing it. | [MIT](./plugins/copybook-skills/skills/debug-flaky-tests/LICENSE) |
| **[fix-failing-pr-checks](./plugins/copybook-skills/skills/fix-failing-pr-checks/SKILL.md)** | Reads a pull request’s failed checks, fixes their causes, and checks the full set after each push. | [MIT](./plugins/copybook-skills/skills/fix-failing-pr-checks/LICENSE) |
| **[design-cli-for-agents](./plugins/copybook-skills/skills/design-cli-for-agents/SKILL.md)** | Gives a command-line tool discoverable help, non-interactive input, useful errors, and safe retries. | [MIT](./plugins/copybook-skills/skills/design-cli-for-agents/LICENSE) |
| **[write-codex-goal](./plugins/copybook-skills/skills/write-codex-goal/SKILL.md)** | Writes one /goal prompt for an unattended Codex run that reads each named skill by its path, ends on a finish a command checks, and starts read-only jobs read-only. | [CC-BY-4.0](./plugins/copybook-skills/skills/write-codex-goal/LICENSE) |
| **[what-i-mean](./plugins/copybook-skills/skills/what-i-mean/SKILL.md)** | Works out what you meant from a loose message, does the work, and tells you the word you were looking for. The reply opens with your thought in one or two clear sentences. It waits for your yes before it deletes, pays, publishes or sends. In Codex, call it with $what-i-mean. | [MIT](./plugins/copybook-skills/skills/what-i-mean/LICENSE) |
| **[say-tasks-clearly](./plugins/copybook-skills/skills/say-tasks-clearly/SKILL.md)** | Tells you what it would build from your words, asks about the one thing you left out, says what that is called, then has you say the whole task again. While you practise, it changes no files. In Codex, call it with $say-tasks-clearly. | [MIT](./plugins/copybook-skills/skills/say-tasks-clearly/LICENSE) |

Each folder keeps its source's licence and a CHANGES.md naming the source at a fixed commit. The only scripts are ship-web-video, polish-video-motion and optimize-agent-usage's, which run on your own files when their steps call them.

</details>

<details>
<summary><strong>Install</strong> · Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and any other agent</summary>

A plugin updates when you update its marketplace. `npx skills` copies editable files into your project, and you update them by hand. Pick one route per agent: this plugin or `npx skills`. Two routes give you every skill twice. [Copybook in your agent](https://copybook.page/mcp) goes beside either. The skills stay out of Claude Code's / menu: each loads when your task fits, or when you ask for it by name.

**Claude Code**

```bash
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook-skills@copybook
```

Then, in a new session, describe the failure or ask to use `find-root-cause`. To update, run `claude plugin marketplace update copybook`, then `claude plugin update copybook-skills@copybook`.


**Codex**

```bash
codex plugin marketplace add Heyvhuang/copybook-skills
codex plugin add copybook-skills@copybook
```

Then describe the failure, or select `find-root-cause` with `$`. To update, run `codex plugin marketplace upgrade copybook`, then `codex plugin add copybook-skills@copybook`.


**Cursor**

```bash
npx skills@latest add Heyvhuang/copybook-skills -a cursor
```

When the installer asks which skills to take, pick them from the list above. Then describe the failure in Agent chat, or ask to use `find-root-cause`. To update, run `npx skills@latest update`.


**Gemini CLI**

```bash
gemini skills install https://github.com/Heyvhuang/copybook-skills.git --path plugins/copybook-skills/skills
```

Then ask for the job and name the skill, as in `use find-root-cause on this failing test`; `/skills list` shows what Gemini CLI has. Run the command again to update.


**GitHub Copilot**

```bash
npx skills@latest add Heyvhuang/copybook-skills -a github-copilot
```

When the installer asks which skills to take, pick them from the list above. Then name the skill in your prompt, as in `Use the find-root-cause skill on this failing test`. To update, run `npx skills@latest update`.


**Any other agent**

```bash
npx skills@latest add Heyvhuang/copybook-skills -a <agent>  # opencode, windsurf, amp, pi; omit -a to choose
```

When the installer asks which skills to take, pick them from the list above. Then describe the failure, or ask to use `find-root-cause`. To update, run `npx skills@latest update`.


If you added the copybook marketplace before copybook-skills was in it, refresh it first (`claude plugin marketplace update copybook`, in Codex `codex plugin marketplace upgrade copybook`), or the install says the plugin is not found.

**Moving from `skills`**

This plugin was called `skills`. Your existing skills keep their names. Keep one of the two. In Claude Code, add `--scope project` to the last two lines if you installed it in a project:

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

</details>

## Single-job skills

These are 10 of the most copied tips on copybook.page, each a skill of its own named for the job it does. Each holds its tip's own text and links to the tip's page. Install the ones you need from skills.sh:

```bash
npx skills@latest add Heyvhuang/copybook-skills --skill stop-overengineering
```

<details>
<summary>The 10 skills</summary>

| Skill | What it does | Tip |
| :-- | :-- | :-- |
| **[stop-overengineering](./standalone/tips/stop-overengineering/SKILL.md)** | You ask for a config change and get a framework: rules to change the minimum, reuse what is there and ask before doing more. | [Scope Guard: AGENTS.md rules for small tasks](https://copybook.page/t/scope-guard-rules-for-agents-md) |
| **[coordinate-parallel-agents](./standalone/tips/coordinate-parallel-agents/SKILL.md)** | A job too big for one chat: one agent splits it up, gives the parts to other agents, and tests the combined result. | [Coordinator skill for Claude Code and Codex](https://copybook.page/t/coordinator-skill-for-claude-code-and-codex) |
| **[use-design-prompts](./standalone/tips/use-design-prompts/SKILL.md)** | Your site looks like every other AI site: get a DESIGN.md from 10 real sites, 3 mockups to pick from and a harsh score out of 10. | [5 design prompts, from references to polish](https://copybook.page/t/five-design-prompts-from-references-to-polish) |
| **[add-agents-md-rules](./standalone/tips/add-agents-md-rules/SKILL.md)** | Agents fill screens with taglines and helper text: one line keeps new screens clear, one weighs users, developers and agents. | [Two AGENTS.md lines: less text, UX/DX/AX](https://copybook.page/t/two-agents-md-lines-for-vibecoders) |
| **[design-html-pages](./standalone/tips/design-html-pages/SKILL.md)** | When a page reads like a wall of text, show the main ideas in diagrams and keep the details in tooltips and toggles. | [Claude Code prompt for HTML diagrams](https://copybook.page/t/make-html-pages-you-get-at-a-glance) |
| **[clean-mac-disk](./standalone/tips/clean-mac-disk/SKILL.md)** | Disk almost full: a read-only scan, a treemap of what development left behind, and a cleanup script only for what you tick. | [Disk map of dev leftovers](https://copybook.page/t/map-your-disk-before-cleaning-up-dev-leftovers) |
| **[review-agent-rules](./standalone/tips/review-agent-rules/SKILL.md)** | Agents follow an outdated CLAUDE.md over your code: one rule that puts your code first, and names each line that is out of date. | [Rule for an outdated CLAUDE.md](https://copybook.page/t/review-outdated-claude-md-rules-against-your-code) |
| **[add-writing-rules](./standalone/tips/add-writing-rules/SKILL.md)** | Banning AI words one by one never ends: 6 rules from 1946 for your global rules file, plus prompts for docs, PRs and reports. | [Orwell's 6 writing rules for CLAUDE.md and AGENTS.md](https://copybook.page/t/orwell-writing-rules-for-claude-md-and-agents-md) |
| **[check-before-launch](./standalone/tips/check-before-launch/SKILL.md)** | Your vibe-coded site is about to go live: one launch check fixes design, mobile layout, broken buttons, links and error states. | [Vibe-coded site pre-launch check: 20 page items](https://copybook.page/t/check-20-things-before-shipping-a-vibe-coded-site) |
| **[find-startup-ideas](./standalone/tips/find-startup-ideas/SKILL.md)** | To find a problem people would pay to solve, the prompt ranks three startup ideas using customer complaints with links. | [Market research prompt for startup ideas](https://copybook.page/t/find-startup-ideas-with-overnight-market-research) |

</details>

## When something goes wrong

Sometimes a tip misbehaves: on a new model it no longer does what its steps say. [Open an issue](https://github.com/Heyvhuang/copybook-skills/issues/new/choose) and choose "Tip stopped working". Say which tip, which agent and model, and what happened.

The tip goes into the weekly check. One that stops working comes off the list.

## Contributing

Every file here is generated from the tips at copybook.page whenever a tip is added or checked again, so a change made in this repository, by hand or by pull request, is overwritten on the next sync. Open an issue instead ([how](.github/CONTRIBUTING.md)); the fix lands in the next sync, with you credited in the commit.

To suggest a tip, open "Suggest a tip" with a link to the post. Copybook takes tips from the posts readers saved most on X, and [@Voxyz_ai](https://x.com/Voxyz_ai) decides what goes in.

## Updating

What changed is in the [changelog](CHANGELOG.md). To hear when tips are added, changed or retired, choose **Watch** → **Custom** → **Releases** here, or get [new tips by email](https://copybook.page/about#email-about-title).

First public release: [1.0.0](CHANGELOG.md), 14 Nov 2026, 134 tips.

<details>
<summary>Update commands</summary>

At its first ordinary use each session Copybook checks the version published on GitHub, and it asks before running an update. A read-only finish check leaves that for the next ordinary use.

Refresh the marketplace and update the plugin using the commands below for a user install; use the recorded scope for another install. Start a new session, check the installed version and compare its router and one reference file with the same files in the published tag. For a skills.sh copy, use [its update command](#skillssh) and verify the refreshed commit and files. For ChatGPT, use Sync now and inspect the import report; upload a new ZIP for a ZIP install. What changed is in the [changelog](CHANGELOG.md).

### Claude Code

```bash
claude plugin marketplace update copybook
claude plugin update copybook@copybook --scope user --json
claude plugin list --json
```

### Codex

```bash
codex plugin marketplace upgrade copybook
codex plugin add copybook@copybook
codex plugin list --json
```

### skills.sh

To update the Copybook skills you installed, run this in the same project, or choose the global scope for a global install.

```bash
npx skills@latest update copybook codebase-tips review-tips design-tips long-run-tips model-tips launch-tips writing-tips
```

If an older install cannot refresh after the first public release, back up local changes and record every Copybook plugin and its scope. Remove the Copybook marketplace, add it again from the same repository and reinstall each intended plugin. Removing a marketplace can remove its plugins. Then start a new session and verify the installed version and files.

```bash
claude plugin marketplace remove copybook
claude plugin marketplace add Heyvhuang/copybook-skills
claude plugin install copybook@copybook --scope user
```

```bash
codex plugin remove copybook@copybook
codex plugin marketplace remove copybook
codex plugin marketplace add Heyvhuang/copybook-skills
codex plugin add copybook@copybook
```

</details>

## License

Copybook’s original skill text and instructions are licensed under [CC BY 4.0](LICENSE-CONTENT). Credit Copybook (@Voxyz_ai), link to the source and license, and indicate any changes. The credit we’d like is a link to the tip’s page on copybook.page, given in its file’s Source line. Third-party quotations are excluded from this grant; the [third-party notices](LICENSE-NOTICES.md) list them. Manifests, configuration and other original non-text assets use the [MIT License](LICENSE). Keep its copyright and permission notice with copies. Neither license covers the Copybook name or mark.
