"""Windows only: install.cmd finds Python on PATH, then by scanning install folders. python tests/test_install_cmd.py"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

if os.name != "nt":
    sys.exit("skip: Windows only")

root = Path(__file__).resolve().parent.parent
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    tmp = Path(tmp)
    shutil.copy(root / "install.cmd", tmp)
    # A stand-in install.py, so the test checks only how the launcher finds Python.
    (tmp / "install.py").write_text("import sys; print('RAN', sys.executable)")
    # A per-user Python install for the scan to find: a junction to this interpreter's home.
    found = tmp / "local" / "Programs" / "Python" / "Python399"
    found.parent.mkdir(parents=True)
    subprocess.run(["cmd", "/c", "mklink", "/J", str(found), sys.base_prefix], check=True, capture_output=True)

    def launch(**env):
        r = subprocess.run(["cmd", "/c", str(tmp / "install.cmd")], env=dict(os.environ, **env),
                           input="\n", capture_output=True, text=True)
        return r.returncode, r.stdout

    try:
        code, out = launch()
        assert "RAN" in out, out

        no_python = {"PATH": os.environ["SystemRoot"] + r"\System32", "LOCALAPPDATA": str(tmp / "local"),
                     "USERPROFILE": str(tmp), "ProgramFiles": str(tmp), "ProgramFiles(x86)": str(tmp)}
        code, out = launch(**no_python)
        assert "RAN" in out and "Python399" in out, out

        if not list(Path("C:/").glob("Python3*")):
            code, out = launch(**dict(no_python, LOCALAPPDATA=str(tmp / "none")))
            assert code == 1 and "Python 3 was not found" in out, out
    finally:
        os.rmdir(found)  # removes the junction only, never the real Python it points to

print("PASS")
