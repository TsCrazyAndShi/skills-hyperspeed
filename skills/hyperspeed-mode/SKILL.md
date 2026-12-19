---
name: hyperspeed-mode
description: Use when the user types /hyperspeed-mode, with or without auto, casual, medium, max or ultra, to switch hyperspeed on at a level without starting a task.
---

# /hyperspeed-mode

1. If there is an argument and it is not `auto`, `casual`, `medium`, `max` or `ultra`, reply with those five names and change nothing.
2. Otherwise read `../hyperspeed/SKILL.md`, relative to this skill's base directory. From now on, run every coding task in this session by its rules at this level. With no argument, the level is `ultra`.
3. Reply with one line and nothing else: `Hyperspeed <level> on.` Start no other work.
