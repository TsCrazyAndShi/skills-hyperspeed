---
name: hyperspeed-debug
description: Use when the user types /hyperspeed-debug, or hits a bug, test failure, crash or unexpected behavior while hyperspeed mode is on.
---

# /hyperspeed-debug

Read `../hyperspeed/SKILL.md`, relative to this skill's base directory, and work the bug with it.

1. Pick the level by §1: the first argument, else the session's level, else `ultra`. Start the reply with `Hyperspeed debug <level>`.
2. Find the failing path with the Find row of §2.
3. Run the Debug, Size, Test, Review, UI check and Finish rows of §2 at that level, in that order, invoking the skills they name.
4. The fix leaves a regression test that failed before it (§6). Prove the fix by running the failing case and the test suite, and show the output (§8).
5. Close as §9 says.
