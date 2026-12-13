---
name: hyperspeed-review
description: Use when the user types /hyperspeed-review, or asks to review a diff, commit, branch or PR while hyperspeed mode is on.
---

# /hyperspeed-review

Read `../hyperspeed/SKILL.md`, relative to this skill's base directory, and review with its rules. Do not load other skills.

1. Pick the level by §1. Start the reply with `Hyperspeed review <level>`.
2. **Blast radius:** if `graphify-out/graph.json` exists, run `graphify affected "<symbol>"` for each changed function or class. Read the callers it lists, not only the diff.
3. **Size:** flag every line the change did not need, judged by §3's ladder.
4. **Correctness and safety:** check the diff against §7's list.
5. **At ultra:** also run the agent's built-in code review and security review if it has them. In Claude Code that is `code-review` with `xhigh`, then `security-review`. Never run `code-review` with `ultra` or `max`: those are billed reviews only the user starts.

Report one list, most severe first, duplicates removed. Each finding is one plain sentence with `file:line`. When the user asks to apply the findings, check each one against the code before changing anything, then verify by §8.

Close as §9 says.
