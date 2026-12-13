---
name: hyperspeed-debug
description: Use when the user types /hyperspeed-debug, or hits a bug, test failure, crash or unexpected behavior while hyperspeed mode is on.
---

# /hyperspeed-debug

Read `../hyperspeed/SKILL.md`, relative to this skill's base directory, and work the bug with its rules. Do not load other skills.

1. Pick the level by §1 (first argument, else the session's level, else auto). Start the reply with `Hyperspeed debug <level>`.
2. Find the failing path with §4.
3. Find and fix the root cause with §6, and leave the regression test it requires.
4. At high and ultra, self-review the fix with §7.
5. Prove it with §8: run the failing case and the test suite, and show the output.
6. Close as §9 says.
