#!/usr/bin/env python3
"""Command-line client for hosted Terramine Desk tasks on macOS, Linux and Windows."""
import argparse
import base64
import errno
import hashlib
import http.client
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import sys
import tempfile
import time
import unicodedata
from urllib.parse import parse_qs, urlencode, urlsplit
from uuid import uuid4

CLIENT_VERSION = "1.2.1"
VERSION = "2025-11-25"
TOOLS = {"list": "listTasks", "get": "getTask", "create": "createTask",
         "update": "updateTask", "comment": "addTaskComment", "complete": "completeTask",
         "delete": "deleteTask"}


class DeskError(Exception):
    pass


def origin(url):
    if not re.fullmatch(r"https://[A-Za-z0-9.-]+(?::[0-9]+)?(?:/mcp|/)?", url):
        raise DeskError("Enter an HTTPS workspace URL (e.g. https://acme.eu.terraminedesk.ai)")
    return "https://" + urlsplit(url).netloc.lower()


def post(base, path, body, *, token=None, form=False):
    """Fixed-origin requests only. Never follow redirects with credentials."""
    conn = http.client.HTTPSConnection(urlsplit(origin(base)).netloc, timeout=30)
    headers = {"Content-Type": "application/x-www-form-urlencoded" if form else "application/json"}
    if token:
        headers.update({"Accept": "application/json, text/event-stream", "Authorization": "Bearer " + token,
                        "MCP-Protocol-Version": VERSION})
    try:
        conn.request("POST", path, (urlencode(body) if form else json.dumps(body)).encode(), headers)
        response = conn.getresponse()
        if response.status == 202:
            return {}
        if response.status not in (200, 201):
            hint = " Check access and run tdesk auth login again." if response.status in (401, 403) or form else ""
            raise DeskError(f"Desk returned HTTP {response.status} for {path}.{hint}")
        return json.loads(response.read(8 * 1024 * 1024))
    finally:
        conn.close()


def workspace(url, directory):
    url = url or os.environ.get("DESK_MCP_URL")
    if not url:
        # Existing installations may only have the workspace in session.json.
        for path in (directory / "workspace.json", directory / "session.json"):
            if path.exists():
                url = read_private(path)["origin"]
                break
    if not url and sys.stdin.isatty():
        print("Enter your workspace URL (e.g. https://acme.eu.terraminedesk.ai)", file=sys.stderr, flush=True)
        url = sys.stdin.readline().strip()
    if not url:
        raise DeskError("Supply the workspace URL with tdesk auth login WORKSPACE_URL or set DESK_MCP_URL.")
    return origin(url)


def authorize(base, write):
    state, verifier = secrets.token_urlsafe(32), secrets.token_urlsafe(48)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
    callback = {}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass  # The callback URL contains a one-use code.

        def do_GET(self):
            uri = urlsplit(self.path)
            fields = parse_qs(uri.query)
            if (uri.path != "/callback" or fields.get("state") != [state] or fields.get("iss") != [base]
                    or self.headers.get("Host") != redirect.split("/")[2]):
                self.send_error(400)
                return
            callback.update(fields)
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(b"Return to the terminal to check the connection.")

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        redirect = f"http://127.0.0.1:{server.server_port}/callback"
        client = post(base, "/oauth/register", {"client_name": "Terramine Desk CLI", "redirect_uris": [redirect],
                                                "token_endpoint_auth_method": "none"})["client_id"]
        scopes = "tasks:read tasks:write offline_access" if write else "tasks:read offline_access"
        link = base + "/oauth/authorize?" + urlencode({
            "client_id": client, "redirect_uri": redirect, "response_type": "code", "state": state,
            "code_challenge_method": "S256", "code_challenge": challenge, "resource": base + "/mcp", "scope": scopes})
        access = "read and change tasks" if write else "read tasks"
        print(f"Sign in to {base} to {access}.", file=sys.stderr)
        print("Open this link on this computer within 5 minutes.\n", file=sys.stderr)
        print(link, file=sys.stderr, flush=True)
        print("\nWaiting for approval…  Press Ctrl+C to cancel.", file=sys.stderr, flush=True)
        deadline = time.monotonic() + 300
        server.timeout = 1
        while not callback and time.monotonic() < deadline:
            server.handle_request()
        if len(callback.get("code", [])) != 1 or "error" in callback:
            retry = " --write" if write else ""
            raise DeskError(f"Sign-in declined or timed out. Run tdesk auth login {base}{retry} for a new link.")
    return exchange({"origin": base, "client_id": client}, grant_type="authorization_code",
                    code=callback["code"][0], redirect_uri=redirect, code_verifier=verifier)


def exchange(session, **fields):
    base = session["origin"]
    result = post(base, "/oauth/token", {**fields, "client_id": session["client_id"],
                                         "resource": base + "/mcp"}, form=True)
    if "tasks:read" not in result["scope"].split() or not result.get("refresh_token"):
        raise DeskError("Desk did not grant persistent task access. Check the Tasks app and your permissions.")
    return {**session, "token": result["access_token"], "refresh": result["refresh_token"],
            "scope": result["scope"], "expires": time.time() + result["expires_in"]}


def windows_protect(data, *, decrypt=False):
    """Use the current Windows user's Data Protection API without interactive prompts."""
    import ctypes as ct
    from ctypes import wintypes

    class Blob(ct.Structure):
        _fields_ = [("size", wintypes.DWORD), ("data", ct.c_void_p)]

    crypt = ct.WinDLL("crypt32", use_last_error=True)
    transform = crypt.CryptUnprotectData if decrypt else crypt.CryptProtectData
    transform.argtypes = [ct.POINTER(Blob), ct.c_void_p, ct.c_void_p, ct.c_void_p, ct.c_void_p,
                          wintypes.DWORD, ct.POINTER(Blob)]
    transform.restype = wintypes.BOOL
    buffer = ct.create_string_buffer(data)
    source = Blob(len(data), ct.addressof(buffer))
    result = Blob()
    if not transform(ct.byref(source), None, None, None, None, 1, ct.byref(result)):  # UI_FORBIDDEN
        raise DeskError("Windows could not access the saved session. Check your Windows account and sign in again.")
    try:
        return ct.string_at(result.data, result.size)
    finally:
        ct.windll.kernel32.LocalFree(ct.c_void_p(result.data))


def read_private(path):
    data = path.read_bytes()
    if os.name == "nt" and path.name == "session.json":
        data = windows_protect(data, decrypt=True)
    return json.loads(data)


def save_private(path, data):
    raw = json.dumps(data).encode("utf-8")
    if os.name == "nt" and path.name == "session.json":
        raw = windows_protect(raw)
    tmp = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    try:
        with tmp:
            tmp.write(raw)
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


def config_directory():
    if os.name == "nt":
        import stat
        local = os.environ.get("LOCALAPPDATA")
        if not local or not Path(local).is_absolute():
            raise DeskError("Windows could not locate your local application data folder.")
        directory = Path(local) / "terramine-desk"
        directory.mkdir(mode=0o700, exist_ok=True)
        if directory.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise DeskError("Use a local directory for the Desk configuration.")
    else:
        directory = Path.home() / ".config" / "terramine-desk"
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        if directory.is_symlink() or directory.stat().st_uid != os.getuid() or directory.stat().st_mode & 0o077:
            raise DeskError("The Desk configuration directory must be private to your user (0700).")
    return directory


def lock_session(lock):
    """The OS releases this lock on close, including after an interrupted sign-in."""
    if os.name != "nt":
        import fcntl
        fcntl.flock(lock, fcntl.LOCK_EX)
        return
    import msvcrt
    lock.seek(0)
    while True:
        try:
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            return
        except OSError as exc:
            if exc.errno not in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
                raise
            time.sleep(0.1)


def credentials(action, url=None, write=False, *, prompt=False, forget_workspace=False):
    # All chats sharing this local user must serialize refresh-token rotation.
    directory = config_directory()
    path = directory / "session.json"
    with (directory / "session.lock").open("a+b") as lock:
        lock_session(lock)
        preference = directory / "workspace.json"
        if action == "logout":
            path.unlink(missing_ok=True)
            if forget_workspace:
                preference.unlink(missing_ok=True)
            return {"signed_out": True}
        if action == "login" or (prompt and not path.exists() and sys.stdin.isatty()):
            session = authorize(workspace(url, directory), write)
            save_private(preference, {"origin": session["origin"]})
        else:
            if not path.exists():
                hint = " --write" if action == "tasks" and not prompt else ""
                raise DeskError(f"Signed out. Run tdesk auth login{hint}.")
            session = read_private(path)
            if session["expires"] > time.time() + 60:
                return session
            session = exchange(session, grant_type="refresh_token", refresh_token=session["refresh"])
        save_private(path, session)
        return session


def call(session, name, args):
    def rpc(method, params, rid=None):
        request = {"jsonrpc": "2.0", "method": method, "params": params}
        if rid is not None:
            request["id"] = rid
        reply = post(session["origin"], "/mcp", request, token=session["token"])
        if rid is None:
            return
        if "error" in reply:
            if name == "deleteTask" and reply["error"].get("message") == "Unknown tool":
                raise DeskError("This workspace does not support deleteTask yet. Check tdesk tools after the server update.")
            raise DeskError(reply["error"]["message"])
        if reply.get("id") != rid:
            raise DeskError("Unexpected Desk response.")
        return reply["result"]

    rpc("initialize", {"protocolVersion": VERSION, "capabilities": {},
                       "clientInfo": {"name": "tdesk", "version": CLIENT_VERSION}}, 1)
    rpc("notifications/initialized", {})
    if name == "tools":
        return [t for t in rpc("tools/list", {}, 2)["tools"] if t["name"] in TOOLS.values()]
    result = rpc("tools/call", {"name": name, "arguments": args}, 2)
    if result.get("isError"):
        raise DeskError(result["content"][0]["text"])
    return result["structuredContent"]


def page_size(value):
    if not 1 <= int(value) <= 100:
        raise argparse.ArgumentTypeError("choose a limit from 1 to 100")
    return int(value)


def parse(argv):
    output = argparse.ArgumentParser(add_help=False)
    mode = output.add_mutually_exclusive_group()
    mode.add_argument("--json", dest="output", action="store_const", const="json",
                      default=argparse.SUPPRESS, help="Print JSON (default when piped)")
    mode.add_argument("--plain", dest="output", action="store_const", const="plain",
                      default=argparse.SUPPRESS, help="Print readable text even when piped")
    parser = argparse.ArgumentParser(
        prog="tdesk", parents=[output], description="Work with Terramine Desk tasks from the terminal.",
        formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""Examples
  tdesk auth login
  tdesk task list --assignee me
  tdesk task list -p APP --search invoice --limit 5
  tdesk task view APP-7
  tdesk task view APP-7 --json

Your first interactive read also starts sign-in. Use auth login --write for edits.
Run tdesk task --help for all task commands.""")
    parser.add_argument("--version", action="version", version=f"tdesk {CLIENT_VERSION}")
    commands = parser.add_subparsers(title="Commands", metavar="COMMAND", required=True)
    auth = commands.add_parser("auth", help="Sign in, check access or sign out")
    accounts = auth.add_subparsers(title="Commands", metavar="COMMAND", required=True)
    login = accounts.add_parser("login", parents=[output], help="Print a sign-in link for this computer",
                                description="Enter your workspace URL once. Open the printed link on this computer within five minutes.")
    login.add_argument("url", nargs="?", help="Workspace HTTPS URL. Defaults to DESK_MCP_URL or the last successful login.")
    login.add_argument("--write", action="store_true", help="Request task changes as well as reads")
    login.set_defaults(action="login")
    logout = accounts.add_parser("logout", parents=[output], help="Remove this computer's saved session")
    logout.add_argument("--forget-workspace", action="store_true", help="Also forget the saved workspace URL")
    logout.set_defaults(action="logout")
    accounts.add_parser("status", parents=[output], help="Show the workspace and permissions").set_defaults(action="status")
    commands.add_parser("tools", parents=[output], help="List authorized MCP tools").set_defaults(action="tools")

    task = commands.add_parser("task", aliases=["tasks"], help="Find, view and change work tasks",
                               description="Use a task reference such as APP-7 or a task ID.",
                               formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""Examples
  tdesk task list -p APP -a me
  tdesk task APP-7
  tdesk task create -p APP --title 'Review import'
  tdesk task comment APP-7 'Ready for review'""")
    tasks = task.add_subparsers(title="Commands", metavar="COMMAND", required=True)
    for name, verb, aliases, description in [
        ("list", "list", ["ls"], "List tasks by project, assignee, stage or search text"),
        ("get", "view", ["get"], "Show a task, comments and subtasks"),
        ("create", "create", [], "Create a work task"),
        ("update", "edit", ["update"], "Edit a task using the version from task view"),
        ("comment", "comment", [], "Add a comment to a task"),
        ("complete", "complete", [], "Complete a task using the version from task view"),
        ("delete", "delete", [], "Move one task without subtasks to Trash after confirmation"),
    ]:
        sub = tasks.add_parser(verb, aliases=aliases, parents=[output], help=description,
                               description=description, argument_default=argparse.SUPPRESS)
        sub.set_defaults(action="tasks", command=name)
        if name not in ("list", "create"):
            sub.add_argument("ref", metavar="REF", help="Task ID or reference, e.g. APP-7")
        if name == "list":
            sub.add_argument("-q", "--search", "--q", dest="q", metavar="TEXT", help="Match a title, reference or ID")
            sub.add_argument("-L", "--limit", type=page_size, help="Tasks per page, 1–100 (default 20)")
            sub.add_argument("--offset", type=int, help="Skip this many tasks")
        if name == "get":
            sub.add_argument("--comment-offset", type=int, help="Skip this many comments")
            sub.add_argument("--subtask-offset", type=int, help="Skip this many subtasks")
        if name in ("list", "create"):
            project = sub.add_mutually_exclusive_group()
            project.add_argument("--project-id", help="Project ID")
            project.add_argument("-p", "--project", "--project-key", dest="project_key", metavar="KEY",
                                 help="Project key, e.g. APP")
        if name in ("list", "create", "update"):
            sub.add_argument("-a", "--assignee", dest="assignee_email", metavar="USER",
                             type=lambda value: "me" if value == "@me" else value, help="Workspace email or me")
        if name in ("list", "update"):
            stages = ["todo", "in_progress", "waiting"]
            if name == "list":
                stages.extend(["done", "dismissed"])
            sub.add_argument("-s", "--stage", metavar="STAGE", choices=stages, help=", ".join(stages))
        if name in ("create", "update"):
            sub.add_argument("-t", "--title", required=name == "create", help="Task title")
            sub.add_argument("--note", help="Task description")
            sub.add_argument("--priority", type=int, choices=range(5), help="0 none, 1 urgent through 4 low")
            sub.add_argument("--due-on", help="YYYY-MM-DD or empty to clear")
            sub.add_argument("--due-time", help="HH:MM")
            sub.add_argument("--tz", help="IANA time zone")
        if name == "comment":
            sub.add_argument("text", help="Comment text")
        if name == "delete":
            sub.add_argument("-y", "--yes", action="store_true", help="Skip the prompt. Requires --if-version.")
        if name in ("complete", "update", "delete"):
            sub.add_argument("--expected-updated-at", "--if-version", type=float, required=name != "delete", metavar="VERSION",
                             help="Version shown by task view (updated_at in JSON)")
        if name not in ("list", "get"):
            sub.add_argument("--key", dest="idempotency_key", help="UUID for retrying the same write within 24 hours")
    # Keep the original account commands working for existing scripts.
    if argv and argv[0] in ("login", "status", "logout"):
        argv = ["auth", *argv]
    if len(argv) > 1 and argv[0] in ("task", "tasks") and re.fullmatch(r"[a-zA-Z0-9]{1,6}-[1-9][0-9]{0,8}", argv[1]):
        argv = ["task", "view", *argv[1:]]
    if argv in (["task"], ["tasks"], ["auth"]):
        argv = [*argv, "--help"]
    return vars(parser.parse_args(argv or ["--help"]))


def run(argv):
    args = parse(argv)
    args.pop("output", None)
    return execute(args)


def confirm_delete(session, args):
    if args.pop("yes", False):
        if "expected_updated_at" not in args:
            raise DeskError("Use --yes with --if-version from tdesk task view.")
    else:
        if not sys.stdin.isatty():
            raise DeskError("Deleting without a terminal requires --yes and --if-version from tdesk task view.")
        task = call(session, "getTask", {"ref": args["ref"]})
        if task.get("subtasks"):
            raise DeskError("Manage tasks with subtasks in Desk.")
        if args.setdefault("expected_updated_at", task["updated_at"]) != task["updated_at"]:
            raise DeskError("Task changed. Review it with tdesk task view.")
        print(f"Move {reference(task)}  {clean(task['title'])} to Trash on {session['origin']}? [y/N] ",
              file=sys.stderr, end="", flush=True)
        if sys.stdin.readline().strip().lower() not in ("y", "yes"):
            raise DeskError("Cancelled.")
    args["confirm"] = True
    print(f"Task version {args['expected_updated_at']}", file=sys.stderr)


def execute(args):
    action = args.pop("action")
    if action == "logout":
        return credentials(action, forget_workspace=args["forget_workspace"])
    prompt = action == "tools" or args.get("command") in ("list", "get")
    session = credentials(action, args.pop("url", None), args.pop("write", False), prompt=prompt)
    if action in ("login", "status"):
        return {"workspace": session["origin"], "scopes": session["scope"].split()}
    if action == "tools":
        return call(session, "tools", {})
    name = args.pop("command")
    if name not in ("list", "get"):
        if "tasks:write" not in session["scope"].split():
            raise DeskError("Task changes require edit permission. Run tdesk auth login --write.")
        if name == "delete":
            confirm_delete(session, args)
        key = args.setdefault("idempotency_key", str(uuid4()))
        print(f"Idempotency key {key}", file=sys.stderr)
    return call(session, TOOLS[name], args)


def clean(value):
    """Keep terminal control sequences out of text from the workspace."""
    return "".join(c if c.isprintable() else " " for c in str(value or ""))


def clip(text, width):
    used = 0
    for i, char in enumerate(text):
        used += 2 if unicodedata.east_asian_width(char) in ("W", "F") else 1
        if used > width:
            return text[:max(0, i - 1)] + "…"
    return text


def stage(task):
    return clean(task["stage"]).replace("_", " ").capitalize()


def reference(task):
    return clean(task.get("ref") or task["id"])


def task_list(page, width):
    if not page["data"]:
        return "No matching tasks."
    ref_width = max(3, max(len(reference(t)) for t in page["data"]))
    if width < ref_width + 32:
        lines = [f"{reference(t)}  {stage(t)}\n  {clean(t['title'])}" for t in page["data"]]
    else:
        columns = [("REF", ref_width, reference), ("STAGE", 11, stage)]
        if width >= ref_width + 50:
            columns.append(("DUE", 10, lambda t: clean(t.get("due_on")) or "—"))
        if width >= ref_width + 90:
            columns.append(("ASSIGNEE", 24, lambda t: clean(t.get("assignee_email")) or "—"))
        lines = ["".join(label.ljust(size + 2) for label, size, _ in columns) + "TITLE"]
        for task in page["data"]:
            prefix = "".join(clip(field(task), size).ljust(size + 2) for _, size, field in columns)
            lines.append(prefix + clip(clean(task["title"]), width - len(prefix)))
    if page.get("next_offset") is not None:
        lines.append(f"\nMore tasks available. Add --offset {page['next_offset']} to this command.")
    return "\n".join(lines)


def detail(task):
    due = "—"
    if task.get("due_on"):
        due = " ".join(clean(task[k]) for k in ("due_on", "due_time", "tz") if task.get(k))
    lines = [f"{reference(task)}  {clean(task['title'])}", "",
             f"Stage     {stage(task)}", f"Assignee  {clean(task.get('assignee_email')) or 'Unassigned'}",
             f"Due       {due}", f"Priority  {task.get('priority') or 'None'}",
             f"Version   {task['updated_at']}"]
    if task.get("note"):
        lines.extend(["", *map(clean, task["note"].splitlines())])
    if task.get("subtasks"):
        lines.extend(["", "Subtasks"])
        for child in task["subtasks"]:
            lines.append(f"  {reference(child)}  {stage(child)}  {clean(child['title'])}")
    if task.get("comments"):
        lines.extend(["", "Comments"])
        for item in task["comments"]:
            lines.append("  " + clean(item["email"]))
            lines.extend("    " + clean(line) for line in item["text"].splitlines())
    for name in ("subtask", "comment"):
        offset = task.get(f"next_{name}_offset")
        if offset is not None:
            lines.append(f"More {name}s available. Add --{name}-offset {offset}.")
    return "\n".join(lines)


def readable(command, result):
    if command in ("login", "status"):
        access = "Read and write" if "tasks:write" in result["scopes"] else "Read only"
        return f"Signed in to {result['workspace']}\nTasks  {access}"
    if command == "logout":
        return "Signed out on this computer."
    if command == "tools":
        return "\n".join(clean(tool["name"]) for tool in result) or "No task tools available."
    if command == "list":
        return task_list(result, shutil.get_terminal_size().columns)
    if command == "get":
        return detail(result)
    if command == "delete":
        verb = "Already moved" if result.get("replayed") else "Moved"
        return f"{verb} {reference(result)} to Trash."
    verb = {"create": "Created", "update": "Updated", "comment": "Commented on", "complete": "Completed"}[command]
    if result.get("replayed"):
        verb = "Already applied to"
    return f"{verb} {reference(result)}  {clean(result['title'])}\nVersion   {result['updated_at']}"


def main(argv):
    args = parse(argv)
    output = args.pop("output", "plain" if sys.stdout.isatty() else "json")
    command = args.get("command", args["action"])
    result = execute(args)
    print(json.dumps(result, ensure_ascii=False, indent=2) if output == "json" else readable(command, result))


def cli():
    if os.name == "nt":
        for stream in (sys.stdin, sys.stdout, sys.stderr):
            if stream is not None and not stream.isatty():
                stream.reconfigure(encoding="utf-8")
    try:
        main(sys.argv[1:])
    except KeyboardInterrupt:
        sys.exit("Cancelled.")
    except DeskError as exc:
        sys.exit("tdesk: " + clean(exc))
    except (OSError, ValueError, KeyError, http.client.HTTPException):
        sys.exit("tdesk: Desk connection or session error. Check the workspace and your sign-in.")


if __name__ == "__main__":
    cli()
