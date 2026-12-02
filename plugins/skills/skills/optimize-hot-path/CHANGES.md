# Changes

The skill takes the MIT option for fast-anything and preserves both of its licence files. The upstream LICENSE-APACHE is stored as LICENSE.txt. The AAE MIT licence is in LICENSE.

## Sources

Source: [EL4CTEO/fast-anything at c0b520ef58103b157b4e2b0e933baf596750b981](https://github.com/EL4CTEO/fast-anything/tree/c0b520ef58103b157b4e2b0e933baf596750b981/skills/fast-anything), `skills/fast-anything/SKILL.md`.

Source: [chszlab/AgenticAlgorithmEngineering at 70b047997040d2f3a1dac1a10c391ac853593444](https://github.com/chszlab/AgenticAlgorithmEngineering/tree/70b047997040d2f3a1dac1a10c391ac853593444/claude-plugin/skills/aae), `claude-plugin/skills/aae/SKILL.md`.


## 1.0.0 draft

Drafted by Gemini 4 Neon from the spec, 2 Dec 2026.

The draft keeps these steps.

1. Profile the real workload (not the test suite); skip functions under 2% of the run.
2. Record real calls (inputs and outputs) of the chosen function; sanitise sensitive values.
3. State the hypothesis and the predicted speedup before changing code.
4. Change it (same language first; a native port only when the same-language fix falls short).
5. Replay every recording: outputs must match exactly; then benchmark medians of at least 5 runs; keep or discard.
Cut from the source material where applicable. the fast-anything CLI dependency (the steps work by hand), the aae knowledge base and philosophy.

## Effect

The 2 Dec 2026 Pro evaluation at `8e29f4ef` counted two ties and one loss against the pinned original. All six runs passed the eight fixture checks. Both judge orders preferred the original in the final pair for its broader replay coverage, with 20 edge cases to the Pro run’s 11. The skill moves to the free pack under ADR 0132. The worked example moved with it.
