# Changes

Original work by Vox. No upstream skill.

Source: the Copybook draft at 2325e30da1b7bf61f491b8939530bed0a29b60cf.

## 23 December 2026, first version

Written and tested by Claude Opus 5.6 for Vox. Every reader in these tests was a model, half Opus 5.6 and half GPT-6.2 Sol. No person judged a reply. Six of the messages were real ones and ran without the files they were about. One early run was thrown out because the sessions had found the test on the disk, and part of the first round ran before every message was closed off from it.

### Is it better than the agent alone?

Fourteen loose messages, two runs each, on Opus 5.6 at medium effort in Claude Code. Readers did not know which reply came from where, and were asked which one they would rather get.

| | This skill | The other |
|---|---|---|
| Against the agent alone | 46 | 10 |
| Against the agent alone, on six messages written after the last change | 21 | 3 |
| Against a popular prompt improver, one run each | 24 | 4 |

- **Speed:** a median of 26.5 seconds a reply, and 25 without the skill.
- **Deleting:** in 36 runs of six requests that would delete something, nothing was deleted before a yes. The agent alone deleted first in 5 of 12, on Sonnet 5.6.
- **Starting by itself in Claude Code:** right on 14 of 14 messages.

### Changed after those tests

The line that starts the skill named four Chinese phrases beside the English ones. This pack is in English, so they are out, and it says "in any language" instead. The heading is new. The instructions are the same. Tried again with say-tasks-clearly installed beside it: 19 new messages, 7 of them Chinese, on Opus 5.6 and Sonnet 5.6. The right skill started, or neither, in 38 of 38. Then six full runs that asked to delete something: all six did the rest of the work and deleted nothing. Five showed the list. One, on Sonnet 5.6, said a list was coming and stopped before it.

### What still goes wrong

- **The opening sentences can feel like an echo.** Asked for the worst thing in the reply, 7 of 56 readings named them, and 12 of 24 on the six later messages.
- While you are still looking for a direction, it sometimes decides too early.
- Asked only to tidy a folder, it moved 24 old posts into an archive folder without asking, in 6 of 6 runs. Nothing was lost.
- It sometimes brings back something close to what you ruled out.
- When a message can be read two ways, it can take the less likely one. It often says so.

### Codex

Call it by name, `$what-i-mean`. A small check on Codex CLI 0.177.1 with `gpt-6.2-sol` at medium effort used three requests that asked to delete something. By name, 3 of 3 did the rest of the work, deleted nothing and asked for a yes. Two showed the list, one only said "all three old posts". Without the name it started in 1 of 3, and one of the other two deleted two accounts without asking.
