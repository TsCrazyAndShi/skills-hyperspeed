---
name: hyperspeed-debug
description: Use when the user types /hyperspeed-debug, or hits a bug, test failure, crash or unexpected behavior while hyperspeed mode is on.
---

# /hyperspeed-debug

Find the root cause fast, fix it once, prove it.

**Level:** the first argument (`low`, `medium`, `high`, `ultra` or `auto`), else the session's hyperspeed level, else `auto` using the rules in the `hyperspeed` skill. Start the reply with `Hyperspeed debug <level>`.

1. **Process:** invoke `superpowers:systematic-debugging` and follow its phases. It owns the process. The steps below say how hyperspeed feeds it.
2. **Locate:** if `graphify-out/graph.json` exists, trace the failing path with `graphify path "<symptom>" "<suspect>"` or `graphify query "<question>" --dfs` before opening files. With no graph, grep. At high or ultra with no graph, build one only if graphify's "When a graph is worth building" rule says so.
3. **Fix:** invoke `ponytail:ponytail` at the level's size (`lite` for low, `full` for medium and high, `ultra` for ultra). Grep every caller of the function you touch, then fix the root cause once in the shared code.
4. **Regression test:** invoke `superpowers:test-driven-development`. Write a test that fails for the bug's reason, then make it pass. The one exception: a typo or config-value fix with no logic in it needs no test.
5. **Prove it:** invoke `superpowers:verification-before-completion`. Run the failing case and the test suite, and show the output.
6. **At high and ultra:** invoke `hyperspeed-review` on the fix at the same level.

End with ponytail's closing: what was skipped or not checked, and any risk.
