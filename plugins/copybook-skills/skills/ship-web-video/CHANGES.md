# Changes

This folder is a modified work under the Apache License 2.0 (LICENSE).

Source: [heygen-com/hyperframes at commit 6b8be5e0eb47ffc747c499c077b76dfccd7d806e](https://github.com/heygen-com/hyperframes/tree/6b8be5e0eb47ffc747c499c077b76dfccd7d806e/skills/hyperframes-cli), Copyright 2026 HeyGen, Inc. (its LICENSE). The repository has no NOTICE file at that revision.

From skills/hyperframes-cli/SKILL.md: the render formats and quality presets. The web delivery rules, the markup, scripts/encode-web.sh, probe.sh, size-check.sh and film.js and example.md are Copybook's own, written on 29 Nov 2026 from the checks its site runs on every film.

1.1.0, 30 Nov 2026: the example is the cutnote launch film shipped and checked (encode, probes and the page at 1440 and 390), shown on the page as a film; the phones note became a ratio check across every place the film shows; the poster pitfall now covers the player's own controls.

1.2.0, 30 Nov 2026: a loop in the first screen (a hero) carries `autoplay muted loop playsinline`, its poster and its size on the tag, so it plays where the script is late or blocked, and `controls`, so it can be paused there; film.js takes the controls off for its own Pause, stops such a loop under reduced motion or Save-Data and reloads it to its poster. Below the first screen nothing changes.

1.2.1, 30 Nov 2026: a hero has no `autoplay` on its tag. With autoplay it looped for a reader who asked for reduced motion whenever film.js failed; now the script starts it only when motion is allowed, and without the script the reader gets the poster and the browser's controls. The playback check covers the script served and blocked, motion on and reduced.
