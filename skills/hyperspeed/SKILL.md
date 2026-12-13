---
name: hyperspeed
description: Use when the user types /hyperspeed (optionally with low, medium, high, ultra or auto) or asks for "hyperspeed mode" on a coding task such as building a feature, fixing a bug, refactoring, or working in an unfamiliar codebase.
---

# /hyperspeed

Speed from three installed skills working together:

- **graphify** reads less: answer "where is X", "what calls Y" and "how does X reach Y" from the knowledge graph, not by sweeping files.
- **ponytail** writes less: the smallest complete change.
- **superpowers** redoes less: the right process (debug, plan, test, verify), so nothing ships twice.

This skill does not restate them. It says which to invoke, at what level, in what order. Invoke each one with your agent's skill tool (the Skill tool in Claude Code) when the table says so. Never work from memory of what it says.

**Skill names:** a name can carry a plugin prefix (`ponytail:ponytail`, `hyperspeed:hyperspeed-review`). Use the form your skill list shows. If a skill in the table is not installed, say so once, then do that step by its intent: for graphify, grep and Read; for ponytail, the smallest complete change; for superpowers, find the root cause before fixing, write the test first, and show the verification output.

## 1. Pick the level

The first word of the arguments is the level: `low`, `medium`, `high`, `ultra` or `auto`. With no level, use `auto`. The level holds for the session until the user names another or says "stop hyperspeed".

`auto` takes the first row that matches:

| If the task... | Level |
|---|---|
| touches auth, secrets, payments, data deletion or migration, or creates a new app or project | ultra |
| adds or changes behavior across several files, or is a bug with an unknown cause | high |
| stays in one file or one known place: a small feature, a located bug, a refactor | medium |
| is a typo, rename, config value, one-liner or question | low |

Start the reply with `Hyperspeed <level>`, plus `(auto: <the row that matched>)` when auto chose it.

## 2. Run the level

| Step | low | medium | high | ultra |
|---|---|---|---|---|
| 1. Size | `ponytail:ponytail` with `lite` | `ponytail:ponytail` with `full` | `ponytail:ponytail` with `full` | `ponytail:ponytail` with `ultra` |
| 2. Map | `graphify query` only if `graphify-out/graph.json` exists, else grep and Read | same as low | graph exists: `/graphify . --update`, then query. No graph: build only if graphify's "When a graph is worth building" rule says so | build with `/graphify . --mode deep`, or `--update` if it exists, then query |
| 3. Process | none | bug: `superpowers:systematic-debugging` | new behavior: `superpowers:brainstorming`, then `superpowers:writing-plans`. Bug: `superpowers:systematic-debugging`. Then `superpowers:test-driven-development` | everything in high, plus `superpowers:using-git-worktrees`, plus `superpowers:subagent-driven-development` for plans with independent tasks |
| 4. Review | none | none | `hyperspeed-review` with `high` | `hyperspeed-review` with `ultra` |
| 5. Finish | `superpowers:verification-before-completion` | same | same | same, then `superpowers:finishing-a-development-branch` |

## 3. Where the three disagree

- **The table decides which skills run, not "invoke any skill with a 1% chance".** /hyperspeed is the user's instruction, and user instructions outrank skills (using-superpowers says so itself). At low, do not brainstorm or plan. A skill the user names by hand always runs.
- **Superpowers decides whether a step happens; ponytail decides its size.** Each spec, plan, test and diff is the shortest one that still covers every place the change must reach. In brainstorming, ask only questions whose answer changes what gets built.
- **At ultra, ponytail's pushback goes inside brainstorming.** Challenge any part of the request the need does not justify before the design is approved, not after the code exists.
- **The graph says where; the files say what.** Use graph results to choose files, then Read those files before editing, because the graph can be stale.
- **Subagents only when the user typed `ultra`.** When auto picks ultra, run every step inline. Spawning agents is expensive, and the typed word is the user's request for it.
- **Tests are never cut.** At high and ultra the failing test comes first. At low and medium, new non-trivial logic still leaves one small test.
- **Never cut, at any level:** validation at trust boundaries, error handling that prevents data loss, security, accessibility, anything the user asked for.

## 4. Route other tasks

| Task | Invoke |
|---|---|
| Bug, test failure, crash, unexpected behavior | `hyperspeed-debug` |
| Review a diff, commit, branch or PR | `hyperspeed-review` |
| "How does X work", "what calls Y" | `graphify` query (build only by graphify's own rule) |
| Whole-repo audit, find bloat | `ponytail:ponytail-audit` |
| List deferred shortcuts | `ponytail:ponytail-debt` |
| Clean up code just written | `simplify` |
| Create or edit a skill | `superpowers:writing-skills` |
| 2+ independent tasks, user typed `ultra` | `superpowers:dispatching-parallel-agents` |
| Levels and commands | `hyperspeed-help` |

## 5. End every reply

End with ponytail's closing: one or two lines on what was skipped or not checked, and any risk the user must know.
