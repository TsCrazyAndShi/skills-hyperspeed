# hyperspeed

One `/hyperspeed` mode that fuses three skills:

- **graphify** reads less: answers "where" and "what calls" from a knowledge graph.
- **ponytail** writes less: the smallest complete change.
- **superpowers** redoes less: debug, plan, test and verify before claiming done.

Levels: `low`, `medium`, `high`, `ultra` and `auto` (the default). See [the level table](skills/hyperspeed/SKILL.md#2-run-the-level).

| Command | Does |
|---|---|
| `/hyperspeed [level]` | Run a coding task at a level |
| `/hyperspeed-debug [level]` | Find the root cause, fix it once, add a regression test, verify |
| `/hyperspeed-review [level]` | Graph blast radius, ponytail-review, plus code-review at high and ultra |
| `/hyperspeed-help` | Print the levels and commands |

## Requires

Install these first. Hyperspeed calls them, and does a step by hand when one is missing.

- graphify: `pip install graphifyy`, then `graphify install`
- ponytail: https://github.com/DietrichGebert/ponytail
- superpowers: https://github.com/obra/superpowers

## Install

Pick one way per agent. Doing two in Claude Code lists every skill twice.

**Claude Code plugin** (like ponytail):

```
/plugin marketplace add TsCrazyAndShi/skills-hyperspeed
/plugin install hyperspeed@hyperspeed
```

Before pushing to GitHub, give the local folder path in place of `TsCrazyAndShi/skills-hyperspeed`.

**Any agent that reads skill folders** (Claude Code, Codex, Gemini CLI, Copilot CLI, Cline, and others):

- Windows: double-click `install.cmd`
- macOS and Linux: `sh install.sh`

Both copy `skills/*` into `~/.claude/skills` and `~/.agents/skills`. Run again after every edit. They overwrite the installed copies, so edit here, not there.
