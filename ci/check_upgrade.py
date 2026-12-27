"""Verify the installed wheels and saved grants in a disposable local environment."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

PREVIOUS = "1.4.0"
CANDIDATE = "1.5.0rc1"
PREVIOUS_SHA256 = "b3f13ee22d6254e4f5a04ab5eec51c73c597998989f555bc1a2710206faa96d7"

CHECK = """
from pathlib import Path
import os
import sys
from unittest.mock import patch
import tdesk

version, step = sys.argv[1:]
assert Path(tdesk.__file__).resolve().is_relative_to(Path(sys.prefix).resolve())
assert tdesk.CLIENT_VERSION == version
expected = (109, 33, 2) if version == "1.4.0" else (399, 62, 2)
session = dict(origin="https://desk.example.test", token="synthetic-key", refresh="synthetic-refresh",
               expires=2000000000, scope="tasks:read offline_access")
with patch.object(tdesk, "api_http", side_effect=AssertionError("unexpected network")):
    if step == "0":
        with patch.object(tdesk, "authorize", return_value=session):
            tdesk.credentials("login", session["origin"])
    directory = tdesk.config_directory()
    assert directory.resolve().is_relative_to(Path.cwd())
    assert tdesk.credentials("status", refresh=False) == session
    assert tdesk.workspace(None, directory) == session["origin"]
    saved = directory / "session.json"
    if os.name == "nt":
        assert b"synthetic-key" not in saved.read_bytes()
    else:
        assert saved.stat().st_mode & 0o077 == 0
    for contract, count in zip(("hosted", "own", "console"), expected):
        entries = tdesk.run_api("list", contract)
        assert len(entries) == count, (version, contract, len(entries))
        for name, info in entries.items():
            detail = tdesk.run_api("show", contract, name)
            assert detail["path"] == info["path"] and detail["method"] == info["method"]
    if step == "3":
        tdesk.credentials("logout", forget_workspace=True)
        assert not saved.exists() and not (directory / "workspace.json").exists()
print("Installed catalog and synthetic grant verified", version)
"""


def main(folder):
    old = folder / f"tdesk-{PREVIOUS}-py3-none-any.whl"
    new = folder / f"tdesk-{CANDIDATE}-py3-none-any.whl"
    if hashlib.sha256(old.read_bytes()).hexdigest() != PREVIOUS_SHA256:
        raise SystemExit("Previous wheel does not match the reviewed release")
    with tempfile.TemporaryDirectory() as name:
        root = Path(name).resolve()
        home = root / "home"
        home.mkdir()
        env = {key: os.environ[key] for key in ("PATH", "SYSTEMROOT", "WINDIR", "COMSPEC", "PATHEXT", "TEMP", "TMP")
               if key in os.environ}
        env.update(HOME=str(home), USERPROFILE=str(home), LOCALAPPDATA=str(home), APPDATA=str(home),
                   PIP_CONFIG_FILE=os.devnull, PIP_DISABLE_PIP_VERSION_CHECK="1")

        def run(*cmd):
            subprocess.run(cmd, check=True, cwd=root, env=env, timeout=120)

        run(sys.executable, "-I", "-m", "venv", "venv")
        python = root / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        for step, wheel in enumerate((old, new, old, new)):
            run(python, "-I", "-m", "pip", "install", "--no-index", "--no-deps", "--force-reinstall", wheel)
            run(python, "-I", "-c", CHECK, PREVIOUS if wheel == old else CANDIDATE, str(step))


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
