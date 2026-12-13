#!/usr/bin/env python3
"""Install hyperspeed and its dependencies (graphify, superpowers, ponytail) into the skill
folders of Claude Code (~/.claude/skills) and other agents (~/.agents/skills).

Safe to rerun: it updates what it installed and never overwrites a skill it did not install."""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = Path.home()
CLAUDE = HOME / ".claude" / "skills"
AGENTS = HOME / ".agents" / "skills"
CACHE = HOME / ".hyperspeed" / "deps"
MARK = ".installed-by-hyperspeed"
# name: (git url, one of its skills, used to spot it already installed as a Claude Code plugin)
DEPS = {
    "superpowers": ("https://github.com/obra/superpowers.git", "brainstorming"),
    "ponytail": ("https://github.com/DietrichGebert/ponytail.git", "ponytail"),
}


def run(*cmd):
    print("  $", " ".join(cmd))
    return subprocess.run(cmd).returncode == 0


def skills_in(repo):
    return [d for d in sorted((repo / "skills").iterdir()) if (d / "SKILL.md").is_file()]


def copy_skill(src, dest, own):
    target = dest / src.name
    if target.exists():
        if not own and not (target / MARK).exists():
            print(f"  kept {target} (not installed by hyperspeed)")
            return
        shutil.rmtree(target)
    shutil.copytree(src, target, ignore=shutil.ignore_patterns(".git"))
    if not own:
        (target / MARK).touch()
    print(f"  installed {src.name} to {dest}")


def claude_plugin_has(skill):
    # A Claude Code plugin already provides it: a second copy would list every skill twice.
    found = (HOME / ".claude" / "plugins").glob(f"**/skills/{skill}/SKILL.md")
    return any("marketplaces" not in p.parts for p in found)


def install_graphify():
    if not shutil.which("graphify"):
        if shutil.which("uv"):
            run(shutil.which("uv"), "tool", "install", "graphifyy")
        elif shutil.which("pipx"):
            run(shutil.which("pipx"), "install", "graphifyy")
        else:
            run(sys.executable, "-m", "pip", "install", "graphifyy")
    graphify = shutil.which("graphify")
    if not graphify:
        print("  WARNING: graphify is not on PATH. Hyperspeed uses plain search until it is.")
        return
    for platform, dest in (("claude", CLAUDE), ("agents", AGENTS)):
        if not (dest / "graphify" / "SKILL.md").exists():
            run(graphify, "install", "--platform", platform)


def install_deps():
    git = shutil.which("git")
    if not git:
        print("  WARNING: git not found, skipped superpowers and ponytail.")
        return
    CACHE.mkdir(parents=True, exist_ok=True)
    for name, (url, probe) in DEPS.items():
        repo = CACHE / name
        if (repo / ".git").is_dir():
            ok = run(git, "-C", str(repo), "pull", "--ff-only", "-q")
        else:
            ok = run(git, "clone", "--depth", "1", "-q", url, str(repo))
        if not ok:
            print(f"  WARNING: could not download {name}, skipped.")
            continue
        dests = [CLAUDE, AGENTS]
        if claude_plugin_has(probe):
            dests = [AGENTS]
            print(f"  {name} is already a Claude Code plugin, so it is not copied to {CLAUDE}")
        for skill in skills_in(repo):
            for dest in dests:
                copy_skill(skill, dest, own=False)


def main():
    for dest in (CLAUDE, AGENTS):
        dest.mkdir(parents=True, exist_ok=True)
    print("hyperspeed")
    for skill in skills_in(HERE):
        for dest in (CLAUDE, AGENTS):
            copy_skill(skill, dest, own=True)
    print("graphify")
    install_graphify()
    print("superpowers and ponytail")
    install_deps()
    print("Done. Start a new agent session to load the skills.")


if __name__ == "__main__":
    main()
