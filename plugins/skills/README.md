# Skills

Popular open-source skills for coding agents, rewritten by Copybook. Each loads by itself when the task fits.

## Install

In Claude Code:

```text
/plugin marketplace add Heyvhuang/copybook-skills
```

```text
/plugin install skills@copybook
```

In Codex:

```bash
codex plugin marketplace add Heyvhuang/copybook-skills
codex plugin add skills@copybook
```

If you added the copybook marketplace before skills was in it, refresh it first (`/plugin marketplace update copybook`, in Codex `codex plugin marketplace upgrade copybook`), or the install says the plugin is not found.

## What it holds

| Skill | What it does | Licence |
| :-- | :-- | :-- |
| **[verify-work-done](./skills/verify-work-done/SKILL.md)** | Runs the check behind each claim before your agent says the work is done, and names what it did not run. | [MIT](./skills/verify-work-done/LICENSE) |
| **[ship-web-video](./skills/ship-web-video/SKILL.md)** | Gets a finished video onto a web page: small files with no audio track, a poster, the markup and the checks. | [Apache-2.0](./skills/ship-web-video/LICENSE) |
| **[find-root-cause](./skills/find-root-cause/SKILL.md)** | Reproduces a bug, traces it to the line where it starts, proves one cause and fixes every copy; stops after two failed fixes. | [MIT](./skills/find-root-cause/LICENSE) |
| **[optimize-react](./skills/optimize-react/SKILL.md)** | Measures one slow React or Next.js route, fixes the main cause and reports the before and after medians. | [MIT](./skills/optimize-react/LICENSE) |
| **[test-in-browser](./skills/test-in-browser/SKILL.md)** | Clicks through a web flow with Playwright, asserts each step and reports what passed, what failed and what was not checked. | [Apache-2.0](./skills/test-in-browser/LICENSE.txt) |
| **[write-video-brief](./skills/write-video-brief/SKILL.md)** | Plans a launch film or product video before it is built: one message, the beats with seconds, every on-screen line and a SPEC.md. | [Apache-2.0](./skills/write-video-brief/LICENSE) |
| **[polish-video-motion](./skills/polish-video-motion/SKILL.md)** | Polishes a rendered film in three measured rounds (easing, cursor, holds) and lists each change with its second. | [Apache-2.0](./skills/polish-video-motion/LICENSE) |
| **[test-ui-worst-case](./skills/test-ui-worst-case/SKILL.md)** | Renders a component with the worst real data at phone and desktop width, measures what breaks and fixes the component, not the data. | [MIT](./skills/test-ui-worst-case/LICENSE) |
| **[review-my-changes](./skills/review-my-changes/SKILL.md)** | Reviews a branch before merge: follows each changed function to its callers outside the diff, proves each bug by running it and ranks them. | [MIT](./skills/review-my-changes/LICENSE) |
| **[write-session-handoff](./skills/write-session-handoff/SKILL.md)** | Writes one handoff file outside the repo that separates proven checks from stale ones, links existing specs instead of copying them, and redacts secrets so a fresh agent can resume safely. | [MIT](./skills/write-session-handoff/LICENSE) |
| **[build-throwaway-prototype](./skills/build-throwaway-prototype/SKILL.md)** | Builds a throwaway prototype that answers one named design question from one command or one HTML file while leaving production code untouched. | [MIT](./skills/build-throwaway-prototype/LICENSE) |
| **[write-issue-briefs](./skills/write-issue-briefs/SKILL.md)** | Sorts open issues and outside PRs into duplicate, needs info, or ready, reproduces bugs on the current code, and turns each ready item into a brief an agent can build from. | [MIT](./skills/write-issue-briefs/LICENSE) |
| **[write-domain-glossary](./skills/write-domain-glossary/SKILL.md)** | Writes GLOSSARY.md with one term per concept, the aliases to stop using, and every file where two concepts share one word. | [MIT](./skills/write-domain-glossary/LICENSE) |
| **[stop-destructive-git](./skills/stop-destructive-git/SKILL.md)** | Installs a Claude Code PreToolUse hook that parses Bash commands into real tokens and blocks destructive git actions, verified with piped JSON tests. | [MIT](./skills/stop-destructive-git/LICENSE) |
| **[check-skill-before-install](./skills/check-skill-before-install/SKILL.md)** | Finds two or three candidate skills, reads each one for scripts, network calls, file writes, licence, and name clashes, and recommends one pick with a proposed install command. | [MIT](./skills/check-skill-before-install/LICENSE) |
| **[check-current-docs](./skills/check-current-docs/SKILL.md)** | Reads the project lockfile and manifest, checks the official docs or browser guidance for the exact pinned versions, implements the current pattern without deprecated calls, and cites each choice with its URL, version, and date read. | [Apache-2.0](./skills/check-current-docs/LICENSE) |
| **[plan-fixes-for-agents](./skills/plan-fixes-for-agents/SKILL.md)** | Audits the repo read-only and writes ranked, self-contained fix plans with exact verification commands so another agent can land each change cold. | [MIT](./skills/plan-fixes-for-agents/LICENSE) |
| **[add-pre-commit-checks](./skills/add-pre-commit-checks/SKILL.md)** | Sets up a pre-commit hook that formats staged files, type-checks with the project config, and runs related tests, proven by blocked and fast commits. | [MIT](./skills/add-pre-commit-checks/LICENSE) |
| **[polish-ui-details](./skills/polish-ui-details/SKILL.md)** | Finds and applies targeted last-10% fixes for hit areas, tabular digits, named interruptible transitions, first-load motion, reduced motion, balanced headings, and image outlines without changing project tokens or desktop layout. | [MIT](./skills/polish-ui-details/LICENSE) |
| **[check-live-deploy](./skills/check-live-deploy/SKILL.md)** | Verifies that the canonical public URL serves the merged commit past any cache and that the change itself works live, reporting live, not live or unknown with evidence. | [MIT](./skills/check-live-deploy/LICENSE) |
| **[split-boolean-props](./skills/split-boolean-props/SKILL.md)** | Reshapes boolean flags into explicit variants or composed parts, adds the new case without another boolean, and verifies every existing call site renders the same. | [CC-BY-4.0](./skills/split-boolean-props/LICENSE) |
| **[run-affected-tests](./skills/run-affected-tests/SKILL.md)** | Selects and runs the smallest set of affected tests, states why each test belongs, and widens for blind spots the import graph misses. | [CC-BY-4.0](./skills/run-affected-tests/LICENSE) |
| **[find-stale-docs](./skills/find-stale-docs/SKILL.md)** | Audits doc claims against the codebase and lists each stale line with concrete proof and a one-line fix. | [MIT](./skills/find-stale-docs/LICENSE) |
| **[optimize-hot-path](./skills/optimize-hot-path/SKILL.md)** | Profiles the real workload, records real calls, and delivers one faster function backed by exact replay checks and median timings across repeated runs. | [MIT](./skills/optimize-hot-path/LICENSE) |
| **[trim-rules-for-model](./skills/trim-rules-for-model/SKILL.md)** | Names the new model, reads its vendor's prompting guide and removes each rule the model no longer needs from CLAUDE.md and AGENTS.md, with the guide's line quoted, while every project rule stays. | [Apache-2.0](./skills/trim-rules-for-model/LICENSE) |
| **[optimize-agent-usage](./skills/optimize-agent-usage/SKILL.md)** | Moves routine work to a cheaper model, keeps the strongest one for plans and named reviews, sends lookups to the fastest model, and checks the config loads. | [CC-BY-4.0](./skills/optimize-agent-usage/LICENSE) |
| **[write-codex-goal](./skills/write-codex-goal/SKILL.md)** | Writes one /goal prompt for an unattended Codex run that reads each named skill by its path, ends on a finish a command checks, and starts read-only jobs read-only. | [CC-BY-4.0](./skills/write-codex-goal/LICENSE) |

Each folder keeps its source's licence and a CHANGES.md naming the source at a fixed commit. The only scripts are ship-web-video, polish-video-motion and optimize-agent-usage's, which run on your own files when their steps call them.
