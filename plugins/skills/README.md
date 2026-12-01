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

Each folder keeps its source's licence and a CHANGES.md naming the source at a fixed commit. The only scripts are ship-web-video and polish-video-motion's, which run on your own files when their steps call them.
