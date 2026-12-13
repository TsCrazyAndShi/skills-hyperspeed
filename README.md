# hyperspeed

One self-contained `/hyperspeed` mode for coding agents:

- **Read less:** find code through a knowledge graph or one targeted search.
- **Write less:** the smallest change that fully solves the task.
- **Redo less:** root cause before fix, test before claim, evidence before "done".

Levels: `low`, `medium`, `high`, `ultra` and `auto` (the default). See [the level table](skills/hyperspeed/SKILL.md#2-what-each-level-runs).

| Command | Does |
|---|---|
| `/hyperspeed [level]` | Run a coding task at a level |
| `/hyperspeed-debug [level]` | Find the root cause, fix it once, add a regression test, verify |
| `/hyperspeed-review [level]` | Blast radius from the graph, size and safety checks, built-in review at ultra |
| `/hyperspeed-help` | Print the levels and commands |

## Why it is faster

It does the job of ponytail, superpowers and graphify used together, in one file the agent loads once. Stacked, those skills load about 27,000 tokens of instructions at high level and about 37,000 at ultra before any work starts. Hyperspeed loads under 2,000. It talks to graphify through its command line instead of its 13,000-token skill, asks all blocking questions in one message, and keeps the plan as a todo list instead of separate documents.

## Optional

- graphify (`pip install graphifyy`) gives it the code graph. Building and refreshing a code-only graph runs locally with no API key. Without graphify it falls back to a targeted search.

## Install

Pick one way per agent. Doing two in Claude Code lists every skill twice.

**Claude Code plugin:**

```
/plugin marketplace add TsCrazyAndShi/skills-hyperspeed
/plugin install hyperspeed@hyperspeed
```

Before pushing to GitHub, give the local folder path in place of `TsCrazyAndShi/skills-hyperspeed`.

**Any agent that reads skill folders** (Claude Code, Codex, Gemini CLI, Copilot CLI, Cline, and others):

- Windows: double-click `install.cmd`
- macOS and Linux: `sh install.sh`

Both copy `skills/*` into `~/.claude/skills` and `~/.agents/skills`. Run again after every edit. They overwrite the installed copies, so edit here, not there.

## Credits

Ideas distilled from [ponytail](https://github.com/DietrichGebert/ponytail) and [superpowers](https://github.com/obra/superpowers), both MIT. Graph commands from graphify.
