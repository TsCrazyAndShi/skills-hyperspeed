"""Runs install.py against a temporary home and a local fake dependency, offline: python tests/test_install.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import install  # noqa: E402

with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    home = Path(tmp)
    dep = home / "src" / "dep"
    (dep / "skills" / "alpha").mkdir(parents=True)
    (dep / "skills" / "beta").mkdir()
    (dep / "skills" / "alpha" / "SKILL.md").write_text("v1")
    (dep / "skills" / "beta" / "SKILL.md").write_text("v1")
    for cmd in (["init", "-q"], ["add", "-A"], ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "v1"]):
        subprocess.run(["git", "-C", str(dep), *cmd], check=True)

    install.HOME = home
    install.CLAUDE = home / ".claude" / "skills"
    install.AGENTS = home / ".agents" / "skills"
    install.CACHE = home / ".hyperspeed" / "deps"
    install.DEPS = {"dep": (str(dep), "alpha")}
    install.install_graphify = lambda: None  # needs the network; covered by the manual run

    # A user's own skill named like a dependency skill must survive.
    (install.CLAUDE / "beta").mkdir(parents=True)
    (install.CLAUDE / "beta" / "SKILL.md").write_text("mine")

    install.main()
    for dest in (install.CLAUDE, install.AGENTS):
        assert (dest / "hyperspeed" / "SKILL.md").is_file(), dest
        assert (dest / "alpha" / "SKILL.md").read_text() == "v1", dest
    assert (install.CLAUDE / "beta" / "SKILL.md").read_text() == "mine"
    assert (install.AGENTS / "beta" / "SKILL.md").read_text() == "v1"

    # A rerun pulls the new version and updates only what the installer put there.
    (dep / "skills" / "alpha" / "SKILL.md").write_text("v2")
    (dep / "skills" / "beta" / "SKILL.md").write_text("v2")
    subprocess.run(["git", "-C", str(dep), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qam", "v2"], check=True)
    install.main()
    assert (install.AGENTS / "alpha" / "SKILL.md").read_text() == "v2"
    assert (install.CLAUDE / "beta" / "SKILL.md").read_text() == "mine"

    # A dependency that is already a Claude Code plugin is not copied into ~/.claude/skills.
    install.DEPS = {"dep2": (str(dep), "gamma")}
    plugin = home / ".claude" / "plugins" / "cache" / "dep2" / "skills" / "gamma"
    plugin.mkdir(parents=True)
    (plugin / "SKILL.md").write_text("plugin")
    (dep / "skills" / "gamma").mkdir()
    (dep / "skills" / "gamma" / "SKILL.md").write_text("v1")
    subprocess.run(["git", "-C", str(dep), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(dep), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "v3"], check=True)
    install.main()
    assert not (install.CLAUDE / "gamma").exists()
    assert (install.AGENTS / "gamma" / "SKILL.md").read_text() == "v1"

print("PASS")
