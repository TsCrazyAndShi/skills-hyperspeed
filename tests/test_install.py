"""Runs install.py against a temporary home and a local fake dependency, offline: python tests/test_install.py"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import install  # noqa: E402

assert install.newer("0.9.130", "0.9.121") and install.newer("1.0", "0.9.130")
assert not install.newer("0.9.121", "0.9.121") and not install.newer("0.9.9", "0.9.10")


def commit(repo, msg):
    subprocess.run(["git", "-C", str(repo), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", msg], check=True)


def link(path, to):
    if os.name == "nt":  # a junction needs no admin rights, unlike a Windows symlink
        subprocess.run(["cmd", "/c", "mklink", "/J", str(path), str(to)], check=True, capture_output=True)
    else:
        path.symlink_to(to, target_is_directory=True)


answers = []  # the user's answers, in order; a question with none queued fails the test


def ask(question):
    assert answers, f"asked unexpectedly: {question}"
    return answers.pop(0)


with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    home = Path(tmp)
    here = home / "hyperspeed"  # a plain copy, not a git checkout, so the test never fetches from GitHub
    shutil.copytree(ROOT / "skills", here / "skills")
    dep = home / "src" / "dep"
    for name in ("alpha", "beta", "linked"):
        (dep / "skills" / name).mkdir(parents=True)
        (dep / "skills" / name / "SKILL.md").write_text("v1")
    subprocess.run(["git", "init", "-q", str(dep)], check=True)
    commit(dep, "v1")

    install.HERE, install.HOME = here, home
    install.CLAUDE = home / ".claude" / "skills"
    install.AGENTS = home / ".agents" / "skills"
    install.CACHE = home / ".hyperspeed" / "deps"
    install.SOURCE = home / ".hyperspeed" / "source"
    setup = [sys.executable, "-c", "open('setup-ran', 'w').close()"]
    install.DEPS = {"dep": (str(dep), "alpha", setup)}
    install.install_graphify = lambda: None  # needs the network; covered by the manual run
    install.ask = ask

    # A user's own skill named like a dependency skill must survive, and get no setup run.
    (install.CLAUDE / "beta").mkdir(parents=True)
    (install.CLAUDE / "beta" / "SKILL.md").write_text("mine")
    # A link made by another tool must survive too, even when it points at a folder this installer made.
    theirs = home / "theirs"
    theirs.mkdir()
    (theirs / "SKILL.md").write_text("theirs")
    (theirs / install.MARK).touch()
    link(install.CLAUDE / "linked", theirs)

    # A missing dependency is installed without asking.
    install.main([])
    for dest in (install.CLAUDE, install.AGENTS):
        assert (dest / "hyperspeed" / "SKILL.md").is_file(), dest
        assert (dest / "alpha" / "SKILL.md").read_text() == "v1", dest
        assert (dest / "alpha" / "setup-ran").is_file(), dest
    assert (install.CLAUDE / "beta" / "SKILL.md").read_text() == "mine"
    assert not (install.CLAUDE / "beta" / "setup-ran").exists()
    assert (install.AGENTS / "beta" / "SKILL.md").read_text() == "v1"
    assert (theirs / "SKILL.md").read_text() == "theirs"
    assert install.linked(install.CLAUDE / "linked")
    assert install.SOURCE.read_text() == str(here)

    # An update is installed only after a yes, and only where the installer put the skill.
    for name in ("alpha", "beta"):
        (dep / "skills" / name / "SKILL.md").write_text("v2")
    commit(dep, "v2")
    answers.append(False)
    install.main([])
    assert (install.AGENTS / "alpha" / "SKILL.md").read_text() == "v1"
    answers.append(True)
    install.main([])
    assert (install.AGENTS / "alpha" / "SKILL.md").read_text() == "v2"
    assert (install.AGENTS / "alpha" / "setup-ran").is_file()
    assert (install.CLAUDE / "beta" / "SKILL.md").read_text() == "mine"
    assert (theirs / "SKILL.md").read_text() == "theirs"

    # --check reports an update but never asks or changes anything.
    (dep / "skills" / "alpha" / "SKILL.md").write_text("v3")
    commit(dep, "v3")
    install.main(["--check"])
    assert (install.AGENTS / "alpha" / "SKILL.md").read_text() == "v2"

    # A dependency that is a Claude Code plugin is not copied into ~/.claude/skills,
    # and one that other tools hold in every skill folder is left alone, with nothing downloaded.
    install.DEPS = {"dep2": (str(dep), "gamma", None), "dep3": (str(dep), "zeta", None)}
    plugin = home / ".claude" / "plugins" / "cache" / "dep2" / "skills" / "gamma"
    plugin.mkdir(parents=True)
    (plugin / "SKILL.md").write_text("plugin")
    (dep / "skills" / "gamma").mkdir()
    (dep / "skills" / "gamma" / "SKILL.md").write_text("v1")
    commit(dep, "v4")
    for dest in (install.CLAUDE, install.AGENTS):
        (dest / "zeta").mkdir()
        (dest / "zeta" / "SKILL.md").write_text("theirs")
    install.main([])
    assert not (install.CLAUDE / "gamma").exists()
    assert (install.AGENTS / "gamma" / "SKILL.md").read_text() == "v1"
    assert not (install.CACHE / "dep3").exists()
    assert not answers

print("PASS")
