"""Cross-platform session and command checks using synthetic data and no network."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

import tdesk


class SessionTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        home = folder.name
        env = patch.dict(os.environ, {"HOME": home, "LOCALAPPDATA": home, "DESK_MCP_URL": ""})
        env.start()
        self.addCleanup(env.stop)
        self.directory = tdesk.config_directory()
        self.session = {"origin": "https://desk.example.test", "expires": time.time() + 3600,
                        "token": "synthetic-token", "refresh": "synthetic-refresh",
                        "scope": "tasks:read tasks:write offline_access"}

    def test_round_trip_restart_and_logout(self):
        with patch.object(tdesk, "authorize", return_value=self.session):
            tdesk.credentials("login", self.session["origin"])
        path = self.directory / "session.json"
        if os.name == "nt":
            self.assertNotIn(b"synthetic-token", path.read_bytes())
            self.assertNotIn(b"synthetic-refresh", path.read_bytes())
        else:
            self.assertEqual(self.directory.stat().st_mode & 0o077, 0)
            self.assertEqual(path.stat().st_mode & 0o077, 0)
        self.assertEqual(tdesk.credentials("status"), self.session)
        process = subprocess.run([sys.executable, "-m", "tdesk", "auth", "status", "--json"],
                                 timeout=15, check=True, capture_output=True)
        self.assertEqual(json.loads(process.stdout)["workspace"], self.session["origin"])
        tdesk.credentials("logout")
        self.assertFalse(path.exists())
        self.assertEqual(tdesk.workspace(None, self.directory), self.session["origin"])
        tdesk.credentials("logout", forget_workspace=True)
        self.assertFalse((self.directory / "workspace.json").exists())

    def test_concurrent_session_access_waits(self):
        marker = self.directory / "ready"
        code = ("import tdesk; d=tdesk.config_directory(); (d/'ready').touch(); "
                "f=(d/'session.lock').open('a+b'); tdesk.lock_session(f); print('ok')")
        with (self.directory / "session.lock").open("a+b") as lock:
            tdesk.lock_session(lock)
            proc = subprocess.Popen([sys.executable, "-c", code], stdout=subprocess.PIPE)
            try:
                until = time.monotonic() + 10
                while not marker.exists() and time.monotonic() < until:
                    time.sleep(0.05)
                self.assertTrue(marker.exists())
                with self.assertRaises(subprocess.TimeoutExpired):
                    proc.wait(timeout=0.4)
            finally:
                lock.close()
                out, _ = proc.communicate(timeout=10)
        self.assertEqual(out.strip(), b"ok")

    def test_refresh_and_task_calls(self):
        tdesk.save_private(self.directory / "session.json", dict(self.session, expires=0))
        with patch.object(tdesk, "exchange", return_value=self.session) as renew:
            self.assertEqual(tdesk.credentials("status"), self.session)
            self.assertEqual(tdesk.credentials("status"), self.session)
            renew.assert_called_once()
        with patch.object(tdesk, "call", return_value={}) as rpc:
            tdesk.run(["task", "list", "--assignee", "me"])
            self.assertEqual(rpc.call_args.args[1], "listTasks")
            tdesk.run(["task", "create", "--title", "Résumé проекта"])
            self.assertEqual(rpc.call_args.args[1], "createTask")
            self.assertEqual(rpc.call_args.args[2]["title"], "Résumé проекта")
            with self.assertRaises(tdesk.DeskError):
                tdesk.run(["task", "delete", "APP-7", "--yes"])

    @unittest.skipUnless(os.name == "nt", "Windows account encryption")
    def test_refuse_plaintext(self):
        (self.directory / "session.json").write_text(json.dumps(self.session))
        with self.assertRaises(tdesk.DeskError):
            tdesk.credentials("status")

    @unittest.skipIf(os.name == "nt", "POSIX permissions")
    def test_refuse_insecure_permissions(self):
        self.directory.chmod(0o755)
        with self.assertRaises(tdesk.DeskError):
            tdesk.credentials("status")


if __name__ == "__main__":
    unittest.main()
