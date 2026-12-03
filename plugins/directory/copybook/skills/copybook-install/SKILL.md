---
name: copybook-install
description: Finds ready-made Copybook tips (prompts, AGENTS.md and CLAUDE.md rules, skills, slash commands and setups for coding agents) that fit this repo and what the user is doing right now, checks each against what the repo already has, and puts the right ones in, verbatim or as a few adapted lines, after showing the user the exact text. Use it whenever the user wants a ready-made prompt, rules, a skill, a command or an agent setup; wants to improve AGENTS.md, CLAUDE.md, Cursor rules or their Claude Code or Codex setup; asks what to check before launch, or how to get their agent to plan, review, test or stay on task; asks whether Copybook text already in the repo is still current; mentions Copybook; or asks any of this in another language. Not for writing a prompt, command or skill to the user's own spec, their product's own prompts, or adding tips to Copybook itself. Needs the Copybook MCP server.
---

# Copybook

Copybook is a library of prompts, rules, skills and setups for coding agents. Each tip gives the exact text to copy, where it goes, what you should see, and sometimes a dated check. The Copybook MCP server searches it, in English, and for one need of a repo brings back only the parts of a tip that meet it, in the tip's own lines. It also says whether text a repo took from Copybook is still what the tip says, by the IDs in the source line above it.

Your job: pick the few tips that fit this repo and this moment, make sure each adds something the repo doesn't already have, and put them in without surprising the user. The server sees only your short queries and those IDs. You can read the repo, so judging fit, spotting duplicates and adapting lines are yours.

Be quick, the user is waiting, and each round trip costs more than the call in it. Work in about five turns: load the Copybook tools and read the repo in one (the command in step 1), find the parts in one (`find_snippets` for each need and one `search_tips`, together, with `check_installed` when the repo has Copybook source lines), check the repo in one, then send one short message. A sixth, `get_tip` on two tips at most, comes only when step 4 needs it. Don't audit the code or research beyond the tips; finding problems is what the tips do once they're in.

The judgement itself is quick: a few cards against a few files. The skill leaves your thinking effort as the user set it, since it runs on any model, and only notices when a run is slow: the command in step 1 and the check in step 5 each print `date +%s`. If the second reading is more than 120 seconds after the first, add one line before the closing question, once per session and in the user's language: "If that felt slow: this skill needs little thinking, and at a lower thinking effort (in Claude Code, `/effort medium`) it ran in about a minute with the same results in Copybook's tests." Never change the setting yourself.

## Tools

The server is usually named `copybook` (`Copybook` as a claude.ai connector); in Claude Code its tools read `mcp__copybook__find_snippets` and so on.

- `find_snippets`: `need`, one need of this repo in plain English words, up to 200 characters, never code or file contents; and `slug`, only for a tip you already chose from a search card, to answer for that tip alone. It answers with one tip's title, link, paste line and check, and a `state`. `fit`: the parts to paste, in the tip's own lines: whole blocks, or the sections of a checklist the need names (`use: sections`, their headings in `sections`); a short tip comes whole. `menu`: the tip fits, but the need names none of its parts; it lists them, so pick one with the repo in view and read it with `get_tip`. `none`: no tip holds every informative word of the need (step 4). Each part and menu entry has a `mark`, its ID for the source line (step 6): `block 1a2b3c4d`, or for sections `sections: <headings>, units: <IDs>`.
- `check_installed`: one argument, `ids`, up to 100 IDs from the repo's Copybook source lines, each `<slug>#<8 hex>`: the slug from the line's URL (`copybook.page/t/<slug>`), then each 8-hex ID in its mark. Nothing else goes in: no file contents or paths. Per tip: `live`, `superseded` (`superseded_by` names the tip that replaces it) or `retired` (its latest check broke), with its check and `durability`. Per ID: `current` (the tip still has that text, in the block named) or `changed` (it no longer does). A tip with a changed ID lists its `blocks` now, in the tip's order, each with its `mark`. `unknown` lists IDs whose slug no tip has. Without a Copybook sign-in it checks nothing and its `message` says how this client signs in: pass that line on.
- `search_tips`: for options, and for a need `find_snippets` can't place. `query` (English, up to 200 characters), optional `kind` (`prompt`, `rules`, `skill`, `command`, `config`, `mcp`, `subagent`, `plugin`) and `limit` (default 3; use 8). Each card has a `state`. `match`: the tip's title, summary or tags hold the query's rarest words, but it can still miss part of the ask. `related`: only the closest words. Judge every card from its summary, tools and paste line.
- `get_tip`: one argument, `slug`, which takes a tip's slug, its copybook.page URL or its X post URL. Returns every asset in full, the steps (`copy`, `paste`, `get`), notes, `latest_check`, `retired`, `superseded_by` and `url`. `found: false` means the tip isn't in Copybook; its suggestions are guesses, and the reason `popular; no reference match` means unrelated.

If Copybook answers that today's free lookups are used up, tell the user once, in its words, and do not call Copybook again today.

Results are in English, the text the checks ran on, even when the user writes Chinese. Leave the user's agent out of the need or query and skip the `tool` filter: only a few tips are for any agent (`tools: ["any"]`), and the filter drops them while naming an agent demotes them. Read `tools` on the cards instead, and pass over a card whose tools list neither the user's agent nor `any`.

If the tools aren't there and can't be loaded, don't recommend tips from memory. Give the way to add the server: Claude Code `claude mcp add --scope user --transport http copybook https://copybook.page/mcp/account`, Codex `codex mcp add copybook --url https://copybook.page/mcp/account`. Searching needs no sign-in; `check_installed` needs one, from the client (Claude Code: `claude mcp login copybook`; Codex: `codex mcp login copybook`). For Claude.ai or Claude Desktop, add https://copybook.page/mcp/account at Customize > Connectors > + Add > Add custom connector, choose Sign in now and Register automatically, sign in to Copybook and approve, then enable Copybook in the chat's + > Connectors menu. If the user asked for Copybook, stop there; otherwise say it in one line and help with what they asked.

## Workflow

Copy this checklist and tick it off:

```
Copybook
- [ ] 1. Project: stack, agent, agent files, Copybook source lines
- [ ] 2. Session: branch, recent commits, what the user is in the middle of
- [ ] 3. Intent in one line, then 1 to 3 needs in English
- [ ] 4. find_snippets on each need and one search, check_installed on the source lines; get_tip only where step 4 says
- [ ] 5. Check each: fits, already there, conflicts, current; report each source line
- [ ] 6. Plan each: whole, adapted or skipped, and its file
- [ ] 7. Show the exact text and wait for a yes
- [ ] 8. Write what was shown, then re-read it
```

### 1. Project

Read only what changes which tips fit. One command, run in the same turn as loading the tools, covers this step and the next:

```sh
date +%s; ls -a; git branch --show-current; git status --short | head -n 20; git log --oneline -10
head -n 40 README.md 2>/dev/null; head -n 60 package.json pyproject.toml go.mod Cargo.toml 2>/dev/null
ls .claude .claude/commands .claude/skills .cursor/rules .github/workflows 2>/dev/null
git ls-files | grep -E '(^|/)(CLAUDE|AGENTS|GEMINI)\.md$' | head -n 20
head -n 150 AGENTS.md CLAUDE.md GEMINI.md .github/copilot-instructions.md .mcp.json 2>/dev/null
git grep -nIi 'from copybook:' | head -n 40
```

What to look for in it; read another file only when a tip's check needs it:

- What it is: the README's first screen and the manifest (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`).
- Where it runs: deploy and CI config (`vercel.json`, `Dockerfile`, `.github/workflows/`).
- What the agent already reads: `AGENTS.md`, `CLAUDE.md` (and nested ones), `.claude/` (commands, skills, agents, settings), `.cursor/rules/`, `.github/copilot-instructions.md`, `GEMINI.md`, `.mcp.json`.
- What came from Copybook: each `From Copybook:` or `Adapted from Copybook:` line marks an earlier install, and its IDs say which text (step 4).

The user's agent is the one you are running in, unless they name another; the files show what else the team uses. With no repo to read (a chat with no files), work from what the user said and say that the check against their files was skipped.

### 2. Session

What the user is in the middle of narrows the pick more than the stack does: the branch name, `git status`, `git log --oneline -10`, an open plan or TODO, the error they just hit. On a branch called `fix/stripe-webhook`, "a review prompt" means a review that looks hard at payments, not a generic one.

### 3. Intent and needs

Write the intent in one line: what should change in how the agent works, and where. Then 1 to 3 needs, one each, in plain English even when the user writes another language, in the words a tip would use for the job: `pre-launch checklist`, `stop agent editing files outside the task`, `review Stripe webhook code`. Leave out the stack and other detail unless the tip must be about it: `find_snippets` brings back a tip only when it holds every informative word of the need, so `pre-launch checklist for a Next.js app` finds nothing where `pre-launch checklist` finds the launch checklists.

When the user only asks whether their Copybook text is current, there may be no need to search: check and report.

Needs and queries leave the machine. Send need words, and a public name such as Stripe only where the tip must be about it: no code, file contents, secrets, customer names or private project names.

### 4. Find the parts

In one turn, run each need through `find_snippets`, and the request once through `search_tips` (`limit` 8, in a few English words; pass `kind` when the user asked for one, such as a skill, rules or a command).

- A `fit` is the tip's own text, each part with its mark, so it needs no `get_tip` and no second call; judge it in step 5 like any tip.
- A `menu` lists the tip's parts with their marks: pick one with the repo in view and read it with `get_tip`, whose assets come in the menu's order.
- A `none` means no tip holds every informative word of that need, which can mean only that one word was extra. Look for the need among the search cards, reading each card's summary, tools and paste line, `match` cards first. To install a card that fits, call `find_snippets` with the need and its `slug`, and `get_tip` on that tip, in one turn: `find_snippets` answers for its tip alone, with the parts and their marks or a menu of its parts and their marks, and `get_tip` has the text of a part picked from that menu. If no card fits, that need gets nothing.

When step 1 found Copybook source lines, send their IDs to `check_installed` in this same turn, all lines in one call. A line with no IDs was written before Copybook gave them: where the user asked about it, compare its text with the tip's own (`get_tip`) and say the check was by eye.

If the tools list no `find_snippets` (an older server, or a chat that loaded the tools before it came), search each need with `search_tips` (`limit` 8) instead, in that same turn. If they list no `check_installed` and step 1 found Copybook source lines, say in one line that those can't be checked by their IDs with this server; where the user asked about them, compare their text with `get_tip`'s.

`get_tip` (two tips at most, in one turn) is for a `menu`, a link the user pasted, a tip they name by its title (search that title, then treat the card that is that tip as any card you install), a whole install whose other blocks or notes you need, and the new text of a `changed` install. Without `find_snippets`, it is also how you read a search card you mean to install. A `retired` tip gives way to its `superseded_by` tip; with none, skip it and cite its `latest_check` note.

If no need found a tip that fits, say so in one line, and don't stretch a card to cover the ask. If the user asked for Copybook, stop there; otherwise go on with what they asked.

### 5. Check each tip against the repo

Answer from files you read, not from memory:

1. **Fits?** Its `tools` include the user's agent or `any`, and what it assumes holds here (it is about Stripe; the repo uses Stripe).
2. **Already there?** Search the agent files for the tip's key lines and for the same rule in other words, in one `grep -rniE` over them, with `date +%s` in the same command. A rule that's already there is skipped, citing where it is. A Copybook source line marks an earlier install of that tip.
3. **Conflicts?** Something in the repo says the opposite (the repo wants tests first; the tip says not to write tests). Name the conflict and let the user choose.
4. **Current?** The check line (`find_snippets`) or `latest_check` (`get_tip`) gives the date and result of the last check; `no check on record` means nobody has checked it, and X saves show what people kept, not that it works. Read the note on a `changed` or `broken` result. When a tip names a model, CLI flag, setting or path, check quickly that it still exists (`--help`, the repo's config) and say what you couldn't check.

For each source line `check_installed` answered:

- `current`: one line, nothing to do.
- `changed`: the tip no longer has that text. Read it now (`get_tip`, whose assets are in the order of `blocks`; for sections, `find_snippets` with their headings and the `slug`), show the user what is different, and plan to replace the old text whole with the new and the new mark in its source line, on a yes. An adapted mark's IDs are its source's: there, say what changed in the source and let the user choose.
- `superseded`: name the tip that replaces it and offer it (`find_snippets` with its slug). `retired`: its latest check broke; give the check's note (`get_tip`) and offer to take it out. `unknown`: no tip has that slug now; say so.

### 6. Plan: whole, adapted or skipped

The paste step says what the text is for; the user's agent says which file. Claude Code reads `CLAUDE.md` and `.claude/`, and `AGENTS.md` only when there is no CLAUDE.md or CLAUDE.md has an `@AGENTS.md` line; Codex reads `AGENTS.md`; Cursor reads `.cursor/rules/`. So for a Claude Code user, a rule a tip sends to AGENTS.md goes into CLAUDE.md, or into AGENTS.md with that `@AGENTS.md` line. Keep it in the project unless the user asks for their global file (`~/.claude/`, `~/.codex/`), which changes every project.

- **Whole**, the default for prompts, procedures, skills, commands and configs: the asset goes in verbatim. A check is for that exact text, so fill only what the paste step tells the user to fill ("Replace [TASK]", "Fill in the brackets") and leave every other bracket as written: many are slots the agent fills each time it runs. A config merges into the file that's there, with the edits its paste step asks for. A prompt meant for the chat can be run as written once the user says so, or saved as a command for later; offer both. Saved as a command, it keeps its fill-ins open for each run.
- **Sections**, when `find_snippets` brings back the sections of a checklist that the need names: they go in as written, each from its heading to its last item, under a source line with their mark (`<!-- From Copybook: <url>, sections: <headings>, units: <IDs> -->`). The tip's check was on the whole list; say so.
- **Adapted**, for a rule file the repo already has, when tips add a few lines it lacks: take only those lines, use the repo's own paths, commands and names, and mark the block `<!-- Adapted from Copybook: <title>, <url>, <mark> -->` with the mark of the part the lines came from, one mark per source. Adapted lines carry no check; say so. Procedures and prompts stay whole: don't cut lines out of them.
- **Skipped**: doesn't fit, already there, conflicts, retired. One line each, so the user knows it was considered.

A whole install carries its source above it, or after any frontmatter in a file of its own: `<!-- From Copybook: <url>, <mark> -->` in Markdown, `# From Copybook: <url>, <mark>` in TOML, YAML or a shell script, with the part's mark as `find_snippets` gave it (`block 1a2b3c4d`), so `check_installed` can later tell whether it is current; with no mark (text read only with `get_tip`, or a server without marks), the URL alone. JSON takes no comments, so it gets none: give the URL in your reply and say it can't be checked later. In a Claude Code command or skill, `$ARGUMENTS`, `$0`, `$1` and so on stand for what the user types after it, so put a backslash before each such `$` in the tip's text (`\$5,000` shows as $5,000). A tip with `` !` `` or `${CLAUDE_` in it runs code as it loads: don't save it as a command or skill.

Keep the change small: three tips at most unless the user asks for more. The agent reads every line of its rule files on every task, and long files are followed less well.

### 7. Show, then wait

Nothing is written, installed or run before the user says yes, even when they asked you to "set it up". Reply in the user's language, the template's words too. Tips are in English and whole installs stay in English; adapted lines follow the language of the file they go into.

Show:

```
Intent: <one line>

1. <title> (<url>), <whole | sections | adapted>, <checked <date> on <model> | no check on record>
   <path> (<new file | edit>):
   <the source line, then the exact text, or a diff for an edit>

Installed already: <title> (<url>), <current | changed | superseded by <title> | retired>
   <for a change: what is different now, and the new text>

Skipped: <title>: <why>

Write these? All, some or none.
```

Keep the message to about 40 lines. Show a whole asset over 20 lines as its first five lines, then one line saying the rest goes in word for word as on the tip page, with its length; the user can read it there. Adapted text is always shown in full, since nobody has seen it before. Where you can't write files, the plan is the answer and the user copies it, so show whole assets in full.

### 8. Write, then check

Write what the plan named and nothing else: each source line, the text shown, and the full `get_tip` text of an asset shown in part. Re-read each changed file: the text is there once, in the right place, and nothing around it moved. Then give the tip's `get` step: what the user should see when it works, and how to try it now.

## Red flags

| Thought | Instead |
| --- | --- |
| "It's a match, so it fits." | `match` means the rare words line up. Read its summary and paste line against the ask. |
| "find_snippets said fit, so it fits." | `fit` means the need's words are in that tip's text. Check its tools and what it assumes against this repo, as for any card. |
| "Close enough." | A `related` card fits only if its summary, tools and paste say so. Otherwise say nothing fits. |
| "find_snippets said none, so nothing fits." | `none` means no tip holds every word of that need. Look for it among the search cards before you say so. |
| "I'll fetch the whole tip to be safe." | A `fit` is the tip's own text. `get_tip` costs a turn; use it when step 4 says so. |
| "I'll tidy the wording." | Edited text loses its check. Paste it whole, or mark it adapted. |
| "I'll fill in the brackets for them." | Only what the paste step says to fill. The other brackets are filled on each run. |
| "Thousands of saves, so it works." | Saves are popularity. Only `latest_check` is a check. |
| "The repo won't have this yet." | Search the agent files first. |
| "More rules are safer." | Every line costs attention on every task. Add the few that change behaviour here. |
| "They said set it up, so I can write." | Show the exact text and wait for a yes. |
| "The search needs context; I'll send the README." | Need words only. Code and file contents stay on the machine. |
| "The URL is enough for a source line." | Add the part's mark. Without its ID, `check_installed` can't tell later whether the text is current. |
| "It changed, so I'll update it." | Show what is different and wait for a yes, like any install. |
| "I'll name Claude Code in the query." | That demotes the tips for any agent. Read `tools` on the cards. |
| "The tip says AGENTS.md, so AGENTS.md." | The user's agent picks the file. Claude Code reads CLAUDE.md, or AGENTS.md through `@AGENTS.md`. |
