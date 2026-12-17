"""Runs install.py against a temporary home and a local fake dependency, offline: python tests/test_install.py"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import install  # noqa: E402


def commit(repo, msg):
    subprocess.run(["git", "-C", str(repo), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", msg], check=True)


def link(path, to):
    if os.name == "nt":  # a junction needs no admin rights, unlike a Windows symlink
        subprocess.run(["cmd", "/c", "mklink", "/J", str(path), str(to)], check=True, capture_output=True)
    else:
        path.symlink_to(to, target_is_directory=True)


with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    home = Path(tmp)
    dep = home / "src" / "dep"
    for name in ("alpha", "beta", "linked"):
        (dep / "skills" / name).mkdir(parents=True)
        (dep / "skills" / name / "SKILL.md").write_text("v1")
    subprocess.run(["git", "init", "-q", str(dep)], check=True)
    commit(dep, "v1")

    install.HOME = home
    install.CLAUDE = home / ".claude" / "skills"
    install.AGENTS = home / ".agents" / "skills"
    install.CACHE = home / ".hyperspeed" / "deps"
    setup = [sys.executable, "-c", "open('setup-ran', 'w').close()"]
    install.DEPS = {"dep": (str(dep), "alpha", setup)}
    install.install_graphify = lambda: None  # needs the network; covered by the manual run

    # A user's own skill named like a dependency skill must survive, and get no setup run.
    (install.CLAUDE / "beta").mkdir(parents=True)
    (install.CLAUDE / "beta" / "SKILL.md").write_text("mine")
    # A link made by another tool must survive too, even when it points at a folder this installer made.
    theirs = home / "theirs"
    theirs.mkdir()
    (theirs / "SKILL.md").write_text("theirs")
    (theirs / install.MARK).touch()
    link(install.CLAUDE / "linked", theirs)

    install.main()
    for dest in (install.CLAUDE, install.AGENTS):
        assert (dest / "hyperspeed" / "SKILL.md").is_file(), dest
        assert (dest / "hyperspeed-mode" / "SKILL.md").is_file(), dest
        assert (dest / "alpha" / "SKILL.md").read_text() == "v1", dest
        assert (dest / "alpha" / "setup-ran").is_file(), dest
    assert (install.CLAUDE / "beta" / "SKILL.md").read_text() == "mine"
    assert not (install.CLAUDE / "beta" / "setup-ran").exists()
    assert (install.AGENTS / "beta" / "SKILL.md").read_text() == "v1"
    assert (theirs / "SKILL.md").read_text() == "theirs"
    assert install.linked(install.CLAUDE / "linked")
    assert (install.AGENTS / "linked" / "SKILL.md").read_text() == "v1"

    # A rerun pulls the new version and updates only what the installer put there.
    for name in ("alpha", "beta"):
        (dep / "skills" / name / "SKILL.md").write_text("v2")
    commit(dep, "v2")
    install.main()
    assert (install.AGENTS / "alpha" / "SKILL.md").read_text() == "v2"
    assert (install.CLAUDE / "beta" / "SKILL.md").read_text() == "mine"
    assert (theirs / "SKILL.md").read_text() == "theirs"

    # A dependency that is already a Claude Code plugin is not copied into ~/.claude/skills.
    install.DEPS = {"dep2": (str(dep), "gamma", None)}
    plugin = home / ".claude" / "plugins" / "cache" / "dep2" / "skills" / "gamma"
    plugin.mkdir(parents=True)
    (plugin / "SKILL.md").write_text("plugin")
    (dep / "skills" / "gamma").mkdir()
    (dep / "skills" / "gamma" / "SKILL.md").write_text("v1")
    commit(dep, "v3")
    install.main()
    assert not (install.CLAUDE / "gamma").exists()
    assert (install.AGENTS / "gamma" / "SKILL.md").read_text() == "v1"

print("PASS")
