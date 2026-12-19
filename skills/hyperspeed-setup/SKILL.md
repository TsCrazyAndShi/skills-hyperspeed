---
name: hyperspeed-setup
description: Use when the user types /hyperspeed-setup, or asks to set up hyperspeed, check its dependencies, or update hyperspeed or its plugins.
---

# /hyperspeed-setup

1. Read the folder path in `~/.hyperspeed/source`; the installer writes it. If that file is missing, hyperspeed came from a Claude Code plugin or by hand: say that plugins update through `/plugin`, and that running `install.py` from a clone of https://github.com/TsCrazyAndShi/skills-hyperspeed sets up everything else. Then stop.
2. Run `install.py --check` from that folder with Python 3 (`python3`, `python` or `py -3`). Show its status lines. It changes nothing.
3. If nothing is missing and no update is available, say so and stop.
4. Otherwise ask the user one question, with your agent's question tool if it has one: install everything missing and every update now? Name each item.
5. On yes, run `install.py --yes` from that folder and show the result. On no, change nothing.
6. Say that a new agent session loads the updated skills.
