# Changes

This folder is a modified work under the Apache License 2.0 (LICENSE), Copyright 2026 HeyGen, Inc. The repository has no NOTICE file at that revision.

Source: [heygen-com/hyperframes at commit 6b8be5e0eb47ffc747c499c077b76dfccd7d806e](https://github.com/heygen-com/hyperframes/tree/6b8be5e0eb47ffc747c499c077b76dfccd7d806e/skills/hyperframes/references), skills/hyperframes/references.

From skills/hyperframes/references/motion.md and review.md: eases by role, spring damping ranges, overlap and stagger values, hold rules, transitions with a cause, and the independent-review pass. Copybook rewrote them on 29 Nov 2026 into three fixed rounds with values measured on its own films, and added the cursor rules, the closed-form spring, the pitfalls and example.md. scripts/sheet.sh, strip.sh and cmp-ref.sh are Copybook's own.

1.1.0, 30 Nov 2026: the example is the three measured rounds on the cutnote launch film, and the page's film sets its first build beside the polished one with the measured cursor path; the end hold is proved with probe.sh; sheet.sh, strip.sh and cmp-ref.sh read the film's ratio instead of padding to 16:9, and cmp-ref.sh works with one row.

1.1.1, 30 Nov 2026: scripts/hold.sh proves the end hold inside this skill (every frame in the window within 45 dB of the last); 1.1.0 pointed to probe.sh, which ships only with ship-web-video. The example records the launch film's end as the measured 1.9 s.

30 Nov 2026: moved from Copybook Pro to the free pack; the example no longer points to a film on its Pro page.
