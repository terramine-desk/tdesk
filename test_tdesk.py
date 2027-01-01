"""Cross-platform session and command checks using synthetic data and no external network."""
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlencode, urlsplit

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

    def fake_authorization(self, session):
        def authorize(*args, save, **kwargs):
            save(session)
            return session
        return patch.object(tdesk, "authorize", side_effect=authorize)

    def test_browser_sign_in_outcomes(self):
        def post(base, path, body, **kwargs):
            if path == "/oauth/register":
                return {"client_id": "test-client"}
            self.assertEqual(path, "/oauth/token")
            if outcome == "failed":
                raise tdesk.DeskError("synthetic-exchange-error", "auth")
            return {"scope": "tasks:read offline_access", "expires_in": 600,
                    "access_token": "synthetic-token", "refresh_token": "synthetic-refresh"}

        def browser(link):
            fields = parse_qs(urlsplit(link).query)
            redirect = urlsplit(fields["redirect_uri"][0])
            params = {"state": fields["state"][0], "iss": self.session["origin"]}
            params.update({"error": "access_denied"} if outcome == "denied" else {"code": "synthetic-code"})
            conn = HTTPConnection(redirect.netloc, timeout=10)
            try:
                conn.request("GET", redirect.path + "?" + urlencode(params))
                response = conn.getresponse()
                page = response.read().decode()
                self.assertEqual(response.getheader("Cache-Control"), "no-store")
                self.assertEqual(response.getheader("Referrer-Policy"), "no-referrer")
                self.assertIn(f"<h1>{title}</h1>", page)
                self.assertIn("You can close this tab", page)
                self.assertNotIn("synthetic-", page)
                self.assertNotIn(params["state"], page)
                self.assertEqual((self.directory / "session.json").exists(), outcome == "allowed")
            finally:
                conn.close()

        for outcome, title in (("denied", "Access declined"), ("failed", "Connection failed"),
                               ("allowed", "Connected to Desk")):
            with self.subTest(outcome=outcome), ThreadPoolExecutor(max_workers=1) as pool:
                visits = []
                with patch.object(tdesk, "post", side_effect=post), patch.object(
                        tdesk, "show_login", side_effect=lambda link: visits.append(pool.submit(browser, link))):
                    if outcome == "allowed":
                        tdesk.credentials("login", self.session["origin"])
                    else:
                        with self.assertRaises(tdesk.DeskError):
                            tdesk.credentials("login", self.session["origin"])
                    visits[0].result(timeout=10)

    def test_create_project_requires_separate_permission(self):
        argv = ["project", "create", "--name", "App launch", "-p", "APP", "--private", "--key", "retry-abc"]
        row = dict(id="proj1", name="App launch", key="APP", private=True, replayed=False)
        with patch.object(tdesk, "credentials", return_value=self.session), patch.object(tdesk, "call", return_value=row) as rpc:
            with self.assertRaisesRegex(tdesk.DeskError, "--write --create-projects"):
                tdesk.run(argv)
            rpc.assert_not_called()
            self.session["scope"] += " projects:create"
            self.assertEqual(tdesk.run(argv), row)
            rpc.assert_called_once_with(self.session, "createProject", dict(
                name="App launch", key="APP", private=True, idempotency_key="retry-abc"))
            self.assertEqual(tdesk.readable("project_create", row), "Created APP  App launch (private)")

    def test_each_profile_has_private_storage(self):
        profiles = {}
        for grant, profile in tdesk.GRANTS.items():
            session = dict(self.session, scope=profile["read"] + " offline_access", token="synthetic-" + grant)
            profiles[grant] = session
            with self.fake_authorization(session):
                tdesk.credentials("login", session["origin"], grant=grant)
        for grant, profile in tdesk.GRANTS.items():
            saved = self.directory / profile["file"]
            self.assertEqual(tdesk.credentials("status", grant=grant), profiles[grant])
            if os.name == "nt":
                self.assertNotIn(b"synthetic-", saved.read_bytes())
            else:
                self.assertEqual(saved.stat().st_mode & 0o077, 0)
        tdesk.credentials("logout")
        self.assertEqual(list(self.directory.glob("*.json")), [self.directory / "workspace.json"])

    def test_offline_help_and_live_discovery(self):
        entries = []
        with patch.object(tdesk, "api_http", side_effect=AssertionError("unexpected network")):
            for contract in tdesk.API_CONTRACTS:
                for name, route in tdesk.run_api("list", contract).items():
                    row = tdesk.run_api("show", contract, name)
                    self.assertTrue(row["description"])
                    self.assertEqual(row["path"], route["path"])
                    entries.append(row)
            self.assertEqual({name: len(tdesk.run_api("list", name)) for name in tdesk.API_CONTRACTS},
                             {"hosted": 415, "own": 62, "console": 2})
            self.assertEqual(sum(bool(r.get("reference_only")) for r in entries), 1)
            self.assertEqual({r["path"] for r in entries if r.get("provider_available") is False},
                             {tdesk.API_ROUTES[name][1] for name in ("bookErpCourier", "cancelErpCourierBooking")})
            for name, info in tdesk.run_api("list", "own").items():
                if info.get("reference_only"):
                    with self.assertRaisesRegex(tdesk.DeskError, "reference only"):
                        tdesk.run_api("call", "own", name, yes=True)
            self.assertEqual(sum(r["browser_only"] for r in entries), 9)
            with self.assertRaisesRegex(tdesk.DeskError, "browser"):
                tdesk.run_api("call", "console", "getConsoleUsage")
            with self.assertRaisesRegex(tdesk.DeskError, "--yes"):
                tdesk.run_api("call", "hosted", "updateTask", profile="work")
        with patch.object(tdesk, "api_discover", return_value={"paths": {}}):
            self.assertEqual(tdesk.run_api("list", "hosted", origin=self.session["origin"]), {})

    def test_company_channels(self):
        for channel, title in (("telegram", "Telegram"), ("wechat", "WeChat")):
            with patch.object(tdesk, "work_action", return_value={}) as work:
                tdesk.run(["inbox", "channel-search", channel, "--origin", self.session["origin"],
                           "--q", "handoff", "--view", "needs"])
                args = work.call_args.args[0]
                self.assertEqual(args["operation"], f"list{title}Conversations")
                self.assertEqual(args["input"]["q"], "handoff")
                self.assertEqual(args["input"]["view"], "needs")
                self.assertFalse(args["yes"])
            for verb in ("prepare", "send"):
                self.assertEqual(tdesk.CHANNEL_TOOLS[f"{verb}{title}Reply"],
                                 {channel + ":conversations", channel + ":reply"})
        self.assertNotIn("setWeChatAutopilot", tdesk.CHANNEL_TOOLS)
        self.assertEqual(tdesk.CHANNEL_TOOLS["setTelegramAutopilot"],
                         {"telegram:conversations", "telegram:handoff"})

    def test_release_metadata(self):
        metadata = Path(__file__).with_name("pyproject.toml").read_text(encoding="utf-8")
        self.assertIn(f'version = "{tdesk.CLIENT_VERSION}"', metadata.splitlines())

    def test_write_needs_review_before_discovery(self):
        with patch.object(tdesk, "api_http", side_effect=AssertionError("unexpected network")):
            for name, info in tdesk.run_api("list", "hosted").items():
                if info["method"] == "GET" or info["browser_only"]:
                    continue
                with self.subTest(operation=name):
                    with self.assertRaisesRegex(tdesk.DeskError, "--yes"):
                        tdesk.run_api("call", "hosted", name, profile=info["profiles"][0])

    def test_round_trip_restart_and_logout(self):
        with self.fake_authorization(self.session):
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
