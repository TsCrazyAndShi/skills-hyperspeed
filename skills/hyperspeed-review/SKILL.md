---
name: hyperspeed-review
description: Use when the user types /hyperspeed-review, or asks to review a diff, commit, branch or PR while hyperspeed mode is on.
---

# /hyperspeed-review

Read `../hyperspeed/SKILL.md`, relative to this skill's base directory, and review with it.

1. Pick the level by §1: the first argument, else the session's level, else `ultra`. Start the reply with `Hyperspeed review <level>`.
2. **Blast radius:** if `graphify-out/graph.json` exists, run `graphify affected "<symbol>"` for each changed function or class (at max and ultra, `graphify update .` first). Read the callers it lists, not only the diff.
3. **Size:** from medium up, invoke `ponytail:ponytail-review`. At casual, or without it, flag every line the change did not need by §3's ladder.
4. **Correctness and safety:** check the diff against §7's list. At max, also run `code-review` with `high`. At ultra, run the built-in reviews in §7.
5. **UI:** at max and ultra, check a changed web page or UI in a browser with `playwright-skill` (§8).

Report one list, most severe first, duplicates removed. Each finding is one plain sentence with `file:line`. When the user asks to apply the findings, invoke `superpowers:receiving-code-review` (without it, check each finding against the code before changing anything), then verify by §8.

Close as §9 says.
