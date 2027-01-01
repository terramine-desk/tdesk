# tdesk

Use [Terramine Desk](https://terraminedesk.ai/) from Windows, Linux or macOS. Manage tasks and projects, check which tools your workspace offers and inspect REST operations. A workspace administrator must enable AI assistants for MCP commands. REST commands use separate integration credentials.

Version 1.5.2 keeps existing task sign-ins. Additional commands require a compatible workspace, an enabled module and the appropriate permissions. Upgrading the CLI leaves your access unchanged.

## Install

Choose one installation method. The standalone downloads include Python. Compare the SHA-256 hash of your download with [SHA256SUMS](https://github.com/terramine-desk/tdesk/releases/download/v1.5.2/SHA256SUMS) before running it.

### Windows x64

Download [tdesk.exe](https://github.com/terramine-desk/tdesk/releases/download/v1.5.2/tdesk.exe). Open PowerShell in the download folder and check the hash.

```powershell
Get-FileHash .\tdesk.exe -Algorithm SHA256
```

If it matches, run the CLI directly. The executable is unsigned. If your organization requires signed applications, use the Python package below with your administrator's approval.

```powershell
.\tdesk.exe --version
.\tdesk.exe auth login
.\tdesk.exe task list --assignee me
```

Use `.\tdesk.exe` in place of `tdesk` in the examples below when running from this folder.

### Linux x86-64

Download [tdesk-linux-x86_64](https://github.com/terramine-desk/tdesk/releases/download/v1.5.2/tdesk-linux-x86_64) and check the hash in the download directory.

```sh
sha256sum tdesk-linux-x86_64
```

If it matches, install for your user and add the directory to the current shell's path.

```sh
install -Dm755 tdesk-linux-x86_64 "$HOME/.local/bin/tdesk"
export PATH="$HOME/.local/bin:$PATH"
tdesk --version
```

The binary was built on Ubuntu 22.04. For other architectures or incompatible Linux distributions, use the Python package below.

### Homebrew on macOS or Linux

```sh
brew install terramine-desk/tap/tdesk
```

If Homebrew requests trust, review the [formula](https://github.com/terramine-desk/homebrew-tap/blob/main/Formula/tdesk.rb), run `brew trust --formula terramine-desk/tap/tdesk` and repeat the install command.

### Python on Windows, Linux or macOS

With Python 3.10 or later and [pipx](https://pipx.pypa.io/), install the wheel from the [official release](https://github.com/terramine-desk/tdesk/releases/tag/v1.5.2).

```sh
pipx install https://github.com/terramine-desk/tdesk/releases/download/v1.5.2/tdesk-1.5.2-py3-none-any.whl
```

## Sign in and read tasks

```sh
tdesk --version
tdesk auth login
tdesk auth status
tdesk task list --assignee me
```

Enter your complete workspace URL, including the region, when prompted. Open the link printed by the CLI on the same computer within five minutes and approve access. The CLI remembers the workspace. Sign-in requests read access by default.

The browser shows **Connected to Desk** once the CLI saves your session. You can close the tab and return to your terminal. **Access declined** means you declined the request. If you see **Connection failed**, check the terminal for details before trying again.

Use a reference from your own list in place of APP-7.

```sh
tdesk task view APP-7
tdesk task view APP-7 --json
tdesk tools
```

## Make changes

Run `tdesk auth login --write` and review the extra permissions. Use `tdesk task --help` for available commands and `tdesk task edit --help` for individual options.

```sh
tdesk task create --title "Review the order" --assignee me
```

Use the latest version from `tdesk task view` with `--if-version` for edits and completion. Read again if the task changed. Deletion prompts for confirmation and moves a task without subtasks to Trash. You can restore it in Desk.

If a write is interrupted, check the task first. To retry the same action within 24 hours, use the same arguments and pass the printed retry key with `--key`.

## Create a work project

On workspaces that offer project creation, request `projects:create` separately from task writes. Include `--write` if you also want to create tasks.

```sh
tdesk auth login --write --create-projects
tdesk doctor --require createProject --require createTask
tdesk project create --name "App launch" --project-key APP --private
tdesk task create -p APP --title "Plan the launch"
```

Proceed only if the discovery check succeeds. You own the new work project. Omit `--private` to make it visible to your team. Omit `--project-key` to let Desk derive the prefix from the name. Use `--key` for the printed retry UUID.

## Check workspace tools

Use `tdesk doctor --require listTasks` to check a task session. On workspaces with `listProjects`, run `tdesk task projects` to find project keys. Use `--expect-origin` with the exact workspace URL for automated checks.

For other modules, supply a workspace URL and choose one profile per login. Replace the example URL with your own.

```sh
tdesk auth login https://desk.example.test --drive
tdesk doctor --drive --expect-origin https://desk.example.test --require listDriveFiles
tdesk drive list
```

Run `tdesk auth login --help` for all profiles. Leads and quotation requests each have a separate sign-in. Their creation workflows also require approval by a person in Desk. Read-only profiles cover Inbox channel metadata, Drive, calls, websites, workspace administration, bookings, service and manufacturing.

## Upgrade and rollback

Use `brew upgrade terramine-desk/tap/tdesk` for Homebrew. For a standalone binary, verify the new download and keep the previous binary until you have checked `tdesk --version` and `tdesk api show crmLifecycleAssign`. For pipx, repeat the wheel installation with `--force`.

To roll back, use the matching [1.5.1 download and checksum](https://github.com/terramine-desk/tdesk/releases/tag/v1.5.1) in a separate directory or Python environment. Both versions use your saved workspace and sign-ins. Both versions have the same command catalog.

## Inspect REST operations

```sh
tdesk api list
tdesk api show updateTask
tdesk api list --origin https://desk.example.test
```

The first two examples work offline. The last checks which new operations the workspace advertises. An empty result means none are available there. See the [REST guide](API.md) and [permission matrix](PERMISSIONS.md) for supported callers, credentials, request examples, write confirmation and retries.

## Find a website handoff

Set `DESK_URL` to your workspace HTTPS origin without a trailing slash. Sign in with `tdesk login "$DESK_URL/mcp" --office` for conversation reads. Run `tdesk inbox list website --view needs --profile mcp --origin "$DESK_URL"` and select the matching peer. See [Inbox access and approval](API.md) for search, conversation links, media, drafts and writes. Existing metadata connections keep their original permissions.

## Find a Telegram or WeChat handoff

For a company bot or service account, set `DESK_URL` to your workspace HTTPS origin. Choose only the read permissions you need.

```sh
tdesk auth login "$DESK_URL" --channels --scope telegram:conversations --scope wechat:conversations
tdesk inbox channel-list telegram --origin "$DESK_URL" --view needs
tdesk inbox channel-search wechat --origin "$DESK_URL" --q handoff --view needs
```

See [company conversations](API.md#telegram-and-wechat-company-conversations) for history, media, reply approval and Telegram Autopilot. A fresh channel sign-in replaces the local channel session. Finish any pending approvals first.

## Sign out

Run `tdesk auth logout` to remove all local sessions. Add `--forget-workspace` to remove the saved address. Keep the CLI configuration private. Windows stores it in `%LOCALAPPDATA%\terramine-desk` and protects session tokens with your Windows account. Linux and macOS use `~/.config/terramine-desk/`.
