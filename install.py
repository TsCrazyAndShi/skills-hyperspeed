#!/usr/bin/env python3
"""Set up hyperspeed and its dependencies (graphify, superpowers, ponytail, playwright-skill) in the
skill folders of Claude Code (~/.claude/skills) and other agents (~/.agents/skills).

A dependency that is missing gets installed. One that is installed gets checked for updates, and you
are asked before each update. Safe to rerun: it never overwrites a skill it did not install.

  python install.py           set up, asking before each update
  python install.py --check   only report what is missing or has an update; change nothing
  python install.py --yes     set up and install every update without asking"""
import argparse
import json
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = Path.home()
CLAUDE = HOME / ".claude" / "skills"
AGENTS = HOME / ".agents" / "skills"
CACHE = HOME / ".hyperspeed" / "deps"
SOURCE = HOME / ".hyperspeed" / "source"  # tells /hyperspeed-setup where this installer is
MARK = ".installed-by-hyperspeed"
# name: (git url, one of its skills to spot it already installed, setup command)
DEPS = {
    "superpowers": ("https://github.com/obra/superpowers.git", "brainstorming", None),
    "ponytail": ("https://github.com/DietrichGebert/ponytail.git", "ponytail", None),
    # Its setup needs Node.js 20+ and downloads Playwright and Chromium.
    "playwright-skill": ("https://github.com/lackeyjb/playwright-skill.git", "playwright-skill", ["npm", "run", "setup"]),
}
ARGS = argparse.Namespace(check=False, yes=False)


def run(*cmd, cwd=None):
    print("  $", " ".join(cmd))
    return subprocess.run(cmd, cwd=cwd).returncode == 0


def output(*cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def ask(question):
    if ARGS.yes:
        return True
    try:
        return input(f"  {question} [y/N] ").strip().lower() in ("y", "yes")
    except EOFError:  # no console to answer from: never update without a yes
        print()
        return False


def skills_in(repo):
    return [d for d in sorted((repo / "skills").iterdir()) if (d / "SKILL.md").is_file()]


def linked(path):
    # A symlink or junction made by another tool (such as `npx skills`): never delete or replace through it.
    return path.resolve() != path.parent.resolve() / path.name


def owner(path):
    if linked(path) or (path.exists() and not (path / MARK).exists()):
        return "other"
    return "ours" if path.exists() else "missing"


def copy_skill(src, dest, own):
    target = dest / src.name
    if (not own and owner(target) == "other") or (own and linked(target)):
        print(f"  kept {target} (not installed by hyperspeed)")
        return False
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(src, target, ignore=shutil.ignore_patterns(".git"))
    if not own:
        (target / MARK).touch()
    print(f"  installed {src.name} to {dest}")
    return True


def set_up(cmd, target):
    tool = shutil.which(cmd[0])
    if not tool:
        print(f"  WARNING: {cmd[0]} not found, so {target.name} is not set up. Install Node.js 20+ and run this again.")
    elif not run(tool, *cmd[1:], cwd=target):
        print(f"  WARNING: setup failed. Run `{' '.join(cmd)}` in {target}.")


def claude_plugin_has(skill):
    # A Claude Code plugin already provides it: a second copy would list every skill twice.
    found = (HOME / ".claude" / "plugins").glob(f"**/skills/{skill}/SKILL.md")
    return any("marketplaces" not in p.parts for p in found)


def behind(repo):
    """New commits upstream of a git checkout, after fetching. None when that cannot be checked."""
    git = shutil.which("git")
    if not git or output(git, "-C", str(repo), "fetch", "-q") is None:
        return None
    count = output(git, "-C", str(repo), "rev-list", "--count", "HEAD..@{u}")
    return int(count) if count else None


def update(repo, name):
    """Report whether the checkout has an update, and pull it if the user agrees. True when it pulled."""
    n = behind(repo)
    if not n:
        print(f"  {name}: {'up to date' if n == 0 else 'could not check for updates'}")
        return False
    print(f"  {name}: update available ({n} new commit{'s' if n > 1 else ''})")
    if ARGS.check or not ask(f"Update {name}?"):
        return False
    return run(shutil.which("git"), "-C", str(repo), "pull", "--ff-only", "-q")


def install_hyperspeed():
    print("hyperspeed")
    update(HERE, "hyperspeed")
    if ARGS.check:
        return
    for skill in skills_in(HERE):
        for dest in (CLAUDE, AGENTS):
            copy_skill(skill, dest, own=True)
    SOURCE.write_text(str(HERE))


def newer(latest, installed):
    # shortcut: compares dotted numbers only (graphifyy's scheme); a pre-release tag counts as 0.
    def key(v):
        return tuple(int(p) if p.isdigit() else 0 for p in v.split("."))
    return key(latest) > key(installed)


def latest_graphify():
    try:
        with urllib.request.urlopen("https://pypi.org/pypi/graphifyy/json", timeout=15) as r:
            return json.load(r)["info"]["version"]
    except (OSError, ValueError, KeyError):
        return None  # offline: skip the update check


def owner_python(exe):
    # The interpreter that owns the graphify command sits next to it (a venv) or one folder up (Windows).
    folder = Path(exe).resolve().parent
    for p in (folder / "python.exe", folder.parent / "python.exe", folder / "python3", folder / "python"):
        if p.is_file():
            return str(p)
    return sys.executable


def graphify_tool(action):
    """Install or upgrade graphify with whichever tool owns it: uv, pipx or pip."""
    uv, pipx = shutil.which("uv"), shutil.which("pipx")
    if uv and (action == "install" or "graphifyy" in (output(uv, "tool", "list") or "")):
        return run(uv, "tool", action, "graphifyy")
    if pipx and (action == "install" or "graphifyy" in (output(pipx, "list", "--short") or "")):
        return run(pipx, action, "graphifyy")
    if action == "install":
        return run(sys.executable, "-m", "pip", "install", "graphifyy")
    return run(owner_python(shutil.which("graphify")), "-m", "pip", "install", "--upgrade", "graphifyy")


def install_graphify():
    print("graphify")
    exe, upgraded = shutil.which("graphify"), False
    if not exe:
        print("  graphify: not installed")
        if ARGS.check:
            return
        graphify_tool("install")
        exe = shutil.which("graphify")
        if not exe:
            print("  WARNING: graphify is not on PATH. Hyperspeed uses plain search until it is.")
            return
    else:
        installed = (output(exe, "--version") or "graphify 0").split()[-1]
        latest = latest_graphify()
        if not latest:
            print(f"  graphify {installed}: could not check for updates")
        elif not newer(latest, installed):
            print(f"  graphify {installed}: up to date")
        else:
            print(f"  graphify: update available ({installed} to {latest})")
            upgraded = not ARGS.check and ask("Update graphify?") and graphify_tool("upgrade")
    if ARGS.check:
        return
    for platform, dest in (("claude", CLAUDE), ("agents", AGENTS)):
        if platform == "claude" and claude_plugin_has("graphify"):
            continue
        if upgraded or not (dest / "graphify" / "SKILL.md").exists():
            run(exe, "install", "--platform", platform)


def install_deps():
    git = shutil.which("git")
    if not git:
        print(f"  WARNING: git not found, skipped {', '.join(DEPS)}.")
        return
    for name, (url, probe, setup) in DEPS.items():
        repo = CACHE / name
        dests = [CLAUDE, AGENTS]
        if claude_plugin_has(probe):
            dests = [AGENTS]
            print(f"  {name}: Claude Code plugin, so it is not copied to {CLAUDE}")
        if all(owner(d / probe) == "other" for d in dests):
            print(f"  {name}: installed by another tool, which keeps it updated")
            continue
        if (repo / ".git").is_dir():
            refresh = update(repo, name)
        else:
            print(f"  {name}: not installed")
            if ARGS.check:
                continue
            CACHE.mkdir(parents=True, exist_ok=True)
            if not run(git, "clone", "--depth", "1", "-q", url, str(repo)):
                print(f"  WARNING: could not download {name}, skipped.")
                continue
            refresh = True
        if ARGS.check:
            continue
        for skill in skills_in(repo):
            for dest in dests:
                target = dest / skill.name
                if (refresh or not target.exists()) and copy_skill(skill, dest, own=False) and setup:
                    set_up(setup, target)


def main(argv=None):
    global ARGS
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="only report what is missing or has an update")
    parser.add_argument("--yes", action="store_true", help="install every update without asking")
    ARGS = parser.parse_args(argv)
    if not ARGS.check:
        for folder in (CLAUDE, AGENTS, SOURCE.parent):
            folder.mkdir(parents=True, exist_ok=True)
    install_hyperspeed()
    install_graphify()
    print(", ".join(DEPS))
    install_deps()
    print("Checked. Nothing was changed." if ARGS.check else "Done. Start a new agent session to load the skills.")


if __name__ == "__main__":
    main()
