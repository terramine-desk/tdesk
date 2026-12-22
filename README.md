# tdesk

Read and manage work tasks in a hosted [Terramine Desk](https://terraminedesk.ai/) workspace from Windows, Linux or macOS. The CLI uses the Desk MCP connection and your own permissions. You need Tasks access and an administrator must enable AI assistants for your workspace.

## Install

Choose one installation method. The standalone downloads include Python. Compare the SHA-256 hash of your download with [SHA256SUMS](https://github.com/terramine-desk/tdesk/releases/download/v1.2.1/SHA256SUMS) before running it.

### Windows x64

Download [tdesk.exe](https://github.com/terramine-desk/tdesk/releases/download/v1.2.1/tdesk.exe). Open PowerShell in the download folder and check the hash.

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

Download [tdesk-linux-x86_64](https://github.com/terramine-desk/tdesk/releases/download/v1.2.1/tdesk-linux-x86_64) and check the hash in the download directory.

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

With Python 3.10 or later and [pipx](https://pipx.pypa.io/), install the wheel from the [official release](https://github.com/terramine-desk/tdesk/releases/tag/v1.2.1).

```sh
pipx install https://github.com/terramine-desk/tdesk/releases/download/v1.2.1/tdesk-1.2.1-py3-none-any.whl
```

## Sign in and read tasks

```sh
tdesk --version
tdesk auth login
tdesk auth status
tdesk task list --assignee me
```

Enter your complete workspace URL, including the region, when prompted. Open the link printed by the CLI on the same computer within five minutes and approve access. The CLI remembers the workspace. Sign-in requests read access by default.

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

## Sign out

Run `tdesk auth logout` to remove the local session. Add `--forget-workspace` to remove the saved address. Keep the CLI configuration private. Windows stores it in `%LOCALAPPDATA%\terramine-desk` and protects session tokens with your Windows account. Linux and macOS use `~/.config/terramine-desk/`.
