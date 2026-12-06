# Changes

This folder is a modified work under the MIT License (LICENSE), Copyright (c) 2026 Matt Pocock.

Source: [mattpocock/skills at commit fe3b143d813e0d9f0b22531e4e4c5f239745d643](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/code-review), skills/engineering/code-review/SKILL.md.

Copybook rewrote it on 30 Nov 2026: every changed contract followed to its callers outside the diff, each finding proved by running it, and findings ranked by how often times how bad, with the small ones kept as notes. The source's two parallel reviewers (standards and spec) and its code-smell list were cut. example.md is Copybook's own.

It was written for Copybook Pro and moved here before release: in cb-pro-15 (30 Nov 2026) it beat the source skill (judged blind, both orders) but tied Copybook's free bug-score tip once and split with it once, and a Pro skill has to beat both.

4 Dec 2026: The description names how readers ask for a review: a patch, a read-only pre-merge pass, a dependency bump, affected callers and blast radius.
