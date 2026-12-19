# hyperspeed

One `/hyperspeed` mode for coding agents that runs four plugins together:

- **Read less** with graphify: find code through a knowledge graph, not by sweeping folders.
- **Write less** with ponytail: the smallest change that fully solves the task.
- **Redo less** with superpowers and playwright-skill: root cause before fix, test before claim, evidence before "done".

Levels, lightest first: `casual`, `medium`, `max` and `ultra`, plus `auto`, which picks one from the task's size and risk. Plain `/hyperspeed` runs at `ultra`. See [which plugin skill each level runs](skills/hyperspeed/SKILL.md#2-what-each-level-runs).

| Command | Does |
|---|---|
| `/hyperspeed-mode [level]` | Switch the level for the session without starting a task |
| `/hyperspeed [level]` | Run a coding task at a level, `ultra` when none is given |
| `/hyperspeed-debug [level]` | Find the root cause, fix it once, add a regression test, verify |
| `/hyperspeed-review [level]` | Blast radius from the graph, size and safety checks, built-in review at ultra |
| `/hyperspeed-setup` | Check every dependency, then ask before installing what is missing or out of date |
| `/hyperspeed-help` | Print the levels and commands |

## How fast each level is

Each level loads only the plugin skills it needs:

- **casual** loads none: hyperspeed's own rules, about 2,000 tokens of instructions.
- **medium** adds ponytail, plus superpowers' debugging for bugs.
- **max** adds superpowers' brainstorming, planning, test-first and review skills, the graphify command line and playwright-skill for UI changes.
- **ultra** (the default) runs everything, including the full graphify skill, git worktrees and subagents. It can load up to about 40,000 tokens of instructions before work starts. That is the price of full power: pick `/hyperspeed casual` or `medium` for small jobs.

Every plugin step has a fallback rule in hyperspeed itself, so a level still works when a plugin is missing.

## Dependencies

- **graphify** (`graphifyy` on PyPI) gives hyperspeed the code graph. Building and refreshing a code-only graph runs locally with no API key.
- **ponytail** sizes every change.
- **superpowers** runs brainstorming, planning, debugging, test-first development, review and verification.
- **playwright-skill** checks UI changes in a real browser at max and ultra. Its setup needs Node.js 20+ and downloads Chromium once.

## Install

Pick one way per agent. Doing both in Claude Code lists every hyperspeed skill twice.

**Any agent that reads skill folders** (Claude Code, Codex, Gemini CLI, Copilot CLI, Cline, and others). Needs Python 3 and git, and Node.js 20+ for playwright-skill.

- Windows: double-click `install.cmd`. It finds Python on PATH, or in the usual install folders when it isn't on PATH.
- macOS and Linux: `python3 install.py`

It checks each dependency first:

- **Missing:** installed. Skills go into `~/.claude/skills` and `~/.agents/skills`, playwright-skill gets its setup, and graphify comes from uv, pipx or pip.
- **Installed:** checked for updates (new commits on GitHub, or a newer graphify on PyPI), and you are asked before each one is installed.
- **Installed by another tool**, such as a Claude Code plugin or `npx skills`: left alone, because that tool updates it.

It replaces only what it installed, so a skill you made yourself with the same name is kept. Edit the skills here, not in the installed copies.

- `python install.py --check` only reports what is missing or has an update, and changes nothing.
- `python install.py --yes` installs every update without asking.
- `/hyperspeed-setup` does the same check from inside your agent and asks you there. It finds this folder through `~/.hyperspeed/source`, which the installer writes.

**Claude Code plugin:**

```
/plugin marketplace add TsCrazyAndShi/skills-hyperspeed
/plugin install hyperspeed@hyperspeed
```

The hyperspeed plugin declares superpowers, ponytail, graphify and playwright-skill as dependencies, so Claude Code installs all four with it. Hyperspeed also calls the graphify command, so install that too: `uv tool install graphifyy` or `pip install graphifyy`. Before pushing to GitHub, give the local folder path in place of `TsCrazyAndShi/skills-hyperspeed`.

**Test the installer:** `python tests/test_install.py` (offline, uses a temporary home folder). On Windows, `python tests/test_install_cmd.py` checks that `install.cmd` finds Python.

## Credits

Ideas distilled from [ponytail](https://github.com/DietrichGebert/ponytail) and [superpowers](https://github.com/obra/superpowers), both MIT. Graph commands from [graphify](https://github.com/Graphify-Labs/graphify) (Apache-2.0). Browser checks through [playwright-skill](https://github.com/lackeyjb/playwright-skill) (MIT).
