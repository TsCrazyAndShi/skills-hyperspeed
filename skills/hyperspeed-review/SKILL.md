---
name: hyperspeed-review
description: Use when the user types /hyperspeed-review, or asks to review a diff, commit, branch or PR while hyperspeed mode is on.
---

# /hyperspeed-review

Review a change for correctness, safety and size, with the graph showing what the change reaches.

**Level:** the first argument (`low`, `medium`, `high`, `ultra` or `auto`), else the session's hyperspeed level, else `auto` using the rules in the `hyperspeed` skill. Start the reply with `Hyperspeed review <level>`.

| Step | low | medium | high | ultra |
|---|---|---|---|---|
| 1. Blast radius | none | if `graphify-out/graph.json` exists, `graphify query` the callers and dependents of each changed symbol | same, after `/graphify . --update` | same as high |
| 2. Size and quality | `ponytail:ponytail-review` | same | same | same |
| 3. Correctness | none | none | `code-review` with `high` | `code-review` with `xhigh`, then `security-review` |

- Never run `code-review` with `ultra` or `max`. Those are billed multi-agent reviews that only the user starts.
- Report one merged list: duplicates removed, most severe first, each finding in one plain sentence with `file:line`.
- When the user asks to apply findings, invoke `superpowers:receiving-code-review` (check each finding before changing code), then `superpowers:verification-before-completion`.

End with ponytail's closing: what was skipped or not checked, and any risk.
