---
name: hyperspeed
description: Use when the user types /hyperspeed (optionally with auto, casual, medium, max or ultra) or asks for "hyperspeed mode" on a coding task such as building a feature, fixing a bug, refactoring, or working in an unfamiliar codebase.
---

# /hyperspeed

One mode, three habits:

- **Read less:** find code through the graph or one targeted search, never by sweeping folders.
- **Write less:** the smallest change that fully solves the task.
- **Redo less:** root cause before fix, test before claim, evidence before "done".

This file is self-contained. While hyperspeed is on, its rules replace the ponytail, superpowers and graphify skills: do not load them, because loading them costs tens of thousands of tokens before any work starts. A skill the user names by hand still runs. The one skill hyperspeed loads itself is `playwright-skill`, for browser checks (§8), because it brings a browser, not more rules.

## 1. Level

The first word of the arguments is the level: `auto`, `casual`, `medium`, `max` or `ultra`. With no level, use `auto`. The level holds for the session until the user names another (`/hyperspeed-mode <level>` switches it) or says "stop hyperspeed".

`auto` takes the first row that matches:

| If the task... | Level |
|---|---|
| touches auth, secrets, payments, data deletion or migration, or creates a new app or project | ultra |
| adds or changes behavior across several files, or is a bug with an unknown cause | max |
| stays in one file or one known place: a small feature, a located bug, a refactor | medium |
| is a typo, rename, config value, one-liner or question | casual |

Start the reply with `Hyperspeed <level>`, plus `(auto: <the row that matched>)` when auto chose it.

## 2. What each level runs

| | casual | medium | max | ultra |
|---|---|---|---|---|
| Scope (§3) | smallest complete change | same | same | same, after pushing back on any part the need does not justify |
| Find (§4) | one targeted search | graph if it exists, else search | `graphify update .`, then graph | build the graph if missing, then graph |
| Clarify (§5) | none | none | blocking questions, one message | same, plus 2 or 3 approaches with a recommendation |
| Plan (§5) | none | none | todo list of the scope | same |
| Test (§6) | new non-trivial logic gets one test | same | failing test first | same |
| Review (§7) | none | none | self-review the diff | same, plus the agent's built-in code and security review if it has them |
| Verify (§8) | the check that proves it | same | full test suite, plus a browser check for UI changes | same |

A bug at any level follows §6 first. Subagents only when the user chose `ultra` by name, and only for tasks that share no files. When auto picks ultra, run everything inline.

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

- **Refresh** at max and ultra: `graphify update .` (code only, no LLM, seconds).
- **Build** at ultra when there is no graph: `graphify extract . --code-only` (local, no API key).
- **No graph, or graphify not installed:** one targeted grep or glob, then Read only the hits.
- The graph says where; the file says what. Read a file before editing it, because the graph can be stale.

## 5. Clarify and plan (max, ultra)

- Ask every question whose answer changes what gets built, all in one message, each with a recommended default. Do not ask what the code or its conventions already answer.
- At ultra, before planning: push back on any part of the request the need does not justify, then offer 2 or 3 approaches with one recommended, and wait for the pick.
- The plan is a todo list of the scope from §3, in the order the changes must happen. No plan documents.

## 6. Redo less

**Bug, test failure or unexpected behavior, at every level:**

1. Reproduce it and read the whole error, stack trace included.
2. Trace the bad value back to where it starts (`graphify path` or `affected`, or search). Grep every caller, then fix the root cause once in the shared code.
3. One hypothesis at a time, tested with the smallest experiment. No fix without a confirmed cause.
4. After three failed fixes, stop and question the design with the user.

**Tests:**

- At max and ultra: write the test, run it, watch it fail for the expected reason, then write the code that makes it pass.
- At casual and medium: new non-trivial logic (a branch, loop, parser, money or security) leaves one small test.
- A bug fix leaves a regression test that failed before the fix.

## 7. Self-review (max, ultra)

Read your own diff once before calling it done:

- Every place in the scope list changed.
- No line the task did not need.
- Edge cases: empty, null, huge, concurrent, wrong type at a boundary.
- Errors handled where data could be lost. No secret, injection or unchecked input at a trust boundary.
- A test covers each new branch.

## 8. Verify (every level)

Never say done, fixed or passing until you have run the command that proves it in this turn and read its output. Show the command and its result line. If it could not run, say so.

**Browser check:** at max and ultra, a change to a web page or UI is proven in a real browser. Load `playwright-skill`, open the changed page, exercise the change, and read the console for errors. Take a screenshot when the change is visual. At casual and medium, do this only when the user asks. If playwright-skill is not installed, say so and verify another way.

## 9. Other commands and the closing

| Task | Use |
|---|---|
| Switch the level without starting a task | `hyperspeed-mode` |
| Bug, test failure, crash | `hyperspeed-debug` |
| Review a diff, commit, branch or PR | `hyperspeed-review` |
| Levels and commands | `hyperspeed-help` |

End every reply with one or two lines: what was skipped or not checked, and any risk the user must know.
