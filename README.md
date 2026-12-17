# hyperspeed

One self-contained `/hyperspeed` mode for coding agents:

- **Read less:** find code through a knowledge graph or one targeted search.
- **Write less:** the smallest change that fully solves the task.
- **Redo less:** root cause before fix, test before claim, evidence before "done".

Levels, lightest first: `casual`, `medium`, `max` and `ultra`, plus `auto` (the default), which picks one from the task's size and risk. See [the level table](skills/hyperspeed/SKILL.md#2-what-each-level-runs).

| Command | Does |
|---|---|
| `/hyperspeed-mode [level]` | Switch the level for the session without starting a task |
| `/hyperspeed [level]` | Run a coding task at a level |
| `/hyperspeed-debug [level]` | Find the root cause, fix it once, add a regression test, verify |
| `/hyperspeed-review [level]` | Blast radius from the graph, size and safety checks, built-in review at ultra |
| `/hyperspeed-help` | Print the levels and commands |

## Why it is faster

It does the job of ponytail, superpowers and graphify used together, in one file the agent loads once. Stacked, those skills load about 27,000 tokens of instructions at max level and about 37,000 at ultra before any work starts. Hyperspeed loads under 2,000. It talks to graphify through its command line instead of its 13,000-token skill, asks all blocking questions in one message, keeps the plan as a todo list instead of separate documents, and loads playwright-skill only when a UI change needs a browser check.

## Dependencies

The installer downloads all four:

- **graphify** (`graphifyy` on PyPI) gives hyperspeed the code graph. Building and refreshing a code-only graph runs locally with no API key.
- **playwright-skill** checks UI changes in a real browser at max and ultra. Its setup needs Node.js 20+ and downloads Chromium once.
- **superpowers** and **ponytail** add their own commands, such as `/brainstorming` and `/ponytail-audit`, for when you want them on their own.

While `/hyperspeed` is on it does not load superpowers, ponytail or the graphify skill: its own rules replace them, which is what keeps it fast. Without graphify it falls back to a targeted search. Without playwright-skill it verifies UI changes another way.

## Install

Pick one way per agent. Doing both in Claude Code lists every hyperspeed skill twice.

**Any agent that reads skill folders** (Claude Code, Codex, Gemini CLI, Copilot CLI, Cline, and others). Needs Python 3 and git, and Node.js 20+ for playwright-skill.

- Windows: double-click `install.cmd`. It finds Python on PATH, or in the usual install folders when it isn't on PATH.
- macOS and Linux: `python3 install.py`

It copies the hyperspeed skills, superpowers, ponytail and playwright-skill into `~/.claude/skills` and `~/.agents/skills`, runs playwright-skill's setup, and installs graphify with uv, pipx or pip. Run it again to update. It replaces only what it installed: a skill you made yourself with the same name is kept, a link another tool made (such as `npx skills`) is left alone, and a dependency that Claude Code already has as a plugin is not copied there twice. Edit the skills here, not in the installed copies.

**Claude Code plugins:**

```
/plugin marketplace add TsCrazyAndShi/skills-hyperspeed
/plugin install hyperspeed@hyperspeed
/plugin install superpowers@hyperspeed
/plugin install ponytail@hyperspeed
/plugin install graphify@hyperspeed
/plugin install playwright-skill@hyperspeed
```

Hyperspeed also calls the graphify command, so install it too: `uv tool install graphifyy` or `pip install graphifyy`. Before pushing to GitHub, give the local folder path in place of `TsCrazyAndShi/skills-hyperspeed`.

**Test the installer:** `python tests/test_install.py` (offline, uses a temporary home folder). On Windows, `python tests/test_install_cmd.py` checks that `install.cmd` finds Python.

## Credits

Ideas distilled from [ponytail](https://github.com/DietrichGebert/ponytail) and [superpowers](https://github.com/obra/superpowers), both MIT. Graph commands from [graphify](https://github.com/Graphify-Labs/graphify) (Apache-2.0). Browser checks through [playwright-skill](https://github.com/lackeyjb/playwright-skill) (MIT).
