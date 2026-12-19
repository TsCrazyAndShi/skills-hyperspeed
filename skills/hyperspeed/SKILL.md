---
name: hyperspeed
description: Use when the user types /hyperspeed (optionally with auto, casual, medium, max or ultra) or asks for "hyperspeed mode" on a coding task such as building a feature, fixing a bug, refactoring, or working in an unfamiliar codebase.
---

# /hyperspeed

One mode, three habits, run through the installed plugins:

- **Read less** with graphify: find code through the graph, not by sweeping folders.
- **Write less** with ponytail: the smallest change that fully solves the task.
- **Redo less** with superpowers and playwright-skill: root cause before fix, test before claim, evidence before "done".

Section 2 names the plugin skill each level runs. Invoke it with your agent's skill tool (the Skill tool in Claude Code) and follow it. Never work from memory of what it says. A name can carry a plugin prefix (`superpowers:brainstorming`, `ponytail:ponytail`, `graphify:graphify`): use the form your skill list shows. If a skill is not installed, say so once, then follow the section of this file named next to it. Sections 3 to 8 are also the whole rule set for the steps that load no plugin.

## 1. Level

The first word of the arguments is the level: `auto`, `casual`, `medium`, `max` or `ultra`. With no level, use `ultra`. The level holds for the session until the user names another (`/hyperspeed-mode <level>` switches it) or says "stop hyperspeed".

`auto` takes the first row that matches:

| If the task... | Level |
|---|---|
| touches auth, secrets, payments, data deletion or migration, or creates a new app or project | ultra |
| adds or changes behavior across several files, or is a bug with an unknown cause | max |
| stays in one file or one known place: a small feature, a located bug, a refactor | medium |
| is a typo, rename, config value, one-liner or question | casual |

Start the reply with `Hyperspeed <level>`, plus `(auto: <the row that matched>)` when auto chose it.

## 2. What each level runs

Run the rows top to bottom. Each cell names the skill to invoke, with the fallback section in brackets. "Own rules" means follow that section and load nothing.

| | casual | medium | max | ultra (default) |
|---|---|---|---|---|
| Size | own rules (§3) | `ponytail:ponytail` with `full` (§3) | same as medium | `ponytail:ponytail` with `ultra` (§3) |
| Find | own rules (§4) | own rules (§4) | `graphify update .`, then the commands in §4 | `graphify` skill: `/graphify . --update` if the graph exists, else `/graphify .`, then query it (§4) |
| Clarify and plan | none | none | new behavior: `superpowers:brainstorming`, then `superpowers:writing-plans` (§5) | same, plus `superpowers:using-git-worktrees` |
| Debug | own rules (§6) | `superpowers:systematic-debugging` (§6) | same as medium | same as medium |
| Test | own rules (§6) | own rules (§6) | `superpowers:test-driven-development` (§6) | same as max |
| Build | inline | inline | inline | `superpowers:subagent-driven-development` for plans with independent tasks (inline) |
| Review | none | none | `superpowers:requesting-code-review` (§7) | same, plus the built-in reviews in §7 |
| UI check | none | none | `playwright-skill` (§8) | same as max |
| Finish | own rules (§8) | `superpowers:verification-before-completion` (§8) | same as medium | same, then `superpowers:finishing-a-development-branch` |

- Debug runs only for a bug, test failure or unexpected behavior. UI check runs only for a change to a web page or UI.
- When auto picks ultra, build inline: subagents only when the user chose ultra, by name or as the default.

**When the skills disagree:**

- This table decides which skills run, not "invoke any skill with a 1% chance". A skill the user names by hand always runs.
- Superpowers decides whether a step happens; ponytail decides its size. Each spec, plan, test and diff is the shortest one that still covers every place the change must reach. In brainstorming, ask only questions whose answer changes what gets built.
- At ultra, ponytail's pushback goes inside brainstorming, before the design is approved.
- The graph says where; the file says what. Read a file before editing it.
- Tests are never cut.

## 3. Write less

Before writing, list every place the change must reach: callers, tests, fixtures, config, exports, docs. That list is the scope. Extra features are not.

Take the first option that fully works:

1. Not needed: skip it and name it in one line.
2. Already in the codebase: reuse it the way the code around it does.
3. Standard library or platform feature.
4. A dependency already installed. Never add one for a few lines.
5. One line a reader gets at a glance.
6. Otherwise the minimum code that works.

- No abstraction, option, config or "for later" code nobody asked for. Deletion beats addition. Keep the codebase's structure and conventions.
- Comment only the why. A known limit gets `shortcut: <the limit>, <when to upgrade>`.
- **Never cut:** validation at trust boundaries, error handling that prevents data loss, security, accessibility, anything the user asked for.

## 4. Read less

If `graphify-out/graph.json` exists, ask the graph before opening files:

| Question | Command |
|---|---|
| What is X connected to? | `graphify query "<question>" --budget 1500` |
| How does A reach B? | `graphify path "A" "B"` |
| What is X? | `graphify explain "X"` |
| What breaks if X changes? | `graphify affected "X"` |

Exit code 3 means the name is ambiguous: pick from the listed candidates. Exit code 4 means no match: fall back to search.

- **Build** without the graphify skill: `graphify extract . --code-only` (local, no API key). **Refresh:** `graphify update .` (code only, seconds).
- **No graph, or graphify not installed:** one targeted grep or glob, then Read only the hits.

## 5. Clarify and plan

- Ask every question whose answer changes what gets built, all in one message, each with a recommended default. Do not ask what the code or its conventions already answer.
- At ultra, before planning: push back on any part of the request the need does not justify, then offer 2 or 3 approaches with one recommended, and wait for the pick.
- The plan is a todo list of the scope from §3, in the order the changes must happen.

## 6. Redo less

**Bug, test failure or unexpected behavior:**

1. Reproduce it and read the whole error, stack trace included.
2. Trace the bad value back to where it starts (`graphify path` or `affected`, or search). Grep every caller, then fix the root cause once in the shared code.
3. One hypothesis at a time, tested with the smallest experiment. No fix without a confirmed cause.
4. After three failed fixes, stop and question the design with the user.

**Tests:**

- At max and ultra: write the test, run it, watch it fail for the expected reason, then write the code that makes it pass.
- At casual and medium: new non-trivial logic (a branch, loop, parser, money or security) leaves one small test.
- A bug fix leaves a regression test that failed before the fix.

## 7. Self-review

Read your own diff once before calling it done:

- Every place in the scope list changed.
- No line the task did not need.
- Edge cases: empty, null, huge, concurrent, wrong type at a boundary.
- Errors handled where data could be lost. No secret, injection or unchecked input at a trust boundary.
- A test covers each new branch.

**Built-in reviews at ultra:** if the agent has them, also run its own code and security review. In Claude Code that is `code-review` with `xhigh`, then `security-review`. Never run `code-review` with `ultra` or `max`: those are billed reviews only the user starts.

## 8. Verify (every level)

Never say done, fixed or passing until you have run the command that proves it in this turn and read its output. Show the command and its result line. If it could not run, say so.

**Browser check** for a change to a web page or UI: open the changed page, exercise the change, and read the console for errors. Take a screenshot when the change is visual. Without playwright-skill, say so and verify another way.

## 9. Other commands and the closing

| Task | Use |
|---|---|
| Switch the level without starting a task | `hyperspeed-mode` |
| Install, check or update hyperspeed and its plugins | `hyperspeed-setup` |
| Bug, test failure, crash | `hyperspeed-debug` |
| Review a diff, commit, branch or PR | `hyperspeed-review` |
| Levels and commands | `hyperspeed-help` |

End every reply with one or two lines: what was skipped or not checked, and any risk the user must know.
